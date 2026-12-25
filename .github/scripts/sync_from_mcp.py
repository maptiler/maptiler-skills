#!/usr/bin/env python3
"""
Full 1:1 Synchronization Engine from Hosted MapTiler Docs MCP Server
(https://docs.maptiler.com/mcp) -> skills/maptiler/{references,examples}/.

Stages:
  A. Built-in MCP resources (`resources/read` x 8) & `get_best_practices` (`versions`, `complex-dds-expressions-guide`)
  B. All 29 vector & raster tileset schemas (`get_schema`) + `/schema-raster/*` pages
  C. All 4 OpenAPI 3.1 service specifications (`get_api_spec` -> `openapi-*.md`)
  D. All existing headerless/mapped files + auto-discovery of every page in `maptiler://docs/llms-index` (`read_page`)

Note: When MCP is connected, agents still query MCP tools first; these files act
as an up-to-date 1:1 offline/failure fallback corpus.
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
SYNC_MARKER_READ = "<!-- Synced from maptiler-docs MCP (read_page) -->"
SYNC_MARKER_SCHEMA = "<!-- Synced from maptiler-docs MCP (get_schema) -->"
SYNC_MARKER_API = "<!-- Synced from maptiler-docs MCP (get_api_spec) -->"
SYNC_MARKER_RES = "<!-- Synced from maptiler-docs MCP (resource) -->"

MCP_RESOURCE_TARGETS = {
    "maptiler://skills/core-rules": "mcp-core-rules.md",
    "maptiler://skills/gotchas": "mcp-gotchas.md",
    "maptiler://skills/framework-lifecycle": "mcp-framework-lifecycle.md",
    "maptiler://skills/schema-migration": "omt-planet-v4-migration.md",
    "maptiler://styles/catalog": "styles-catalog.md",
    "maptiler://schemas/summary": "map-resources-schemas-summary.md",
    "maptiler://apis/summary": "apis-summary.md",
    "maptiler://docs/llms-index": "llms-index.md",
}

VECTOR_TILESETS = [
    ("planet-v4", "map-resources-schemas-planet-v4.md"),
    ("buildings", "map-resources-schemas-buildings.md"),
    ("contours", "map-resources-schemas-contours.md"),
    ("outdoor", "map-resources-schemas-outdoor.md"),
    ("ocean", "map-resources-schemas-ocean.md"),
    ("cadastre", "map-resources-schemas-cadastre.md"),
    ("landcover", "map-resources-schemas-landcover.md"),
    ("omt-planet", "map-resources-schemas-omt-planet.md"),
    ("planet-lite", "map-resources-schemas-planet-lite.md"),
    ("countries", "map-resources-schemas-countries.md"),
    ("grid", "map-resources-schemas-grid.md"),
    ("land", "map-resources-schemas-land.md"),
    ("landform", "map-resources-schemas-landform.md"),
    ("ch-swisstopo-lbm", "map-resources-schemas-ch-swisstopo-lbm.md"),
    ("jp-gsi", "map-resources-schemas-jp-gsi.md"),
    ("jp-gsi-building", "map-resources-schemas-jp-gsi-building.md"),
    ("fr-cadastre", "map-resources-schemas-fr-cadastre.md"),
    ("nl-cartiqo", "map-resources-schemas-nl-cartiqo.md"),
    ("uk-openzoomstack", "map-resources-schemas-uk-openzoomstack.md"),
]

RASTER_TILESETS = [
    "satellite",
    "satellite-night",
    "terrain-rgb",
    "terrain-3d",
    "ocean-rgb",
    "hand-drawn-hillshading",
    "land-gradient",
    "weather",
]

API_SERVICES = ["cloud-api", "cloud-admin-api", "server-api", "server-admin-api"]

STATIC_PATH_OVERRIDES = {
    "references/map-resources-schemas-planet-v3.md": "/schema/planet/",
    "references/cloud-api-index.md": "/cloud/api/",
    "references/cloud-admin-api-index.md": "/cloud/admin-api/",
    "references/cloud-admin-api-tilesets.md": "/cloud/admin-api/tileset/",
    "references/cloud-admin-api-api-keys.md": "/cloud/admin-api/api-keys/",
    "references/cloud-admin-api-analytics.md": "/cloud/admin-api/analytics/",
    "references/sdk-js-geosplats.md": "/geosplats-sdk/api/",
    "references/mobile-sdks-android-api-root.md": "/mobile-sdk/android/api/",
    "references/mobile-sdks-ios-api-root.md": "/mobile-sdk/ios/api/",
    "references/mobile-sdks-ios-api-actors.md": "/mobile-sdk/ios/api/Actors/",
    "references/mobile-sdks-ios-api-classes.md": "/mobile-sdk/ios/api/Classes/",
    "references/mobile-sdks-ios-api-enums.md": "/mobile-sdk/ios/api/Enums/",
    "references/mobile-sdks-ios-api-extensions.md": "/mobile-sdk/ios/api/Extensions/",
    "references/mobile-sdks-ios-api-protocols.md": "/mobile-sdk/ios/api/Protocols/",
    "references/mobile-sdks-ios-api-structs.md": "/mobile-sdk/ios/api/Structs/",
}


def mcp_rpc(method: str, params: dict | None = None, req_id: int = 1, timeout: int = 25, retries: int = 3) -> dict:
    payload = json.dumps({"jsonrpc": "2.0", "id": req_id, "method": method, "params": params or {}}).encode("utf-8")
    last_err = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(
                MCP_URL,
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "Accept": "application/json, text/event-stream",
                    "User-Agent": "MapTiler-Skill-MCP-Sync/2.0",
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
            return data_obj
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(0.8 * (attempt + 1))
    raise RuntimeError(f"MCP {method} failed after {retries + 1} attempts: {last_err}")


def call_mcp_tool(tool_name: str, arguments: dict, req_id: int = 1, timeout: int = 25) -> str:
    data_obj = mcp_rpc("tools/call", {"name": tool_name, "arguments": arguments}, req_id=req_id, timeout=timeout)
    content = data_obj.get("result", {}).get("content", [])
    if content and isinstance(content, list):
        return "\n".join(c.get("text", "") for c in content if isinstance(c, dict))
    return ""


def read_mcp_resource(uri: str, req_id: int = 1, timeout: int = 25) -> str:
    data_obj = mcp_rpc("resources/read", {"uri": uri}, req_id=req_id, timeout=timeout)
    contents = data_obj.get("result", {}).get("contents", [])
    return "\n".join(c.get("text", "") for c in contents if isinstance(c, dict))


def sanitize_mcp_markdown(md: str) -> str:
    txt = (md or "").replace("\r\n", "\n")
    # Convert root-relative docs links `](/foo/bar)` -> `](https://docs.maptiler.com/foo/bar)`
    txt = re.sub(r"\]\((/[A-Za-z0-9_\-./#?=&]+)\)", r"](https://docs.maptiler.com\1)", txt)
    # Repair truncated links like `[building_label](` left without closing paren on same line
    txt = re.sub(r"\[([^\]]+)\]\((?![^\)\n]*\))", r"`\1`", txt)
    # Strip any accidental unresolved Liquid/Jekyll site template leaks if present
    txt = re.sub(r"\{\{site\.[^}]+\}\}", "", txt)
    return txt.strip() + "\n"


def is_valid_page_markdown(text: str) -> bool:
    stripped = (text or "").strip()
    if len(stripped) < 80:
        return False
    head_low = stripped[:400].lower()
    if "404 page not found" in head_low:
        return False
    first_low = stripped[:160].lower()
    if first_low.startswith(("# 404", "error executing", "page not found", "not found", "404", "{")):
        return False
    return True


def normalize_doc_path(url_or_path: str) -> str:
    p = url_or_path.strip().replace("\\", "/")
    p = re.sub(r"^https?://docs\.maptiler\.com", "", p)
    p = p.split("#", 1)[0].split("?", 1)[0]
    if p.endswith(".md"):
        p = p[:-3]
    if p.endswith("/index"):
        p = p[:-6]
    p = "/" + p.strip("/")
    return p if p == "/" else p + "/"


def extract_docs_path(text: str) -> str | None:
    head = text[:700]
    m = re.search(r"^#?\s*Source:\s*https?://docs\.maptiler\.com(/[^\s\r\n`>]+)", head, re.MULTILINE)
    if not m:
        m = re.search(r"URL:\s*`?https?://docs\.maptiler\.com(/[^\s\r\n`>]+)`?", head)
    if not m:
        return None
    # Windows-written headers may carry backslashes; always emit URL-style forward slashes
    return m.group(1).strip().rstrip("`").replace("\\", "/")


EXAMPLE_LINK_RE = re.compile(r"\]\((?:https?://docs\.maptiler\.com)?(/(?:[a-z0-9_-]+/)*examples/[a-z0-9_-]+)(?:/|\.md)?\)")


def discover_example_links(index_markdown: str) -> list[str]:
    """Return docs paths of individual example pages linked from an examples index page."""
    return sorted({m.group(1) + "/" for m in EXAMPLE_LINK_RE.finditer(index_markdown or "")})


def write_if_changed(path: Path, new_content: str, dry_run: bool) -> str:
    existing = path.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n") if path.exists() else None
    if existing == new_content:
        return "unchanged"
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(new_content, encoding="utf-8", newline="\n")
    return "updated"


# ---------------------------------------------------------------------------
# versions.md: the docs table from MCP plus one extra "Latest Release" column
# (npm / GitHub), extra rows for libraries the docs do not list yet, and short
# "Skill note" lines. run_eval.py strips these again for the versions parity check.
# ---------------------------------------------------------------------------
VERSIONS_HEADER = "| Variable Name in Templates | Library Name | Official Version |"
VERSIONS_HEADER_OUT = "| Variable Name in Templates | Library Name | Version |"
SKILL_NOTE = "> **Skill note:**"
LATEST_SOURCES = {  # Library Name in the docs table -> npm package or gh:owner/repo (tags)
    "MapTiler SDK JS": "@maptiler/sdk", "MapTiler Client JS": "@maptiler/client",
    "Geocoding Control": "@maptiler/geocoding-control", "Marker Layout": "@maptiler/marker-layout",
    "Elevation Profile": "@maptiler/elevation-profile-control", "Leaflet MapTiler SDK": "@maptiler/leaflet-maptilersdk",
    "AR Control": "@maptiler/ar-control", "MapTiler Weather JS": "@maptiler/weather",
    "MapTiler 3D Plugin": "@maptiler/3d", "MapTiler GeoSplats / WebGPU SDK": "@maptiler/geosplats",
    "MapTiler iOS (Swift)": "gh:maptiler/maptiler-sdk-swift", "MapTiler Android (Kotlin)": "gh:maptiler/maptiler-sdk-kotlin",
    "MapTiler Upload JS": "@maptiler/upload-js", "MapLibre GL JS": "maplibre-gl", "Leaflet": "leaflet",
    "OpenLayers": "ol", "ol-mapbox-style": "ol-mapbox-style",
    "Cesium": "cesium", "deck.gl": "deck.gl", "Three.js": "three", "Babylon.js": "babylonjs", "D3": "d3",
    "Turf": "@turf/turf", "lil-gui": "lil-gui", "Mapbox GL Draw": "@mapbox/mapbox-gl-draw",
    "SunCalc": "suncalc", "blueimp-md5": "blueimp-md5",
}
# Libraries the docs do not list yet: (variable, name, insert after variable, source, note)
MISSING_FROM_DOCS = [
    ("site.versions.routing-control", "MapTiler Routing Control", "site.versions.geocoding-control",
     "@maptiler/routing-control",
     "**MapTiler Routing Control** is not in the docs version list yet "
     "([recipe](../examples/routing-control-directions.md)); peers SDK v5 + Geocoding Control v4."),
]
USAGE_LINES = {  # Library Name -> where versions.md repeats its version below the table
    "MapTiler SDK JS": r"(maptiler-sdk-js/v)\d+(?:\.\d+)*",
    "MapTiler Android (Kotlin)": r"(maptiler-sdk-kotlin:)\d+(?:\.\d+)*",
}
IOS_BROKEN_SPM = "github.com/maptiler/maptiler-sdk-ios.git"
IOS_NOTE = ("iOS: the Swift Package Manager URL below (`maptiler-sdk-ios`) returns 404; use "
            "`.package(url: \"https://github.com/maptiler/maptiler-sdk-swift.git\", from: \"<version>\")`.")


def _http_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "maptiler-skills-sync", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_latest(source: str) -> str:
    """Latest release for an npm package or gh:owner/repo (highest semver-looking tag). '' on failure."""
    try:
        if source.startswith("gh:"):
            tags = _http_json(f"https://api.github.com/repos/{source[3:]}/tags?per_page=100")
            vers = []
            for t in tags:
                m = re.fullmatch(r"(?:[a-z-]+-)?v?(\d+)\.(\d+)\.(\d+)", t.get("name", ""))
                if m and not re.search(r"(alpha|beta|rc|pre)", t["name"]):
                    vers.append(tuple(int(x) for x in m.groups()))
            return ".".join(map(str, max(vers))) if vers else ""
        return str(_http_json(f"https://registry.npmjs.org/{source}/latest").get("version", ""))
    except Exception:
        return ""


def _previous_latest(previous_text: str) -> dict:
    """Version cells from the current versions.md, keyed by variable (reused when a lookup fails)."""
    out = {}
    for line in (previous_text or "").splitlines():
        if line.startswith("| `site.versions."):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3:
                out[cells[0].split("`")[1]] = cells[-1]
    return out


def build_versions_md(mcp_text: str, previous_text: str = "", latest_fn=fetch_latest) -> str:
    """Docs version table with ONE "Version" column holding the latest release (npm / GitHub).
    Falls back to last week's value, then to the docs version, when a lookup fails."""
    lines = mcp_text.replace("\r\n", "\n").rstrip().split("\n")
    prev = _previous_latest(previous_text)
    out, in_table, last_row_idx = [], False, None
    for line in lines:
        if line.strip() == VERSIONS_HEADER:
            in_table = True
            out.append(VERSIONS_HEADER_OUT)
            continue
        if in_table and line.startswith("| `site.versions."):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            var = cells[0].strip("`")
            name = cells[1].strip("*").strip()
            src = LATEST_SOURCES.get(name)
            latest = latest_fn(src) if src else ""
            if latest:
                prefix = "v" if cells[2].strip("`").startswith("v") else ""  # keep the docs' style per row
                cell = f"`{prefix}{latest}`"
            else:
                cell = prev.get(var) if prev.get(var, "—") != "—" else cells[2]  # last week, else the docs version
            out.append(f"| {cells[0]} | {cells[1]} | {cell} |")
            last_row_idx = len(out) - 1
            for mvar, mname, after, msrc, _note in MISSING_FROM_DOCS:
                if after == var and mvar not in mcp_text:
                    mlatest = latest_fn(msrc)
                    mcell = f"`v{mlatest}`" if mlatest else prev.get(mvar, "—")  # MapTiler CDN paths use v-prefixed versions
                    out.append(f"| `{mvar}` (proposed) | **{mname}** | {mcell} |")
                    last_row_idx = len(out) - 1
            continue
        if in_table and not line.startswith("|"):
            in_table = False
        out.append(line)
    if last_row_idx is not None:
        notes = [f"{SKILL_NOTE} \"Version\" is the latest release on npm / GitHub, refreshed by the weekly skill sync; docs.maptiler.com may still use an older version."]
        notes += [f"{SKILL_NOTE} {n}" for v, _n, _a, _s, n in MISSING_FROM_DOCS if v not in mcp_text]
        if IOS_BROKEN_SPM in mcp_text:
            notes.append(f"{SKILL_NOTE} {IOS_NOTE}")
        out[last_row_idx] = out[last_row_idx] + "".join("\n\n" + n for n in notes)
    text = "\n".join(out).rstrip() + "\n"
    # The usage lines below the table follow the table, not the docs' older numbers
    table = dict(re.findall(r"^\| `site\.versions\.[a-z0-9-]+`[^|]*\| \*\*([^*]+)\*\* \| `v?([0-9.]+)` \|$", text, re.M))
    for name, pattern in USAGE_LINES.items():
        if name in table:
            text = re.sub(pattern, lambda m: m.group(1) + table[name], text)
    return text


