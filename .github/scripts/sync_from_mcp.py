#!/usr/bin/env python3
"""
Synchronize local offline fallback documentation dumps and versions.md
from the hosted MapTiler Docs MCP server (https://docs.maptiler.com/mcp).

The skill uses MCP first whenever connected; these synced files act purely
as an up-to-date offline/failure fallback corpus.
"""

import argparse
import concurrent.futures
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

MCP_URL = "https://docs.maptiler.com/mcp"
CURATED_REFS = {"INDEX.md", "versions.md", "patterns-gotchas.md", "platform-guides.md"}
SYNC_MARKER = "<!-- Synced from maptiler-docs MCP (read_page) -->"


def call_mcp_tool(tool_name: str, arguments: dict, req_id: int = 1, timeout: int = 20, retries: int = 2) -> str:
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": req_id,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }).encode("utf-8")

    last_err = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(
                MCP_URL,
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "Accept": "application/json, text/event-stream",
                    "User-Agent": "MapTiler-Skill-MCP-Sync/1.0",
                },
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8", errors="ignore")

            data_obj = None
            for line in raw.splitlines():
                if line.startswith("data:"):
                    data_obj = json.loads(line[5:].strip())
                    break
            if data_obj is None:
                data_obj = json.loads(raw)

            if "error" in data_obj:
                raise RuntimeError(f"MCP JSON-RPC error: {data_obj['error']}")

            content = data_obj.get("result", {}).get("content", [])
            if content and isinstance(content, list):
                return content[0].get("text", "")
            return ""
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(1.0 * (attempt + 1))

    raise RuntimeError(f"MCP tool {tool_name} failed after {retries + 1} attempts: {last_err}")


def extract_docs_path(text: str) -> str | None:
    head = text[:500]
    m = re.search(r"^#\s*Source:\s*https://docs\.maptiler\.com(/[^\s\r\n`>]+)", head, re.MULTILINE)
    if not m:
        m = re.search(r"URL:\s*`?https://docs\.maptiler\.com(/[^\s\r\n`>]+)`?", head)
    if not m:
        return None
    path = m.group(1).strip().rstrip("`")
    return path


def is_valid_page_markdown(text: str) -> bool:
    stripped = text.strip()
    if len(stripped) < 150:
        return False
    lower = stripped[:160].lower()
    if lower.startswith(("error executing", "page not found", "not found", "404", "{")):
        return False
    return True


def sync_versions(skill_dir: Path, dry_run: bool) -> dict:
    versions_path = skill_dir / "references" / "versions.md"
    result = {"status": "unchanged", "path": str(versions_path)}
    try:
        mcp_text = call_mcp_tool("get_best_practices", {"topic": "versions"})
        normalized = mcp_text.replace("\r\n", "\n").rstrip() + "\n"
        if len(normalized) < 300 or "MapTiler SDK JS" not in normalized or "map style" not in normalized.lower():
            result["status"] = "skipped_invalid"
            return result

        current = versions_path.read_text(encoding="utf-8").replace("\r\n", "\n") if versions_path.exists() else ""
        if normalized == current:
            result["status"] = "unchanged"
            return result

        if not dry_run:
            versions_path.write_text(normalized, encoding="utf-8", newline="\n")
        result["status"] = "updated"
        result["bytes"] = len(normalized.encode("utf-8"))
        return result
    except Exception as exc:
        result["status"] = "error"
        result["error"] = str(exc)
        return result


def sync_single_dump(file_path: Path, dry_run: bool) -> tuple[str, str]:
    existing = file_path.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n")
    docs_path = extract_docs_path(existing)
    if not docs_path:
        return "skipped_no_source", file_path.name

    try:
        mcp_md = call_mcp_tool("read_page", {"url_or_path": docs_path})
    except Exception as exc:
        return "error", f"{file_path.name}: {exc}"

    if not is_valid_page_markdown(mcp_md):
        return "skipped_not_found", f"{file_path.name} ({docs_path})"

    new_content = (
        f"# Source: https://docs.maptiler.com{docs_path}\n"
        f"{SYNC_MARKER}\n\n"
        f"{mcp_md.replace(chr(13) + chr(10), chr(10)).strip()}\n"
    )
    if new_content == existing:
        return "unchanged", file_path.name

    if not dry_run:
        file_path.write_text(new_content, encoding="utf-8", newline="\n")
    return "updated", file_path.name


def main():
    parser = argparse.ArgumentParser(description="Sync MapTiler skill fallback dumps and versions.md from live MCP.")
    parser.add_argument("--skill-dir", default="skills/maptiler", help="Path to skills/maptiler directory")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent read_page requests")
    parser.add_argument("--limit", type=int, default=0, help="Limit number of dump files processed (0 = all)")
    parser.add_argument("--dry-run", action="store_true", help="Check MCP responses without writing files")
    parser.add_argument("--report", default="", help="Optional path to write JSON sync report")
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir).resolve()
    if not (skill_dir / "SKILL.md").exists():
        print(f"Error: SKILL.md not found under {skill_dir}", file=sys.stderr)
        sys.exit(1)

    t0 = time.time()
    print(f"Syncing {skill_dir} from {MCP_URL} (dry_run={args.dry_run}, workers={args.workers})...")

    versions_res = sync_versions(skill_dir, args.dry_run)
    print(f"versions.md: {versions_res['status']}")

    targets = []
    for p in sorted((skill_dir / "references").glob("*.md")):
        if p.name not in CURATED_REFS:
            targets.append(p)
    for p in sorted((skill_dir / "examples").glob("examples-*.md")):
        targets.append(p)

    if args.limit > 0:
        targets = targets[: args.limit]

    counts = {
        "updated": 0,
        "unchanged": 0,
        "skipped_no_source": 0,
        "skipped_not_found": 0,
        "error": 0,
    }
    sample_skipped = []
    errors = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(sync_single_dump, p, args.dry_run) for p in targets]
        for fut in concurrent.futures.as_completed(futures):
            status, detail = fut.result()
            counts[status] = counts.get(status, 0) + 1
            if status == "skipped_not_found" and len(sample_skipped) < 15:
                sample_skipped.append(detail)
            elif status == "error":
                errors.append(detail)

    elapsed = round(time.time() - t0, 2)
    total_bytes = sum(p.stat().st_size for p in skill_dir.rglob("*") if p.is_file())

    summary = {
        "mcp_url": MCP_URL,
        "dry_run": args.dry_run,
        "elapsed_seconds": elapsed,
        "versions": versions_res,
        "dump_targets": len(targets),
        "counts": counts,
        "sample_skipped_not_found": sample_skipped,
        "errors": errors[:20],
        "skill_total_bytes": total_bytes,
    }

    print(
        f"Done in {elapsed}s | targets={len(targets)} | "
        f"updated={counts['updated']} unchanged={counts['unchanged']} "
        f"skipped_no_source={counts['skipped_no_source']} "
        f"skipped_not_found={counts['skipped_not_found']} errors={counts['error']} | "
        f"skill_size={total_bytes/1024/1024:.2f} MB"
    )
    if args.report:
        report_path = Path(args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # Fail if error rate exceeds 10%
    if targets and counts["error"] / len(targets) > 0.10:
        sys.exit(2)


if __name__ == "__main__":
    main()
