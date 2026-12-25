#!/usr/bin/env python3
"""
3-Layer Evaluation Harness for MapTiler Agent Skill.

Evaluates:
1. Live MCP Layer (`mcp`): Verifies hosted https://docs.maptiler.com/mcp handshake,
   all 7 tools, 8 resources, versions parity with local versions.md, and per-eval MCP checks.
2. Offline Fallback Layer (`fallback`): Simulates MCP unavailability and audits every
   eval case's local fallback files, anti-pattern rules, zero template leaks, and
   curated flagship recipe integrity.
3. Headless Chromium Runtime Layer (`playwright`): Serves all standalone HTML flagship
   recipes over HTTP and executes them in headless Chromium, asserting zero uncaught JS
   errors, non-zero map container dimensions, mounted canvas/Leaflet panes, WebGPU
   fallback guard, and zero forbidden vendor/legacy URLs. With a MapTiler API key
   (--maptiler-api-key / $MAPTILER_API_KEY) the real styles and tiles load, rejected
   requests fail the check, and every layer a page adds must really be on the map.

The optional LLM layer lets a model answer all evals.json prompts. An answer passes only if it is
complete, contains what `llm_check` in evals.json asks for, has no forbidden pattern, and its page
runs without errors and without dropped layers.

Optional: `--llm-url http://127.0.0.1:11434/v1/chat/completions --model qwen2.5-coder:7b`
Hosted Claude: `--llm-url https://api.anthropic.com/v1/chat/completions --model claude-sonnet-5-5 --temperature none` with $LLM_API_KEY set
runs the prompt benchmark against an OpenAI-compatible local LLM endpoint (Ollama / LM Studio).
"""

import argparse
import functools
import http.client
import http.server
import json
import os
import re
import socketserver
import sys
import tempfile
import threading
import time
import urllib.error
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
    ("non-maptiler-routing-profile", r"profile\s*:\s*['\"](?:walking|driving|cycling|foot|bike|walk|drive)['\"]"),
    ("v4-marker-addTo", r"new\s+maptilersdk\.Marker\([^;]*?\)\s*(?:\.\w+\([^;]*?\)\s*)*\.addTo\(map\)"),
]