def sync_versions(skill_dir: Path, dry_run: bool) -> dict:
    versions_path = skill_dir / "references" / "versions.md"
    result = {"status": "unchanged", "path": str(versions_path)}
    try:
        mcp_text = call_mcp_tool("get_best_practices", {"topic": "versions"})
        normalized = mcp_text.replace("\r\n", "\n").rstrip() + "\n"
        if len(normalized) < 300 or "MapTiler SDK JS" not in normalized or "map style" not in normalized.lower():
            result["status"] = "skipped_invalid"
            return result
        previous = versions_path.read_text(encoding="utf-8", errors="ignore") if versions_path.exists() else ""
        content = build_versions_md(normalized, previous)
        status = write_if_changed(versions_path, content, dry_run)
        result["status"] = status
        result["bytes"] = len(content.encode("utf-8"))
        return result
    except Exception as exc:
        result["status"] = "error"
        result["error"] = str(exc)
        return result


def sync_stage_a_resources(skill_dir: Path, dry_run: bool) -> tuple[dict, str]:
    """Sync all 8 MCP resources + complex-dds-expressions-guide. Returns (counts, llms_index_text)."""
    counts = {"updated": 0, "unchanged": 0, "error": 0}
    llms_index_raw = ""

    # 1. All 8 resources
    for idx, (uri, fname) in enumerate(MCP_RESOURCE_TARGETS.items(), start=10):
        try:
            raw = read_mcp_resource(uri, req_id=idx)
            if uri == "maptiler://docs/llms-index":
                llms_index_raw = raw
            body = sanitize_mcp_markdown(raw)
            out = f"<!-- Source URI: {uri} -->\n{SYNC_MARKER_RES}\n\n{body}"
            st = write_if_changed(skill_dir / "references" / fname, out, dry_run)
            counts[st] += 1
        except Exception:
            counts["error"] += 1

    # 2. Best practices: complex-dds-expressions-guide
    try:
        dds_raw = call_mcp_tool("get_best_practices", {"topic": "complex-dds-expressions-guide"}, req_id=25)
        body = sanitize_mcp_markdown(dds_raw)
        out = f"<!-- Source: get_best_practices(topic='complex-dds-expressions-guide') -->\n\n{body}"
        st = write_if_changed(skill_dir / "references" / "complex-dds-expressions-guide.md", out, dry_run)
        counts[st] += 1
    except Exception:
        counts["error"] += 1

    return counts, llms_index_raw


