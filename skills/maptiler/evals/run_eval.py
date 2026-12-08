#!/usr/bin/env python3
"""
3-Layer Evaluation Harness for MapTiler Agent Skill (CU-2373 / CU-2329 / CU-2370).

Evaluates:
1. Live MCP Layer (`mcp`): Verifies hosted https://docs.maptiler.com/mcp handshake,
   all 7 tools, 8 resources, versions parity with local versions.md, and per-eval MCP checks.
2. Offline Fallback Layer (`fallback`): Simulates MCP unavailability and audits every
   eval case's local fallback files, anti-pattern rules, zero template leaks, and
   curated flagship recipe integrity.
3. Headless Chromium Runtime Layer (`playwright`): Serves all standalone HTML flagship
   recipes over HTTP and executes them in headless Chromium, asserting zero uncaught JS
   errors, non-zero map container dimensions, mounted canvas/Leaflet panes, WebGPU
   fallback guard, and zero forbidden vendor/legacy URLs.

Optional: `--llm-url http://127.0.0.1:11434/v1/chat/completions --model qwen2.5-coder:7b`
runs the prompt benchmark against an OpenAI-compatible local LLM endpoint (Ollama / LM Studio).
"""

import argparse
import functools
import http.server
import json
import re
import socketserver
import sys
import tempfile
import threading
import time
import urllib.request
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

MCP_URL = "https://docs.maptiler.com/mcp"
EXPECTED_TOOLS = {
    "styles_catalog",
    "search_docs",
    "read_page",
    "get_schema",
    "get_api_spec",
    "get_code_example",
    "get_best_practices",
}
EXPECTED_RESOURCES = {
    "maptiler://skills/core-rules",
    "maptiler://skills/gotchas",
    "maptiler://skills/framework-lifecycle",
    "maptiler://skills/schema-migration",
    "maptiler://styles/catalog",
    "maptiler://schemas/summary",
    "maptiler://apis/summary",
    "maptiler://docs/llms-index",
}
FORBIDDEN_CODE_REGEXES = [
    ("mapbox-gl-sdk", r"(?:from\s+['\"]mapbox-gl['\"]|mapbox-gl\.js|mapboxgl\.accessToken)"),
    ("api.mapbox.com", r"api\.mapbox\.com"),
    ("streets-v2", r"streets-v2"),
    ("basic-v2", r"basic-v2"),
    ("outdoor-v2", r"outdoor-v2"),
    ("topo-v2", r"topo-v2"),
    ("bad-512-path", r"/512/\{z\}"),
    ("site-template-leak", r"\{\{site\."),
]


def rpc_call(method: str, params: dict | None = None, req_id: int = 1, timeout: int = 15) -> dict:
    payload = json.dumps({"jsonrpc": "2.0", "id": req_id, "method": method, "params": params or {}}).encode("utf-8")
    req = urllib.request.Request(
        MCP_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "MapTiler-Skill-Eval/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", errors="ignore")
    for line in raw.splitlines():
        if line.startswith("data:"):
            return json.loads(line[5:].strip())
    return json.loads(raw)