def docs_view_of_versions(text: str) -> str:
    """Normalize versions.md (or the live MCP text) for the parity check: drop the skill's extras
    (proposed rows, Skill note lines) and the version cells, which the skill sync replaces with
    the latest releases. Everything else must match the live docs word for word."""
    text = text.replace("\r\n", "\n")
    text = re.sub(r"(?:\n\n> \*\*Skill note:\*\*[^\n]*)+", "", text)
    text = re.sub(r"(maptiler-sdk-js/v|maptiler-sdk-kotlin:)\d+(?:\.\d+)*", r"\1*", text)
    out = []
    for line in text.split("\n"):
        if line.startswith("| `site.versions.") and "(proposed)" in line:
            continue
        if line.startswith("| `site.versions."):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            line = f"| {cells[0]} | {cells[1]} |"
        elif line.startswith("| Variable Name in Templates"):
            line = "| Variable Name in Templates | Library Name |"
        out.append(line)
    return "\n".join(out).strip()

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
        mcp_ver_txt = docs_view_of_versions(mcp_ver["result"]["content"][0]["text"])
        local_ver_txt = docs_view_of_versions((skill_dir / "references" / "versions.md").read_text(encoding="utf-8"))
        in_sync = mcp_ver_txt == local_ver_txt
        record("mcp.versions_parity", in_sync, "local versions.md matches live MCP (version numbers aside)" if in_sync else "versions.md differs from live MCP", (time.time() - t0) * 1000)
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
        missing_req = []
        for req in case.get("required_patterns", []):
            if req not in combined_text:
                missing_req.append(req)

        ok = not missing_files and not bad_hits and not missing_req
        record(
            f"fallback.eval_{case['id']}_{case['name']}",
            ok,
            f"files={len(case.get('fallback_files', []))}, missing_files={missing_files}, bad_code={bad_hits}, missing_req={missing_req}",
        )

    # 3. Audit all flagship recipes for zero leaks / zero forbidden code patterns
    flagship = sorted(
        p for p in (skill_dir / "examples").glob("*.md")
        if not p.name.startswith("examples-") and p.name != "INDEX.md"
    )
    for p in flagship:
        txt = p.read_text(encoding="utf-8")
        code_blocks = "\n".join(re.findall(r"```[a-zA-Z0-9_-]*\n(.*?)```", txt, re.DOTALL))
        hits = [label for label, rx in FORBIDDEN_CODE_REGEXES if re.search(rx, code_blocks)]
        is_html_recipe = "```html" in txt
        # Container height applies to browser map recipes only (not Node/backend recipes)
        has_container_height = (not is_html_recipe) or ("height: 100vh" in txt or "height: '100vh'" in txt)
        ok = not hits and has_container_height and "{{site." not in txt
        record(f"fallback.recipe_{p.name}", ok, f"forbidden={hits}, container_height={has_container_height}")

    # Recipe CDN versions must equal references/versions.md (except the documented pins)
    rv_script = skill_dir.resolve().parents[1] / ".github" / "scripts" / "recipe_versions.py"
    if rv_script.exists():
        import importlib.util
        spec = importlib.util.spec_from_file_location("recipe_versions", rv_script)
        rv = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rv)
        drift = rv.process(skill_dir, write=False)
        record("fallback.recipe_versions", not drift, f"drift={len(drift)} {drift[:3]}")
    else:
        record("fallback.recipe_versions", True, "skipped (recipe_versions.py not found outside the repo)")

    # Catalog coverage: every offline file must be reachable from SKILL.md or a folder INDEX.md
    reachable = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    for sub in ("references", "examples"):
        reachable += (skill_dir / sub / "INDEX.md").read_text(encoding="utf-8")
    orphans = [f"{p.parent.name}/{p.name}" for sub in ("references", "examples")
               for p in sorted((skill_dir / sub).glob("*.md"))
               if p.name != "INDEX.md" and f"({p.name})" not in reachable and f"/{p.name})" not in reachable]
    record("fallback.catalog_coverage", not orphans, f"orphans={len(orphans)} {orphans[:5]}")

    # Source headers must be valid docs URLs (no Windows backslashes)
    bad_src = []
    for p in sorted((skill_dir / "references").glob("*.md")) + sorted((skill_dir / "examples").glob("*.md")):
        head = p.read_text(encoding="utf-8", errors="ignore")[:300]
        m = re.search(r"^# Source: (\S+)", head, re.M)
        if m and ("\\" in m.group(1) or not m.group(1).startswith("https://docs.maptiler.com/")):
            bad_src.append(p.name)
    record("fallback.source_headers", not bad_src, f"bad={len(bad_src)} {bad_src[:5]}")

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


# Records every map.addLayer() call whose layer is not on the map afterwards. MapLibre drops a layer
# with an unknown `beforeId`, and the SDK hides that error, so nothing shows up in the console.
LAYER_PROBE = """(s) => {
  window.__layers = { added: [], dropped: [], maps: new Set() };
  const proto = s.Map.prototype, addLayer = proto.addLayer;
  for (const name of ['on', 'once']) {  // every map calls these while it starts: remember it for MAPS_DRAWN
    const listen = proto[name];
    proto[name] = function (...args) { window.__layers.maps.add(this); return listen.apply(this, args); };
  }
  proto.addLayer = function (layer, before) {
    const result = addLayer.call(this, layer, before);
    const id = layer && layer.id;
    if (id === 'Cubemap Layer' || id === 'Halo Layer') return result;  // the SDK's own space and halo
    (this.getLayer(id) ? window.__layers.added : window.__layers.dropped).push(before ? `${id} (before ${before})` : String(id));
    return result;
  };
}"""
# True when every map on the page has drawn all its tiles; pages without an SDK map get 8 seconds
MAPS_DRAWN = """() => {
  const maps = window.__layers ? [...window.__layers.maps] : [];
  return maps.length ? maps.every((m) => { try { return m.loaded() && m.areTilesLoaded(); } catch { return true; } }) : performance.now() > 8000;
}"""
BLANK_PNG_BYTES = 40_000  # a 1280x800 screenshot of an empty page is far smaller, a drawn map far larger
ESM_SDK_RE = re.compile(r"https://cdn\.maptiler\.com/maptiler-sdk-js/v[^/'\"]+/maptiler-sdk(?:\.min)?\.mjs")
UMD_SDK_RE = re.compile(r"<script[^>]+maptiler-sdk\.umd(?:\.min)?\.js[^>]*>\s*</script>")