def render_schema_markdown(data: dict, page_extra_md: str = "") -> str:
    tileset = data.get("tileset", "")
    name = data.get("name", tileset)
    stype = data.get("type", "unknown")
    doc_url = data.get("doc_url") or f"/{'schema-raster' if stype == 'raster' else 'schema'}/{tileset}/"
    if not doc_url.startswith("/"):
        doc_url = "/" + doc_url
    lines = [
        f"# Source: https://docs.maptiler.com{doc_url}",
        SYNC_MARKER_SCHEMA,
        "",
        f"# {name} (`{tileset}` — {stype})",
        "",
    ]
    if data.get("description"):
        lines.append(str(data["description"]).strip())
        lines.append("")
    if data.get("notice"):
        lines.append(f"> **Notice:** {str(data['notice']).strip()}")
        lines.append("")
    if data.get("summary"):
        lines.append(str(data["summary"]).strip())
        lines.append("")

    # Raster / general metadata fields
    meta_fields = [
        ("Format", data.get("format")),
        ("Resolution", data.get("resolution")),
        ("Max Zoom", data.get("max_zoom")),
        ("Zoom Range", data.get("zoom_range")),
        ("Layer Count", data.get("layer_count")),
        ("Attribution", data.get("attribution")),
    ]
    meta_rows = [(k, v) for k, v in meta_fields if v not in (None, "", [])]
    if meta_rows:
        lines.append("## Tileset Metadata")
        lines.append("")
        for k, v in meta_rows:
            lines.append(f"- **{k}:** {v}")
        lines.append("")

    layers = data.get("layers") or []
    if layers:
        lines.append("## Layers")
        lines.append("")
        for layer in layers:
            lname = layer.get("name", "unnamed")
            lines.append(f"### `{lname}`")
            lines.append("")
            if layer.get("description"):
                lines.append(str(layer["description"]).strip())
                lines.append("")
            props = []
            for lbl, key in (("Geometry", "geometry_type"), ("Zoom", "zoom_range"), ("Block", "block"), ("Unique ID", "unique_id")):
                val = layer.get(key)
                if val not in (None, ""):
                    props.append(f"{lbl}: `{val}`")
            if props:
                lines.append("- " + " · ".join(props))
                lines.append("")
            fields = layer.get("fields") or {}
            if fields:
                lines.append("**Fields:**")
                lines.append("")
                for fname, fmeta in fields.items():
                    if isinstance(fmeta, dict):
                        fdesc = str(fmeta.get("description") or "").replace("\n", " ").strip()
                        vals = fmeta.get("values") or fmeta.get("enum") or []
                        val_str = ""
                        if isinstance(vals, list) and vals:
                            shown = ", ".join(f"`{v}`" for v in vals[:30])
                            extra = f" *(+{len(vals)-30} more)*" if len(vals) > 30 else ""
                            val_str = f" Values: {shown}{extra}"
                        lines.append(f"- **`{fname}`**: {fdesc}{val_str}".strip())
                    else:
                        lines.append(f"- **`{fname}`**: {fmeta}")
                lines.append("")

    if page_extra_md:
        lines.append("---")
        lines.append("")
        lines.append("## Full Documentation Page")
        lines.append("")
        lines.append(page_extra_md.strip())
        lines.append("")

    return sanitize_mcp_markdown("\n".join(lines))


