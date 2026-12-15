#!/usr/bin/env python3
"""Keep the CDN versions in the skill's hand-written files equal to references/versions.md.

Recipes must contain real, runnable URLs (no {{site.*}} placeholders), so the versions are
written into them, but they are never chosen by hand: this script rewrites them from the
"Version" column of versions.md. Deliberate exceptions live in PINNED, each with a reason.

  python .github/scripts/recipe_versions.py            # update files
  python .github/scripts/recipe_versions.py --check    # report drift, exit 1 if any

sync_from_mcp.py runs the update after every docs sync; evals/run_eval.py runs the check.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# CDN / package name in a URL -> "Library Name" in versions.md
LIBRARIES = {
    "maptiler-sdk-js": "MapTiler SDK JS",
    "maptiler-geocoding-control": "Geocoding Control",
    "maptiler-routing-control": "MapTiler Routing Control",
    "maptiler-weather": "MapTiler Weather JS",
    "maptiler-3d": "MapTiler 3D Plugin",
    "maptiler-geosplats": "MapTiler GeoSplats / WebGPU SDK",
    "maptiler-marker-layout": "Marker Layout",
    "maptiler-elevation-profile-control": "Elevation Profile",
    "maptiler-ar-control": "AR Control",
    "leaflet-maptilersdk": "Leaflet MapTiler SDK",
    "leaflet": "Leaflet",
    "@mapbox/mapbox-gl-draw": "Mapbox GL Draw",
    "maplibre-gl": "MapLibre GL JS",
    "ol": "OpenLayers",
    "ol-mapbox-style": "ol-mapbox-style",
}
# npm package -> "Library Name" in versions.md (package tables such as platform-guides.md)
NPM = {
    "@maptiler/sdk": "MapTiler SDK JS", "@maptiler/client": "MapTiler Client JS",
    "@maptiler/geocoding-control": "Geocoding Control", "@maptiler/routing-control": "MapTiler Routing Control",
    "@maptiler/weather": "MapTiler Weather JS", "@maptiler/3d": "MapTiler 3D Plugin",
    "@maptiler/geosplats": "MapTiler GeoSplats / WebGPU SDK", "@maptiler/marker-layout": "Marker Layout",
    "@maptiler/elevation-profile-control": "Elevation Profile", "@maptiler/ar-control": "AR Control",
    "@maptiler/leaflet-maptilersdk": "Leaflet MapTiler SDK", "@maptiler/upload-js": "MapTiler Upload JS",
}
TABLE_RE = re.compile(r"^(?P<head>\| `(?P<pkg>@[a-z0-9-]+/[a-z0-9-]+)` \|[^\n]*\| `)(?P<v>v?)(?P<ver>\d+(?:\.\d+)*)(?P<tail>` \|)$", re.M)
# (file name, library key) -> (version to keep, reason). Checked and kept as is.
PINNED = {
    ("leaflet-maptiler-basemap.md", "maptiler-sdk-js"): (
        "4.2.1", "the Leaflet plugin does not work with SDK v5 (its npm package still depends on SDK ^3)"),
}
URL_RE = re.compile(
    r"(?P<pre>https://cdn\.maptiler\.com/)(?P<lib>[a-z0-9-]+)/v(?P<ver>\d+(?:\.\d+)*)(?=/)"
    r"|(?P<pre2>https://(?:unpkg\.com|cdn\.jsdelivr\.net/npm)/)(?P<lib2>(?:@[a-z0-9-]+/)?[a-z0-9.-]+)@(?P<ver2>\d+(?:\.\d+)*)(?=/)"
)


def read_versions(skill_dir: Path) -> dict[str, str]:
    """Library Name -> version (without a leading v) from the versions.md table."""
    out = {}
    for line in (skill_dir / "references" / "versions.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("| `site.versions."):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            name, ver = cells[1].strip("*").strip(), cells[-1].strip("`").lstrip("v")
            if re.fullmatch(r"\d+(?:\.\d+)*", ver):
                out[name] = ver
    return out


def target_files(skill_dir: Path) -> list[Path]:
    """Hand-written files only: docs copies (examples-*.md and synced references) are left as the docs have them."""
    files = [skill_dir / "SKILL.md", skill_dir / "references" / "platform-guides.md"]
    files += sorted(p for p in (skill_dir / "examples").glob("*.md")
                    if not p.name.startswith("examples-") and p.name != "INDEX.md")
    return [f for f in files if f.exists()]


def process(skill_dir: Path, write: bool) -> list[tuple[str, str, str, str]]:
    """Returns (file, library, found, expected) for every URL whose version differs."""
    versions = read_versions(skill_dir)
    drift = []
    for f in target_files(skill_dir):
        text = f.read_text(encoding="utf-8")

        def fix(m: re.Match) -> str:
            lib = m.group("lib") or m.group("lib2")
            ver = m.group("ver") or m.group("ver2")
            name = LIBRARIES.get(lib)
            want = PINNED.get((f.name, lib), (None, ""))[0] or versions.get(name or "")
            if not want or want == ver:
                return m.group(0)
            drift.append((f.name, lib, ver, want))
            if m.group("pre"):
                return f"{m.group('pre')}{lib}/v{want}"
            return f"{m.group('pre2')}{lib}@{want}"

        def fix_row(m: re.Match) -> str:
            want = versions.get(NPM.get(m.group("pkg"), ""))
            if not want or want == m.group("ver"):
                return m.group(0)
            drift.append((f.name, m.group("pkg"), m.group("ver"), want))
            return f"{m.group('head')}{m.group('v')}{want}{m.group('tail')}"

        new = TABLE_RE.sub(fix_row, URL_RE.sub(fix, text))
        if write and new != text:
            f.write_text(new, encoding="utf-8", newline="\n")
    return drift


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--skill-dir", default="skills/maptiler")
    ap.add_argument("--check", action="store_true", help="report drift, change nothing, exit 1 if any")
    a = ap.parse_args()
    drift = process(Path(a.skill_dir), write=not a.check)
    for f, lib, found, want in drift:
        print(f"{'DRIFT' if a.check else 'UPDATED'}  {f}: {lib} {found} -> {want}")
    for (f, lib), (ver, why) in PINNED.items():
        print(f"PINNED   {f}: {lib} {ver} ({why})")
    print(f"{len(drift)} version(s) {'differ from' if a.check else 'updated to'} versions.md")
    return 1 if (a.check and drift) else 0


if __name__ == "__main__":
    sys.exit(main())