def add_real_key(target, api_key: str) -> None:
    """Pages keep the placeholder. The real key is put into MapTiler API requests on their way out, so it
    cannot show up in a page, a console message or a screenshot (reports of public repos are public)."""
    def forward(route):
        url = re.sub(r"([?&]key=)[^&#]*", lambda m: m.group(1) + api_key, route.request.url)
        try:
            route.continue_(url=url)
        except Exception:  # the page was closed while this request was on its way
            pass

    if api_key:
        target.route(re.compile(r"^https://api\.maptiler\.(com|eu)/"), forward)


def prepare_page(html: str) -> str:
    """Insert the layer probe before the page's own scripts."""
    esm = ESM_SDK_RE.search(html)
    first_module = re.search(r"<script[^>]*type=[\"']module[\"'][^>]*>", html)
    if esm and first_module:
        probe = f'<script type="module">import * as s from "{esm.group(0)}"; ({LAYER_PROBE})(s);</script>\n'
        return html[: first_module.start()] + probe + html[first_module.start():]
    umd = UMD_SDK_RE.search(html)
    if umd:
        return html[: umd.end()] + f"\n<script>({LAYER_PROBE})(window.maptilersdk);</script>" + html[umd.end():]
    return html


def wait_until_drawn(page, api_key: str) -> None:
    """With a real key wait for the maps, not for a fixed time: CI machines draw 3D maps slowly."""
    if not api_key:
        page.wait_for_timeout(1500)
        return
    for seconds in (30, 15):  # the second round is for layers a page adds after its first picture
        try:
            page.wait_for_function(MAPS_DRAWN, timeout=seconds * 1000)
        except Exception:  # an animated layer (e.g. wind) never comes to rest
            pass
        page.wait_for_timeout(2500)


def take_picture(page) -> bytes:
    """A 3D map can keep a machine without a GPU busy for a long time: be patient and try twice."""
    problem = None
    for _ in range(2):
        try:
            return page.screenshot(timeout=60_000)
        except Exception as exc:
            problem = exc
    raise RuntimeError(f"no screenshot possible: {str(problem).splitlines()[0]}")


def redact(text: str, api_key: str) -> str:
    return text.replace(api_key, "***") if api_key else text