def sync_stage_b_schemas(skill_dir: Path, dry_run: bool, workers: int) -> dict:
    counts = {"updated": 0, "unchanged": 0, "error": 0}
    jobs = [(ts, skill_dir / "references" / fname, False) for ts, fname in VECTOR_TILESETS]
    for rts in RASTER_TILESETS:
        jobs.append((rts, skill_dir / "references" / f"map-resources-schemas-raster-{rts}.md", True))

    def run_one(ts_id: str, out_path: Path, is_raster: bool) -> str:
        raw = call_mcp_tool("get_schema", {"tileset": ts_id}, req_id=30, timeout=30)
        data = json.loads(raw)
        extra_md = ""
        if is_raster:
            doc_p = data.get("doc_url") or f"/schema-raster/{ts_id}/"
            try:
                page_txt = call_mcp_tool("read_page", {"url_or_path": doc_p}, req_id=31, timeout=20)
                if is_valid_page_markdown(page_txt):
                    extra_md = page_txt
            except Exception:
                pass
        md = render_schema_markdown(data, extra_md)
        return write_if_changed(out_path, md, dry_run)

    with concurrent.futures.ThreadPoolExecutor(max_workers=min(workers, 6)) as pool:
        futs = [pool.submit(run_one, ts, path, is_r) for ts, path, is_r in jobs]
        for fut in concurrent.futures.as_completed(futs):
            try:
                st = fut.result()
                counts[st] += 1
            except Exception:
                counts["error"] += 1
    return counts