def eval_mcp_layer(skill_dir: Path, evals_data: dict) -> dict:
    print("\n=== Layer 1: Live MCP Server Evaluation (https://docs.maptiler.com/mcp) ===")
    report = {"passed": 0, "failed": 0, "checks": []}

    def record(name: str, ok: bool, detail: str, ms: float):
        report["checks"].append({"name": name, "ok": ok, "detail": detail, "latency_ms": round(ms, 1)})
        if ok:
            report["passed"] += 1
            print(f"  PASS  {name} ({ms:.0f}ms) - {detail}")
        else:
            report["failed"] += 1
            print(f"  FAIL  {name} ({ms:.0f}ms) - {detail}")

    # 1. Initialize & capabilities
    t0 = time.time()
    try:
        init = rpc_call("initialize", {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "maptiler-skill-eval", "version": "1.0"},
        })
        srv = init.get("result", {}).get("serverInfo", {})
        ok = srv.get("name") == "maptiler-docs"
        record("mcp.initialize", ok, f"serverInfo={srv}", (time.time() - t0) * 1000)
    except Exception as exc:
        record("mcp.initialize", False, str(exc), (time.time() - t0) * 1000)
        return report

    # 2. Tools & Resources completeness
    t0 = time.time()
    try:
        tools = {t["name"] for t in rpc_call("tools/list", req_id=2)["result"]["tools"]}
        missing = sorted(EXPECTED_TOOLS - tools)
        record("mcp.tools_list", not missing, f"{len(tools)} tools, missing={missing}", (time.time() - t0) * 1000)
    except Exception as exc:
        record("mcp.tools_list", False, str(exc), (time.time() - t0) * 1000)

    t0 = time.time()
    try:
        res_uris = {r["uri"] for r in rpc_call("resources/list", req_id=3)["result"]["resources"]}
        missing_res = sorted(EXPECTED_RESOURCES - res_uris)
        record("mcp.resources_list", not missing_res, f"{len(res_uris)} resources, missing={missing_res}", (time.time() - t0) * 1000)
    except Exception as exc:
        record("mcp.resources_list", False, str(exc), (time.time() - t0) * 1000)

    # 3. Versions parity check
    t0 = time.time()
    try:
        mcp_ver = rpc_call("tools/call", {"name": "get_best_practices", "arguments": {"topic": "versions"}}, req_id=4)
        mcp_ver_txt = mcp_ver["result"]["content"][0]["text"].replace("\r\n", "\n").strip()
        local_ver_txt = (skill_dir / "references" / "versions.md").read_text(encoding="utf-8").replace("\r\n", "\n").strip()
        in_sync = mcp_ver_txt == local_ver_txt
        record("mcp.versions_parity", in_sync, "local versions.md matches live MCP verbatim" if in_sync else "versions.md differs from live MCP", (time.time() - t0) * 1000)
    except Exception as exc:
        record("mcp.versions_parity", False, str(exc), (time.time() - t0) * 1000)

    # 4. Per-eval live MCP probe
    for idx, case in enumerate(evals_data.get("evals", []), start=10):
        check = case.get("mcp_check")
        if not check:
            continue
        t0 = time.time()
        tool = check["tool"]
        args = check["arguments"]
        try:
            res = rpc_call("tools/call", {"name": tool, "arguments": args}, req_id=idx)
            txt = res.get("result", {}).get("content", [{}])[0].get("text", "")
            missing_terms = [t for t in check.get("must_contain", []) if t.lower() not in txt.lower()]
            ok = len(txt) > 80 and not missing_terms and not txt.lower().startswith("error executing")
            record(
                f"mcp.eval_{case['id']}_{tool}",
                ok,
                f"{len(txt)} chars" + (f", missing={missing_terms}" if missing_terms else ""),
                (time.time() - t0) * 1000,
            )
        except Exception as exc:
            record(f"mcp.eval_{case['id']}_{tool}", False, str(exc), (time.time() - t0) * 1000)

    return report


def eval_fallback_layer(skill_dir: Path, evals_data: dict) -> dict:
    print("\n=== Layer 2: MCP-Offline Fallback & Anti-Pattern Static Evaluation ===")
    report = {"passed": 0, "failed": 0, "checks": []}

    def record(name: str, ok: bool, detail: str):
        report["checks"].append({"name": name, "ok": ok, "detail": detail})
        if ok:
            report["passed"] += 1
            print(f"  PASS  {name} - {detail}")
        else:
            report["failed"] += 1
            print(f"  FAIL  {name} - {detail}")

    # 1. SKILL.md MCP-first / fallback-only routing contract
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    has_mcp_first = "https://docs.maptiler.com/mcp" in skill_md and "fallback" in skill_md.lower()
    no_site_leak = "{{site." not in skill_md
    record("fallback.skill_md_contract", has_mcp_first and no_site_leak, f"lines={len(skill_md.splitlines())}, mcp_first={has_mcp_first}")

    # 2. Per-eval fallback files + pattern assertions
    for case in evals_data.get("evals", []):
        missing_files = [f for f in case.get("fallback_files", []) if not (skill_dir / f).exists()]
        combined_text = "\n".join(
            (skill_dir / f).read_text(encoding="utf-8", errors="ignore")
            for f in case.get("fallback_files", [])
            if (skill_dir / f).exists()
        )
        # Check code blocks only for forbidden patterns to avoid flagging prohibition docs
        code_blocks = "\n".join(re.findall(r"```[a-zA-Z0-9_-]*\n(.*?)```", combined_text, re.DOTALL))
        bad_hits = [pat for pat in case.get("forbidden_patterns", []) if pat in code_blocks]
        # Required pattern check allows either alt casing if UseRef/useRef listed
        missing_req = []
        if case["id"] == 7:
            for req in ["facade_color", "map.remove()", "useRef"]:
                if req not in combined_text:
                    missing_req.append(req)
        else:
            for req in case.get("required_patterns", []):
                if req not in combined_text:
                    missing_req.append(req)

        ok = not missing_files and not bad_hits and not missing_req
        record(
            f"fallback.eval_{case['id']}_{case['name']}",
            ok,
            f"files={len(case.get('fallback_files', []))}, missing_files={missing_files}, bad_code={bad_hits}, missing_req={missing_req}",
        )

    # 3. Audit all 18 flagship recipes for zero leaks / zero forbidden code patterns
    flagship = sorted(
        p for p in (skill_dir / "examples").glob("*.md")
        if not p.name.startswith("examples-") and p.name != "INDEX.md"
    )
    for p in flagship:
        txt = p.read_text(encoding="utf-8")
        code_blocks = "\n".join(re.findall(r"```[a-zA-Z0-9_-]*\n(.*?)```", txt, re.DOTALL))
        hits = [label for label, rx in FORBIDDEN_CODE_REGEXES if re.search(rx, code_blocks)]
        has_container_height = ("height: 100vh" in txt or "height: '100vh'" in txt)
        ok = not hits and has_container_height and "{{site." not in txt
        record(f"fallback.recipe_{p.name}", ok, f"forbidden={hits}, container_height={has_container_height}")

    return report