def eval_playwright_layer(skill_dir: Path, api_key: str = "", shots_dir: Path | None = None) -> dict:
    print(f"\n=== Layer 3: Headless Chromium Playwright Execution Across Standalone Recipes (real API key: {bool(api_key)}) ===")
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
                (tmp / out_name).write_text(prepare_page(html), encoding="utf-8")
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
                    browser = pw.chromium.launch(headless=True, args=["--enable-webgl", "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader"])
                    context = browser.new_context(viewport={"width": 1280, "height": 800})
                    add_real_key(context, api_key)

                    for md_name, html_name in html_recipes:
                        page = context.new_page()
                        page_errors = []
                        console_errors = []
                        bad_requests = []
                        unexpected_404s = []

                        page.on("pageerror", lambda err: page_errors.append(str(err)))

                        def on_console(msg):
                            if msg.type == "error" and "favicon.ico" not in str(msg.location):
                                txt = msg.text
                                # Expected auth failures when the recipes run with the placeholder key
                                if not api_key and any(tok in txt for tok in ("403", "401", "Failed to load resource", "Failed to fetch", "AJAXError")):
                                    return
                                console_errors.append(txt)

                        def on_response(resp):
                            u = resp.url
                            if any(b in u for b in ("api.mapbox.com", "streets-v2", "basic-v2")):
                                bad_requests.append(f"{resp.status} {u}")
                            # Script / CSS CDN asset 404s must fail
                            if resp.status == 404 and "127.0.0.1" not in u and "api.maptiler.com" not in u:
                                unexpected_404s.append(f"404 {u}")
                            # With a real key a rejected MapTiler request is a real problem
                            if api_key and resp.status in (400, 401, 403) and "api.maptiler." in u and "/images/" not in u:
                                bad_requests.append(redact(f"{resp.status} {u}", api_key)[:160])

                        page.on("console", on_console)
                        page.on("response", on_response)

                        t0 = time.time()
                        try:
                            url = f"http://127.0.0.1:{port}/{html_name}"
                            page.goto(url, wait_until="domcontentloaded", timeout=15000)
                            wait_until_drawn(page, api_key)
                            elapsed = (time.time() - t0) * 1000
                            dropped = page.evaluate("() => window.__layers ? window.__layers.dropped : []")

                            dom = page.evaluate(r"""() => {
                                const mapEl = document.getElementById('map');
                                const rect = mapEl ? mapEl.getBoundingClientRect() : { width: 0, height: 0 };
                                const canvasCount = document.querySelectorAll('canvas').length;
                                const leafletCount = document.querySelectorAll('.leaflet-pane').length;
                                const webGpuErr = document.getElementById('webGpuError');
                                const webGpuBannerVisible = webGpuErr ? !webGpuErr.classList.contains('hidden') : false;
                                const staticImgCount = [...document.querySelectorAll('img')].filter((i) => /api\.maptiler\.(com|eu)\/maps\/[^/]+\/static\//.test(i.src)).length;
                                const statusEl = document.getElementById('status');
                                const statusText = statusEl ? statusEl.textContent : '';
                                return {
                                    staticImgCount,
                                    statusText,
                                    width: rect.width,
                                    height: rect.height,
                                    canvasCount,
                                    leafletCount,
                                    webGpuBannerVisible
                                };
                            }""")

                            png = take_picture(page) if api_key or shots_dir else b""
                            if shots_dir:
                                shots_dir.mkdir(parents=True, exist_ok=True)
                                (shots_dir / f"{md_name[:-3]}.png").write_bytes(png)
                        except Exception as exc:  # one page that hangs or crashes must not stop the whole test
                            detail = redact(str(exc), api_key)[:300]
                            report["failed"] += 1
                            report["checks"].append({"name": md_name, "ok": False, "detail": detail})
                            print(f"  FAIL  {md_name} - {detail}")
                            page.close()
                            continue
                        page.close()

                        if md_name == "geosplats-3d-scene.md":
                            render_ok = dom["canvasCount"] > 0 or dom["webGpuBannerVisible"]
                        elif md_name == "static-map-image.md":
                            # Static Maps API output is <img> URLs, not a WebGL canvas
                            render_ok = dom["staticImgCount"] >= 3
                        elif md_name == "image-viewer.md":
                            # Placeholder imageUUID cannot load: accept a canvas or a handled, visible status
                            render_ok = dom["canvasCount"] > 0 or ("fail" in dom["statusText"].lower() or "error" in dom["statusText"].lower())
                        else:
                            render_ok = dom["canvasCount"] > 0 or dom["leafletCount"] > 0

                        size_ok = dom["width"] >= 300 and dom["height"] >= 300
                        # A real map must be visible. GeoSplats needs a GPU, the image viewer has a placeholder image ID
                        blank = bool(api_key) and len(png) < BLANK_PNG_BYTES and md_name not in ("geosplats-3d-scene.md", "image-viewer.md")
                        if api_key and md_name == "image-viewer.md":
                            console_errors = []
                        ok = render_ok and size_ok and not page_errors and not console_errors and not bad_requests and not unexpected_404s and not dropped and not blank

                        detail = (
                            f"{dom['width']:.0f}x{dom['height']:.0f}, canvas={dom['canvasCount']}, "
                            f"leaflet={dom['leafletCount']}, img={dom['staticImgCount']}, pageErr={len(page_errors)}, "
                            f"consoleErr={len(console_errors)}, cdn404={unexpected_404s}, badRequests={bad_requests[:2]}, droppedLayers={dropped}, blank={blank}"
                        )
                        report["checks"].append({"name": md_name, "ok": ok, "detail": detail, "latency_ms": round(elapsed, 1)})
                        if ok:
                            report["passed"] += 1
                            print(f"  PASS  {md_name} ({elapsed:.0f}ms) - {detail}")
                        else:
                            report["failed"] += 1
                            print(f"  FAIL  {md_name} ({elapsed:.0f}ms) - {detail}")
                            if page_errors:
                                print("        pageErrors:", [redact(e, api_key)[:300] for e in page_errors])
                            if console_errors:
                                print("        consoleErrors:", [redact(e, api_key)[:300] for e in console_errors])

                    browser.close()
            finally:
                httpd.shutdown()

    return report


def fetch_mcp_openai_tools(timeout: int = 20) -> tuple[list[dict], set[str]]:
    rpc_call(
        "initialize",
        {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "maptiler-skill-eval", "version": "1.0"},
        },
        req_id=1,
        timeout=timeout,
    )
    res = rpc_call("tools/list", {}, req_id=2, timeout=timeout)
    oa_tools = []
    names = set()
    for t in res.get("result", {}).get("tools", []):
        name = t["name"]
        names.add(name)
        schema = dict(t.get("inputSchema") or {"type": "object", "properties": {}})
        schema.pop("$schema", None)
        schema.pop("additionalProperties", None)
        if "type" not in schema:
            schema["type"] = "object"
        oa_tools.append({
            "type": "function",
            "function": {
                "name": name,
                "description": (t.get("description") or name)[:1024],
                "parameters": schema,
            },
        })
    return oa_tools, names