def render_openapi_markdown(data: dict) -> str:
    svc = data.get("service", "")
    title = data.get("service_title", svc)
    ver = data.get("version", "")
    base_url = data.get("base_url", "")
    auth = data.get("authentication", {})
    endpoints = data.get("endpoints") or []

    lines = [
        f"<!-- Source: get_api_spec(service='{svc}', endpoint='/') -->",
        SYNC_MARKER_API,
        "",
        f"# {title} (`{svc}`{f' v{ver}' if ver else ''})",
        "",
        f"- **Base URL:** `{base_url}`",
        f"- **Matched Endpoints:** {len(endpoints)}",
    ]
    if isinstance(auth, dict) and auth:
        lines.append(f"- **Authentication:** `{auth.get('type', '')}` (`{auth.get('name', '')}` in `{auth.get('in', '')}`) — {auth.get('description', '')}")
    lines.append("")

    for ep in endpoints:
        method = ep.get("method", "GET")
        path = ep.get("path", "")
        summary = ep.get("summary", "")
        lines.append(f"## `{method} {path}`" + (f" — {summary}" if summary else ""))
        lines.append("")
        if ep.get("tags"):
            lines.append(f"- **Tags:** {', '.join(ep['tags'])}")
        if ep.get("url_format"):
            lines.append(f"- **URL Format:** `{ep['url_format']}`")
        if ep.get("deprecated"):
            lines.append("- **Deprecated:** `true`")
        if ep.get("description"):
            lines.append("")
            lines.append(str(ep["description"]).strip())

        for p_label, p_key in (("Path Parameters", "path_parameters"), ("Query Parameters", "query_parameters"), ("Header Parameters", "header_parameters")):
            plist = ep.get(p_key) or []
            if plist:
                lines.append("")
                lines.append(f"**{p_label}:**")
                for p in plist:
                    req_tag = "required" if p.get("required") else "optional"
                    ptype = p.get("type", "string")
                    pdesc = str(p.get("description") or "").replace("\n", " ").strip()
                    ex = f" (example: `{p['example']}`)" if p.get("example") not in (None, "") else ""
                    lines.append(f"- `{p.get('name')}` (`{ptype}`, {req_tag}): {pdesc}{ex}".strip())

        req_body = ep.get("request_body") or ep.get("requestBody")
        if isinstance(req_body, dict) and req_body:
            lines.append("")
            content_types = req_body.get("content_types") or list((req_body.get("content") or {}).keys())
            lines.append(f"**Request Body:** `required={req_body.get('required', False)}`, content-types=`{content_types}`")
            if req_body.get("description"):
                lines.append(f"  {str(req_body['description']).strip()}")

        responses = ep.get("responses") or {}
        if responses:
            lines.append("")
            lines.append("**Responses:**")
            for code, rmeta in responses.items():
                if isinstance(rmeta, dict):
                    rdesc = str(rmeta.get("description") or "").replace("\n", " ").strip()
                    ct = rmeta.get("content_type") or ""
                    lines.append(f"- `{code}` ({ct}): {rdesc}" if ct else f"- `{code}`: {rdesc}")
                else:
                    lines.append(f"- `{code}`: {rmeta}")
        lines.append("")

    return sanitize_mcp_markdown("\n".join(lines))