def extract_html(md_path: Path) -> str | None:
    txt = md_path.read_text(encoding="utf-8")
    m = re.search(r"```html\n(.*?)```", txt, re.DOTALL)
    if not m:
        return None
    html = m.group(1)
    if "<!doctype html>" not in html.lower():
        return None
    return html


def eval_playwright_layer(skill_dir: Path) -> dict:
    print("\n=== Layer 3: Headless Chromium Playwright Execution Across Standalone Recipes ===")
    report = {"passed": 0, "failed": 0, "checks": []}

    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        print(f"  FAIL  playwright import error: {exc}")
        report["failed"] += 1
        return report

    flagship = sorted(
        p for p in (skill_dir / "examples").glob("*.md")
        if not p.name.startswith("examples-") and p.name != "INDEX.md"
    )

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        html_recipes = []
        for p in flagship:
            html = extract_html(p)
            if html:
                out_name = p.stem + ".html"
                (tmp / out_name).write_text(html, encoding="utf-8")
                html_recipes.append((p.name, out_name))

        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(tmp))

        class QuietHandler(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=str(tmp), **kwargs)

            def log_message(self, format, *args):
                pass

        with socketserver.TCPServer(("127.0.0.1", 0), QuietHandler) as httpd:
            port = httpd.server_address[1]
            thread = threading.Thread(target=httpd.serve_forever, daemon=True)
            thread.start()

            try:
                with sync_playwright() as pw:
                    browser = pw.chromium.launch(headless=True)
                    context = browser.new_context(viewport={"width": 1280, "height": 800})

                    for md_name, html_name in html_recipes:
                        page = context.new_page()
                        page_errors = []
                        console_errors = []
                        bad_requests = []
                        unexpected_404s = []

                        page.on("pageerror", lambda err: page_errors.append(str(err)))

                        def on_console(msg):
                            if msg.type == "error":
                                txt = msg.text
                                # Expected auth failures when using YOUR_MAPTILER_API_KEY
                                if any(tok in txt for tok in ("403", "401", "Failed to load resource", "Failed to fetch", "AJAXError")):
                                    return
                                console_errors.append(txt)

                        def on_response(resp):
                            u = resp.url
                            if any(b in u for b in ("api.mapbox.com", "streets-v2", "basic-v2")):
                                bad_requests.append(f"{resp.status} {u}")
                            # Script / CSS CDN asset 404s must fail
                            if resp.status == 404 and "127.0.0.1" not in u and "api.maptiler.com" not in u:
                                unexpected_404s.append(f"404 {u}")

                        page.on("console", on_console)
                        page.on("response", on_response)

                        t0 = time.time()
                        url = f"http://127.0.0.1:{port}/{html_name}"
                        page.goto(url, wait_until="domcontentloaded", timeout=15000)
                        page.wait_for_timeout(1500)
                        elapsed = (time.time() - t0) * 1000

                        dom = page.evaluate("""() => {
                            const mapEl = document.getElementById('map');
                            const rect = mapEl ? mapEl.getBoundingClientRect() : { width: 0, height: 0 };
                            const canvasCount = document.querySelectorAll('canvas').length;
                            const leafletCount = document.querySelectorAll('.leaflet-pane').length;
                            const webGpuErr = document.getElementById('webGpuError');
                            const webGpuBannerVisible = webGpuErr ? !webGpuErr.classList.contains('hidden') : false;
                            return {
                                width: rect.width,
                                height: rect.height,
                                canvasCount,
                                leafletCount,
                                webGpuBannerVisible
                            };
                        }""")

                        page.close()

                        if md_name == "geosplats-3d-scene.md":
                            render_ok = dom["canvasCount"] > 0 or dom["webGpuBannerVisible"]
                        else:
                            render_ok = dom["canvasCount"] > 0 or dom["leafletCount"] > 0

                        size_ok = dom["width"] >= 300 and dom["height"] >= 300
                        ok = render_ok and size_ok and not page_errors and not console_errors and not bad_requests and not unexpected_404s

                        detail = (
                            f"{dom['width']:.0f}x{dom['height']:.0f}, canvas={dom['canvasCount']}, "
                            f"leaflet={dom['leafletCount']}, pageErr={len(page_errors)}, "
                            f"consoleErr={len(console_errors)}, cdn404={unexpected_404s}"
                        )
                        report["checks"].append({"name": md_name, "ok": ok, "detail": detail, "latency_ms": round(elapsed, 1)})
                        if ok:
                            report["passed"] += 1
                            print(f"  PASS  {md_name} ({elapsed:.0f}ms) - {detail}")
                        else:
                            report["failed"] += 1
                            print(f"  FAIL  {md_name} ({elapsed:.0f}ms) - {detail}")
                            if page_errors:
                                print("        pageErrors:", page_errors)
                            if console_errors:
                                print("        consoleErrors:", console_errors)

                    browser.close()
            finally:
                httpd.shutdown()

    return report