def call_mcp_tool_capped(name: str, arguments: dict, cap: int = 4000, timeout: int = 20) -> str:
    try:
        res = rpc_call("tools/call", {"name": name, "arguments": arguments}, req_id=int(time.time() * 1000) % 100000, timeout=timeout)
        if "error" in res:
            return f"MCP Error: {json.dumps(res['error'])}"[:cap]
        chunks = res.get("result", {}).get("content", [])
        text = "\n".join(c.get("text", "") for c in chunks if isinstance(c, dict))
        return (text or json.dumps(res))[:cap]
    except Exception as exc:
        return f"MCP Exception: {exc}"[:cap]


def extract_generated_html(text: str) -> str | None:
    cleaned = re.sub(r"<think>[\s\S]*?</think>", "", text or "", flags=re.IGNORECASE).strip()
    if not cleaned:
        return None
    fenced = re.findall(r"```(?:html|htm)?\s*\n([\s\S]*?)```", cleaned, re.IGNORECASE)
    candidates = [b.strip() for b in fenced if "<html" in b.lower() or "<!doctype html" in b.lower()]
    if candidates:
        return max(candidates, key=len)
    m = re.search(r"(<!doctype html[\s\S]*?</html>|<html[\s\S]*?</html>)", cleaned, re.IGNORECASE)
    return m.group(1).strip() if m else None


def verify_generated_html_playwright(html: str, api_key: str, min_layers: int = 0, shot: Path | None = None) -> tuple[bool, str]:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        return False, f"playwright_missing: {exc}"

    rendered_html = prepare_page(html)

    class SingleHtmlHandler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            body = rendered_html.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format, *args):
            pass

    page_errors: list[str] = []
    console_errors: list[str] = []
    http_failures: list[str] = []
    bad_vendor: list[str] = []

    with socketserver.TCPServer(("127.0.0.1", 0), SingleHtmlHandler) as httpd:
        port = httpd.server_address[1]
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(headless=True, args=["--enable-webgl", "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader"])
                page = browser.new_page(viewport={"width": 1280, "height": 800})
                add_real_key(page, api_key)
                page.on("pageerror", lambda err: page_errors.append(str(err)))

                def on_console(msg):
                    if msg.type == "error":
                        txt = msg.text
                        if not api_key and any(t in txt for t in ("403", "401", "Failed to load resource", "Failed to fetch", "AJAXError")):
                            return
                        console_errors.append(txt)

                def on_response(resp):
                    u = resp.url
                    if "api.mapbox.com" in u:
                        bad_vendor.append(u)
                    if resp.status in (401, 403, 404) and "favicon.ico" not in u:
                        if api_key or "api.maptiler.com" not in u:
                            http_failures.append(f"{resp.status} {u}")

                page.on("console", on_console)
                page.on("response", on_response)
                page.goto(f"http://127.0.0.1:{port}/index.html", wait_until="domcontentloaded", timeout=15000)
                wait_until_drawn(page, api_key)
                dom = page.evaluate("""() => {
                    const el = document.getElementById('map') || document.querySelector('.maplibregl-map');
                    const r = el ? el.getBoundingClientRect() : { width: 0, height: 0 };
                    const statics = [...document.images].filter((i) => /api\\.maptiler\\.(com|eu)\\/maps\\/[^/]+\\/static\\//.test(i.src));
                    return {
                        staticImgs: statics.length,
                        staticLoaded: statics.filter((i) => i.naturalWidth > 0).length,
                        width: r.width,
                        height: r.height,
                        canvasCount: document.querySelectorAll('canvas').length,
                        leafletCount: document.querySelectorAll('.leaflet-pane').length,
                        added: window.__layers ? window.__layers.added : [],
                        dropped: window.__layers ? window.__layers.dropped : []
                    };
                }""")
                png = take_picture(page) if api_key or shot else b""
                if shot:
                    shot.write_bytes(png)
                page.close()
                browser.close()
        finally:
            httpd.shutdown()

    size_ok = dom["width"] >= 300 and dom["height"] >= 300 and (dom["canvasCount"] > 0 or dom["leafletCount"] > 0)
    if dom["staticImgs"] and not dom["canvasCount"]:  # a page of static map images, e.g. for an email
        size_ok = not api_key or dom["staticLoaded"] == dom["staticImgs"]
    # Layers can only be added once the real style has loaded, so their number is checked with a key only
    layers_ok = not dom["dropped"] and (not api_key or len(dom["added"]) >= min_layers)
    blank = bool(api_key) and len(png) < BLANK_PNG_BYTES
    ok = size_ok and layers_ok and not blank and not page_errors and not console_errors and not bad_vendor and (not api_key or not http_failures)
    detail = (
        f"pw({dom['width']:.0f}x{dom['height']:.0f}, canvas={dom['canvasCount']}, "
        f"jsErr={len(page_errors) + len(console_errors)}, httpErr={len(http_failures)}, mapbox={len(bad_vendor)}, "
        f"layers={len(dom['added'])}, dropped={dom['dropped']}, blank={blank})"
    )
    problems = page_errors + console_errors + http_failures + bad_vendor
    if problems:
        detail += f" first problem: {redact(problems[0], api_key)[:200]}"
    return ok, detail