def sync_stage_c_openapi(skill_dir: Path, dry_run: bool) -> dict:
    counts = {"updated": 0, "unchanged": 0, "error": 0}
    for idx, svc in enumerate(API_SERVICES, start=50):
        try:
            raw = call_mcp_tool("get_api_spec", {"service": svc, "endpoint": "/"}, req_id=idx, timeout=30)
            data = json.loads(raw)
            md = render_openapi_markdown(data)
            st = write_if_changed(skill_dir / "references" / f"openapi-{svc}.md", md, dry_run)
            counts[st] += 1
        except Exception:
            counts["error"] += 1
    return counts


def route_llms_url_to_target(norm_path: str) -> tuple[str, str]:
    """Map normalized `/section/subpage/` from llms-index -> ('references'|'examples', filename)."""
    rel = norm_path.strip("/")
    parts = [p for p in rel.split("/") if p]
    if not parts:
        return "references", "docs-index.md"

    # Example overview index pages (e.g. `sdk-js/examples`, `react/examples`)
    if parts[-1] == "examples":
        prefix = "-".join(parts[:-1]).replace("_", "-")
        return "references", f"{prefix}-examples-index.md"

    # Individual example pages (`*/examples/<slug>`)
    if "examples" in parts:
        idx = parts.index("examples")
        prefix = parts[0]
        if prefix == "mobile-sdk" and len(parts) > 1:
            prefix = parts[1]
        elif prefix == "sdk-js" and len(parts) > 2 and parts[1] == "modules":
            prefix = f"sdk-js-{parts[2]}"
        elif len(parts) > 2 and parts[1] in ("sdk-js", "maplibre", "leaflet") and idx > 1:
            prefix = f"{parts[0]}-{parts[1]}"
        slug = "-".join(parts[idx + 1 :]).replace("_", "-")
        return "examples", f"examples-{prefix}-{slug}.md".replace("--", "-")

    # Reference pages
    if parts[0] == "cloud" and len(parts) >= 2 and parts[1] == "api":
        rest = "-".join(parts[2:]) or "index"
        return "references", f"cloud-api-{rest}.md".replace("_", "-")
    if parts[0] == "cloud" and len(parts) >= 2 and parts[1] == "admin-api":
        rest = "-".join(parts[2:]) or "index"
        return "references", f"cloud-admin-api-{rest}.md".replace("_", "-")
    if parts[0] == "server" and len(parts) >= 2 and parts[1] == "api":
        rest = "-".join(parts[2:]) or "index"
        return "references", f"on-prem-server-api-{rest}.md".replace("_", "-")
    if parts[0] == "server" and len(parts) >= 2 and parts[1] == "admin-api":
        rest = "-".join(parts[2:]) or "index"
        return "references", f"on-prem-server-admin-api-{rest}.md".replace("_", "-")
    if parts[0] == "server":
        rest = "-".join(parts[1:]) or "index"
        return "references", f"on-prem-server-{rest}.md".replace("_", "-")
    if parts[0] == "engine":
        rest = "-".join(parts[1:]) or "index"
        return "references", f"on-prem-engine-{rest}.md".replace("_", "-")
    if parts[0] == "gl-style-specification":
        rest = "-".join(parts[1:]) or "overview"
        return "references", f"map-resources-specifications-{rest}.md".replace("_", "-")
    if parts[0] == "sdk-js" and len(parts) >= 2 and parts[1] == "modules":
        rest = "-".join(parts[2:]) or "index"
        return "references", f"sdk-js-module-{rest}.md".replace("_", "-")
    if parts[0] == "sdk-js":
        rest = "-".join(parts[1:]) or "index"
        return "references", f"sdk-js-{rest}.md".replace("_", "-")
    if parts[0] == "guides":
        rest = "-".join(parts[1:]) or "index"
        return "references", f"guides-{rest}.md".replace("_", "-")
    if parts[0] == "updates":
        rest = "-".join(parts[1:]) or "index"
        return "references", f"updates-{rest}.md".replace("_", "-")

    slug = "-".join(parts).replace("_", "-")
    return "references", f"{slug}.md"