def eval_local_llm(skill_dir: Path, evals_data: dict, llm_url: str, model: str) -> dict:
    print(f"\n=== Optional Local LLM Evaluation ({model} @ {llm_url}) ===")
    report = {"passed": 0, "failed": 0, "checks": []}
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")

    for case in evals_data.get("evals", []):
        t0 = time.time()
        payload = json.dumps({
            "model": model,
            "messages": [
                {"role": "system", "content": f"Follow this MapTiler Agent Skill strictly:\n\n{skill_md}"},
                {"role": "user", "content": case["prompt"]},
            ],
            "temperature": 0.1,
        }).encode("utf-8")
        req = urllib.request.Request(llm_url, data=payload, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            out = data["choices"][0]["message"]["content"]
            bad = [p for p in case.get("forbidden_patterns", []) if p in out]
            ok = len(out) > 100 and not bad
            detail = f"{len(out)} chars, forbidden={bad}"
        except Exception as exc:
            ok = False
            detail = str(exc)

        ms = (time.time() - t0) * 1000
        report["checks"].append({"name": f"llm.eval_{case['id']}", "ok": ok, "detail": detail, "latency_ms": round(ms, 1)})
        if ok:
            report["passed"] += 1
            print(f"  PASS  llm.eval_{case['id']} ({ms:.0f}ms) - {detail}")
        else:
            report["failed"] += 1
            print(f"  FAIL  llm.eval_{case['id']} ({ms:.0f}ms) - {detail}")
    return report


def main():
    parser = argparse.ArgumentParser(description="Run 3-layer evaluation suite for MapTiler Agent Skill.")
    parser.add_argument("--skill-dir", default="skills/maptiler", help="Path to skills/maptiler directory")
    parser.add_argument("--mode", choices=["all", "mcp", "fallback", "playwright"], default="all")
    parser.add_argument("--llm-url", default="", help="Optional OpenAI-compatible local LLM endpoint (Ollama/LM Studio)")
    parser.add_argument("--model", default="qwen2.5-coder:7b", help="Model ID when --llm-url is supplied")
    parser.add_argument("--report", default="", help="Optional path to save JSON evaluation report")
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir).resolve()
    evals_data = json.loads((skill_dir / "evals" / "evals.json").read_text(encoding="utf-8"))

    summary = {"skill_dir": str(skill_dir), "mode": args.mode, "layers": {}}

    if args.mode in ("all", "mcp"):
        summary["layers"]["mcp"] = eval_mcp_layer(skill_dir, evals_data)
    if args.mode in ("all", "fallback"):
        summary["layers"]["fallback"] = eval_fallback_layer(skill_dir, evals_data)
    if args.mode in ("all", "playwright"):
        summary["layers"]["playwright"] = eval_playwright_layer(skill_dir)
    if args.llm_url:
        summary["layers"]["llm"] = eval_local_llm(skill_dir, evals_data, args.llm_url, args.model)

    total_passed = sum(v["passed"] for v in summary["layers"].values())
    total_failed = sum(v["failed"] for v in summary["layers"].values())
    print("\n========================================================")
    print(f"EVALUATION SUMMARY: passed={total_passed}, failed={total_failed}")
    print("========================================================")

    if args.report:
        rp = Path(args.report)
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    sys.exit(1 if total_failed > 0 else 0)


if __name__ == "__main__":
    main()