READ_FILE_TOOL = {
    "type": "function",
    "function": {
        "name": "read_skill_file",
        "description": "Read a file of this skill by the path SKILL.md links to, e.g. examples/switch-map-styles.md or references/versions.md.",
        "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]},
    },
}


def read_skill_file(skill_dir: Path, path: str, cap: int = 12000) -> str:
    target = (skill_dir / str(path)).resolve()
    if not target.is_relative_to(skill_dir.resolve()) or target.suffix != ".md" or not target.is_file():
        return f"File not found: {path}"
    return target.read_text(encoding="utf-8", errors="ignore")[:cap]


def code_of(answer: str) -> str:
    """The code blocks of an answer (all of it when there are none): prose may name a deprecated style to warn about it."""
    return "\n".join(re.findall(r"```[^\n]*\n([\s\S]*?)```", answer)) or answer


def missing_requirements(answer: str, check: dict) -> list[str]:
    """`must` entries that are absent from the answer; a list entry means "any one of these"."""
    missing = []
    for item in check.get("must", []):
        options = [item] if isinstance(item, str) else item
        if not any(o.lower() in answer.lower() for o in options):
            missing.append(" | ".join(options))
    return missing


def post_json(url: str, body: dict, headers: dict, timeout: int) -> dict:
    """POST with a few retries, so a busy service does not count as a wrong answer of the model."""
    payload = json.dumps(body).encode("utf-8")
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=payload, headers=headers), timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            problem = RuntimeError(f"HTTP {exc.code}: {exc.read().decode('utf-8', 'replace')[:300]}")
            if exc.code not in (408, 409, 429, 500, 502, 503, 504, 529):
                raise problem from exc
        except (OSError, http.client.HTTPException) as exc:  # no connection, timeout, connection cut
            problem = exc
        if attempt < 4:
            time.sleep(5 * 2 ** attempt)
    raise problem