def build_android_subpackage_map() -> dict[str, str]:
    """Fetch /mobile-sdk/android/api/ links to map package filenames to canonical URLs."""
    mapping = {}
    try:
        txt = call_mcp_tool("read_page", {"url_or_path": "/mobile-sdk/android/api/"}, req_id=60)
        for url in re.findall(r"https://docs\.maptiler\.com(/mobile-sdk/android/api/[^)\s]+)", txt):
            pkg = url.rstrip("/").split("/")[-1]
            compact = re.sub(r"[^a-z0-9]", "", pkg.lower())
            mapping[compact] = normalize_doc_path(url)
    except Exception:
        pass
    return mapping


def sync_stage_d_pages(skill_dir: Path, llms_index_raw: str, dry_run: bool, workers: int, limit: int) -> dict:
    android_map = build_android_subpackage_map()

    # Track target paths keyed by absolute Path -> (docs_path, is_existing_non_source)
    job_map: dict[Path, tuple[str, bool]] = {}
    covered_norm_paths: set[str] = set()

    # Always mark Stage B / Stage A curated schema & doc URLs covered so we don't duplicate
    for ts, _ in VECTOR_TILESETS:
        covered_norm_paths.add(normalize_doc_path(f"/schema/{ts}/"))
    for rts in RASTER_TILESETS:
        covered_norm_paths.add(normalize_doc_path(f"/schema-raster/{rts}/"))

    def register_existing(p: Path, rel_key: str):
        existing = p.read_text(encoding="utf-8", errors="ignore")
        src = extract_docs_path(existing)
        if src:
            np = normalize_doc_path(src)
            job_map[p] = (src, False)
            covered_norm_paths.add(np)
            return
        if rel_key in STATIC_PATH_OVERRIDES:
            src = STATIC_PATH_OVERRIDES[rel_key]
            job_map[p] = (src, True)
            covered_norm_paths.add(normalize_doc_path(src))
            return
        if p.name.startswith("mobile-sdks-android-api-com-"):
            raw_pkg = p.stem[len("mobile-sdks-android-api-"):]
            compact = re.sub(r"[^a-z0-9]", "", raw_pkg.lower())
            if compact in android_map:
                src = android_map[compact]
                job_map[p] = (src, True)
                covered_norm_paths.add(src)
                return
            dotted = raw_pkg.replace("-", ".")
            job_map[p] = (f"/mobile-sdk/android/api/-map-tiler-s-d-k/{dotted}/", True)

    schema_and_stage_files = set(MCP_RESOURCE_TARGETS.values()) | {f for _, f in VECTOR_TILESETS} | {
        f"map-resources-schemas-raster-{r}.md" for r in RASTER_TILESETS
    } | {f"openapi-{s}.md" for s in API_SERVICES} | {"complex-dds-expressions-guide.md"}

    for p in sorted((skill_dir / "references").glob("*.md")):
        if p.name in CURATED_REFS or (p.name in schema_and_stage_files and f"references/{p.name}" not in STATIC_PATH_OVERRIDES):
            continue
        register_existing(p, f"references/{p.name}")

    for p in sorted((skill_dir / "examples").glob("examples-*.md")):
        register_existing(p, f"examples/{p.name}")

    # Auto-discover every remaining URL from maptiler://docs/llms-index
    discovered_added = 0
    for line in llms_index_raw.splitlines():
        for m in re.finditer(r"\]\((https?://docs\.maptiler\.com/[^)]+)\)", line):
            url = m.group(1).strip()
            if url.endswith(("/llms-full.txt", "/sitemap.xml")):
                continue
            np = normalize_doc_path(url)
            if np in covered_norm_paths:
                continue
            covered_norm_paths.add(np)
            folder, fname = route_llms_url_to_target(np)
            target_path = skill_dir / folder / fname
            if target_path in job_map or fname in CURATED_REFS or fname in schema_and_stage_files:
                target_path = skill_dir / folder / f"{Path(fname).stem}-overview.md"
            if target_path not in job_map:
                job_map[target_path] = (np, False)
                discovered_added += 1

    # llms-index lists only the example *index* pages, so new individual examples (e.g. the
    # 18 routing-control examples) would never be fetched. Follow every example link on each
    # examples index page and add the pages the skill does not have yet.
    examples_added = 0
    index_paths = sorted({normalize_doc_path(d) for d, _ in job_map.values() if normalize_doc_path(d).endswith("/examples/")})

    def read_index(docs_path: str) -> str:
        try:
            return call_mcp_tool("read_page", {"url_or_path": docs_path})
        except Exception as exc:
            print(f"  WARN  examples index {docs_path}: {exc}")
            return ""

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        index_pages = list(pool.map(read_index, index_paths))
    for page in index_pages:
        for path in discover_example_links(page):
            np = normalize_doc_path(path)
            if np in covered_norm_paths:
                continue
            covered_norm_paths.add(np)
            folder, fname = route_llms_url_to_target(np)
            target_path = skill_dir / folder / fname
            if target_path in job_map or target_path.exists():
                continue
            job_map[target_path] = (np, False)
            examples_added += 1

    targets = sorted(job_map.items(), key=lambda kv: str(kv[0]))
    if limit > 0:
        targets = targets[:limit]

    counts = {
        "updated": 0,
        "unchanged": 0,
        "skipped_no_source": 0,
        "skipped_not_found": 0,
        "error": 0,
        "discovered_from_llms_index": discovered_added,
        "discovered_from_examples_indexes": examples_added,
    }
    sample_skipped = []
    errors = []

    # Check any remaining files still untracked (for transparency)
    for p in sorted((skill_dir / "references").glob("*.md")):
        if p.name not in CURATED_REFS and p.name not in schema_and_stage_files and p not in job_map:
            counts["skipped_no_source"] += 1

    def run_page(out_path: Path, docs_path: str, preserve_on_404: bool) -> tuple[str, str]:
        try:
            mcp_md = call_mcp_tool("read_page", {"url_or_path": docs_path})
        except Exception as exc:
            return "error", f"{out_path.name}: {exc}"

        if not is_valid_page_markdown(mcp_md):
            if preserve_on_404 and out_path.exists():
                return "unchanged", f"{out_path.name} (kept existing on 404)"
            return "skipped_not_found", f"{out_path.name} ({docs_path})"

        body = sanitize_mcp_markdown(mcp_md)
        new_content = f"# Source: https://docs.maptiler.com{docs_path}\n{SYNC_MARKER_READ}\n\n{body}"
        st = write_if_changed(out_path, new_content, dry_run)
        return st, out_path.name

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(run_page, p, docs_p, keep) for p, (docs_p, keep) in targets]
        for fut in concurrent.futures.as_completed(futs):
            status, detail = fut.result()
            counts[status] = counts.get(status, 0) + 1
            if status == "skipped_not_found" and len(sample_skipped) < 15:
                sample_skipped.append(detail)
            elif status == "error":
                errors.append(detail)

    return {
        "targets": len(targets),
        "counts": counts,
        "sample_skipped_not_found": sample_skipped,
        "errors": errors[:20],
    }


def main():
    parser = argparse.ArgumentParser(description="1:1 Full MCP sync for MapTiler Agent Skill.")
    parser.add_argument("--skill-dir", default="skills/maptiler", help="Path to skills/maptiler directory")
    parser.add_argument("--workers", type=int, default=6, help="Concurrent read_page requests")
    parser.add_argument("--limit", type=int, default=0, help="Limit number of Stage D page jobs (0 = all)")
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

    stage_a, llms_raw = sync_stage_a_resources(skill_dir, args.dry_run)
    print(f"Stage A (resources + best_practices): {stage_a}")

    stage_b = sync_stage_b_schemas(skill_dir, args.dry_run, args.workers)
    print(f"Stage B (29 vector/raster schemas):   {stage_b}")

    stage_c = sync_stage_c_openapi(skill_dir, args.dry_run)
    print(f"Stage C (4 OpenAPI 3.1 services):     {stage_c}")

    stage_d = sync_stage_d_pages(skill_dir, llms_raw, args.dry_run, args.workers, args.limit)
    print(f"Stage D (pages + llms-index):         targets={stage_d['targets']} counts={stage_d['counts']}")

    elapsed = round(time.time() - t0, 2)
    total_bytes = sum(p.stat().st_size for p in skill_dir.rglob("*") if p.is_file())
    total_errors = stage_a["error"] + stage_b["error"] + stage_c["error"] + stage_d["counts"]["error"]

    summary = {
        "mcp_url": MCP_URL,
        "dry_run": args.dry_run,
        "elapsed_seconds": elapsed,
        "versions": versions_res,
        "stage_a_resources": stage_a,
        "stage_b_schemas": stage_b,
        "stage_c_openapi": stage_c,
        "stage_d_pages": stage_d,
        "skill_total_bytes": total_bytes,
    }

    print(f"Done in {elapsed}s | total_errors={total_errors} | skill_size={total_bytes/1024/1024:.2f} MB")
    if args.report:
        rp = Path(args.report)
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    if not args.dry_run:
        try:
            from build_indexes import build_all
        except ImportError:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            from build_indexes import build_all
        idx = build_all(skill_dir)
        print(f"Indexes rebuilt: {idx}")
        from recipe_versions import process as update_recipe_versions
        changed = update_recipe_versions(skill_dir, write=True)
        print(f"Recipe CDN versions updated to versions.md: {len(changed)}")

    total_ops = max(1, stage_d["targets"] + 42)
    if total_errors / total_ops > 0.05:
        sys.exit(2)


if __name__ == "__main__":
    main()