def eval_local_llm(
    skill_dir: Path,
    evals_data: dict,
    llm_url: str,
    model: str,
    reasoning_effort: str = "",
    enable_mcp_tools: bool = False,
    maptiler_api_key: str = "",
    timeout: int = 240,
    llm_api_key: str = "",
    temperature: float | None = 0.1,
    max_tokens: int = 32000,
    answers_dir: Path | None = None,
) -> dict:
    print(f"\n=== Optional Local LLM Evaluation ({model} @ {llm_url}, mcp_tools={enable_mcp_tools}) ===")
    report = {"passed": 0, "failed": 0, "checks": [], "tokens": {"in": 0, "out": 0}}
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    llm_headers = {"Content-Type": "application/json", "User-Agent": "maptiler-skill-eval/1.0"}
    if llm_api_key:
        llm_headers["Authorization"] = f"Bearer {llm_api_key}"

    oa_tools = None
    mcp_names: set[str] = set()
    if enable_mcp_tools:
        try:
            oa_tools, mcp_names = fetch_mcp_openai_tools()
        except Exception as exc:  # without the tools this would silently repeat the offline run
            print(f"  FAIL  llm.mcp_tools - could not fetch the live MCP tools: {exc}")
            report["failed"] += 1
            report["checks"].append({"name": "llm.mcp_tools", "ok": False, "detail": str(exc)})
            return report

    for case in evals_data.get("evals", []):
        t0 = time.time()
        messages = [
            {
                "role": "system",
                "content": (
                    f"Follow this MapTiler Agent Skill strictly. If asked to build a web map, return a "
                    f"self-contained single-file HTML5 document inside a ```html ... ``` code block using "
                    f"'YOUR_MAPTILER_API_KEY'. Load the SDK from cdn.maptiler.com. The files SKILL.md links to "
                    f"can be read with the read_skill_file tool.\n\n{skill_md}"
                ),
            },
            {"role": "user", "content": case["prompt"]},
        ]
        out = ""
        mcp_calls = file_reads = 0
        tokens = {"in": 0, "out": 0}
        try:
            tools = (oa_tools or []) + [READ_FILE_TOOL]

            def ask(with_tools: bool) -> tuple[dict, str]:
                body: dict = {"model": model, "messages": messages, "max_tokens": max_tokens}
                if temperature is not None:
                    body["temperature"] = temperature
                if reasoning_effort:
                    body["reasoning_effort"] = reasoning_effort
                if with_tools:
                    body["tools"] = tools
                data = post_json(llm_url, body, llm_headers, timeout)
                usage = data.get("usage") or {}
                tokens["in"] += usage.get("prompt_tokens") or 0
                tokens["out"] += usage.get("completion_tokens") or 0
                choice = (data.get("choices") or [{}])[0]
                return choice.get("message") or {}, choice.get("finish_reason") or ""

            answered = False
            for turn in range(1, 6):
                msg, finish = ask(with_tools=True)
                out = msg.get("content") or ""
                tool_calls = msg.get("tool_calls") or []
                if not tool_calls:
                    answered = bool(out)
                    break
                messages.append({"role": "assistant", "content": out, "tool_calls": tool_calls})
                for tc in tool_calls:
                    fn = tc.get("function") or {}
                    tname = fn.get("name", "")
                    try:
                        targs = json.loads(fn.get("arguments") or "{}")
                    except json.JSONDecodeError:
                        targs = {}
                    if tname == "read_skill_file":
                        t_res = read_skill_file(skill_dir, targs.get("path", ""))
                        file_reads += 1
                    elif tname in mcp_names:
                        t_res = call_mcp_tool_capped(tname, targs, cap=8000)
                        mcp_calls += 1
                    else:
                        t_res = f"Unknown tool: {tname}"
                    messages.append({"role": "tool", "tool_call_id": tc.get("id", f"call_{turn}"), "content": t_res})

            if not answered:  # still looking things up: ask once for the answer itself
                messages.append({"role": "user", "content": "Give the complete final answer now, without tool calls."})
                msg, finish = ask(with_tools=False)
                out = msg.get("content") or ""
                answered = bool(out) and not msg.get("tool_calls")

            check = case.get("llm_check", {})
            bad = [p for p in case.get("forbidden_patterns", []) if p in code_of(out)]
            missing = missing_requirements(out, check)
            html_doc = extract_generated_html(out)
            pw_ok, pw_detail = True, "no page needed"
            shot = None
            if answers_dir:  # the answer as the model wrote it (placeholder key) and a screenshot of its page
                answers_dir.mkdir(parents=True, exist_ok=True)
                name = f"eval_{case['id']:02d}"
                (answers_dir / f"{name}.md").write_text(out, encoding="utf-8")
                if html_doc:
                    (answers_dir / f"{name}.html").write_text(html_doc, encoding="utf-8")
                shot = answers_dir / f"{name}.png"
            if check.get("run_page") is False:
                pw_detail = "page not run (needs the user's own upload)"
            elif html_doc:
                pw_ok, pw_detail = verify_generated_html_playwright(html_doc, maptiler_api_key, check.get("min_layers", 0), shot)
            elif check.get("page"):
                pw_ok, pw_detail = False, "no complete HTML page in the answer"
            cut_off = finish == "length"
            ok = answered and not cut_off and not bad and not missing and pw_ok
            detail = (f"{len(out)} chars, tokens={tokens['in']}+{tokens['out']}, mcp={mcp_calls}, files={file_reads}, answered={answered}, cut_off={cut_off}, "
                      f"forbidden={bad}, missing={missing}, {redact(pw_detail, maptiler_api_key)}")
        except Exception as exc:
            ok = False
            detail = str(exc)

        ms = (time.time() - t0) * 1000
        report["checks"].append({"name": f"llm.eval_{case['id']}", "ok": ok, "detail": detail, "latency_ms": round(ms, 1), "tokens": tokens})
        for k in tokens:
            report["tokens"][k] += tokens[k]
        if ok:
            report["passed"] += 1
            print(f"  PASS  llm.eval_{case['id']} ({ms:.0f}ms) - {detail}")
        else:
            report["failed"] += 1
            print(f"  FAIL  llm.eval_{case['id']} ({ms:.0f}ms) - {detail}")
    print(f"  Tokens used: {report['tokens']['in']} in, {report['tokens']['out']} out")
    return report


def main():
    parser = argparse.ArgumentParser(description="Run 3-layer evaluation suite for MapTiler Agent Skill.")
    parser.add_argument("--skill-dir", default="skills/maptiler", help="Path to skills/maptiler directory")
    parser.add_argument("--mode", choices=["all", "mcp", "fallback", "playwright"], default="all")
    parser.add_argument("--llm-url", default="", help="Optional OpenAI-compatible local LLM endpoint (Ollama/LM Studio)")
    parser.add_argument("--model", default="qwen2.5-coder:7b", help="Model ID when --llm-url is supplied")
    parser.add_argument("--reasoning-effort", default="", help="Optional reasoning_effort (e.g., none, low) for local reasoning models")
    parser.add_argument("--enable-mcp-tools", action="store_true", help="Expose live 7 maptiler-docs MCP tools during --llm-url evaluation")
    parser.add_argument("--maptiler-api-key", default=os.environ.get("MAPTILER_API_KEY", ""), help="Optional MapTiler API key: recipes and generated pages load real styles and tiles. The key is added to the requests only, never to the pages")
    parser.add_argument("--llm-api-key", default=os.environ.get("LLM_API_KEY", ""), help="Optional bearer key for a hosted OpenAI-compatible endpoint (e.g. Anthropic https://api.anthropic.com/v1/chat/completions); defaults to $LLM_API_KEY")
    parser.add_argument("--temperature", default="0.1", help="Sampling temperature; pass 'none' to omit it (required for Claude 4.7+ on Anthropic's OpenAI-compatible endpoint)")
    parser.add_argument("--timeout", type=int, default=600, help="HTTP timeout in seconds per LLM call")
    parser.add_argument("--max-tokens", type=int, default=32000, help="Output limit per LLM call; an answer that hits it counts as failed")
    parser.add_argument("--report", default="", help="Optional path to save the JSON report; screenshots and LLM answers are saved next to it")
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir).resolve()
    evals_data = json.loads((skill_dir / "evals" / "evals.json").read_text(encoding="utf-8"))

    summary = {"skill_dir": str(skill_dir), "mode": args.mode, "layers": {}}
    report_path = Path(args.report) if args.report else None

    if args.mode in ("all", "mcp"):
        summary["layers"]["mcp"] = eval_mcp_layer(skill_dir, evals_data)
    if args.mode in ("all", "fallback"):
        summary["layers"]["fallback"] = eval_fallback_layer(skill_dir, evals_data)
    if args.mode in ("all", "playwright"):
        summary["layers"]["playwright"] = eval_playwright_layer(
            skill_dir, args.maptiler_api_key, report_path.parent / "recipes" if report_path else None)
    if args.llm_url:
        summary["layers"]["llm"] = eval_local_llm(
            skill_dir,
            evals_data,
            args.llm_url,
            args.model,
            reasoning_effort=args.reasoning_effort,
            enable_mcp_tools=args.enable_mcp_tools,
            maptiler_api_key=args.maptiler_api_key,
            timeout=args.timeout,
            llm_api_key=args.llm_api_key,
            temperature=None if str(args.temperature).lower() in ("", "none") else float(args.temperature),
            max_tokens=args.max_tokens,
            answers_dir=report_path.parent / f"{report_path.stem}-answers" if report_path else None,
        )

    total_passed = sum(v["passed"] for v in summary["layers"].values())
    total_failed = sum(v["failed"] for v in summary["layers"].values())
    print("\n========================================================")
    print(f"EVALUATION SUMMARY: passed={total_passed}, failed={total_failed}")
    print("========================================================")

    if report_path:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    sys.exit(1 if total_failed > 0 else 0)


if __name__ == "__main__":
    main()
