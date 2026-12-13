<img src="./images/maptiler-logo.png" alt="MapTiler Logo" height="32"/>

# MapTiler — Agent Skill

[![Agent Skills Specification](https://img.shields.io/badge/Agent_Skills-Specification_Compliant-0084FF?logo=anthropic&logoColor=white)](https://agentskills.io/specification)
[![Claude Code Plugin](https://img.shields.io/badge/Claude_Code-Plugin-7952B3?logo=anthropic&logoColor=white)](https://code.claude.com)
[![Cursor Directory](https://img.shields.io/badge/Cursor_Directory-Plugin-000000)](https://cursor.directory/)
[![Grok Build Directory](https://img.shields.io/badge/Grok_Build-Directory-111111)](https://grok-build.directory/)
[![Skills CLI](https://img.shields.io/badge/Skills_CLI-npx_skills_add-success)](https://github.com/vercel-labs/skills)
[![MapTiler Docs MCP](https://img.shields.io/badge/MCP-docs.maptiler.com%2Fmcp-00D2FF)](https://docs.maptiler.com/guides/developer/ai/mcp/)
[![MapTiler Platform](https://img.shields.io/badge/MapTiler-Platform-0084FF)](https://docs.maptiler.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE.md)

Expert coding skill for building location-aware applications across the full MapTiler platform. It gives AI coding agents the verified, structured context to generate production-ready code using MapTiler SDK JS, GeoSplats SDK, Cloud REST & Admin APIs, React/Vue/Svelte/Angular frameworks, native mobile SDKs (iOS/Android/Flutter/React Native), and on-premise Server & Engine tools.

Built on the open **[Agent Skills Standard](https://agentskills.io/)**, so the same skill works across Claude Code, Cursor, Grok Build, Antigravity, Gemini CLI, Windsurf, GitHub Copilot, and Roo Code.

---

🌐 [Website](https://www.maptiler.com/) &nbsp; 📚 [Documentation](https://docs.maptiler.com/) &nbsp; 🔑 [Get Free API Key](https://cloud.maptiler.com/account/keys/)

---

## 💡 Overview & Capabilities

An **Agent Skill** is on-demand expertise: your AI coding assistant discovers it dynamically when a prompt involves maps, geocoding, weather, elevation, vector tiles, or geospatial data, loading targeted specifications instead of guessing from outdated training data.

When activated, this skill guides the agent to:

- **Enforce `@maptiler/sdk` and eliminate common runtime bugs** — prevents 0px map container collapses, marker CSS `transform` collisions, unguarded `addSource`/`addLayer` race conditions, and Leaflet 512px tile over-fetching.
- **Apply modern Planet v4 styles automatically** — upgrades deprecated `*-v2` style IDs (`streets-v2`, `basic-v2`) to modern Planet v4 styles (`MapStyle.STREETS`, `streets-v4`).
- **Use native vector tilesets instead of heavy inline GeoJSON** — leverages MapTiler Countries (`tiles/countries/tiles.json`) for choropleths and the specialized `buildings` tileset for granular 3D extrusions.
- **Generate platform-correct multi-stack code** — covers Web SDK JS, React/Next.js/Vue/Svelte/Angular lifecycle cleanup, Leaflet, OpenLayers, Cesium, deck.gl, iOS Swift, Android Kotlin, Flutter, React Native, Cloud REST/Admin APIs, and On-Premise Server & Engine.
- **Keep dependencies fresh without variable leaks** — resolves every `package.json`, `<script>`, Gradle, and Swift pin via a centralized `versions.md` table.

<br>

## 🧠 How Progressive Disclosure Works

This skill adheres strictly to the **[Agent Skills Open Specification](https://agentskills.io/)** (`dir_name == name`) with a three-tier progressive disclosure and MCP-first model:

1. **Discovery (Startup):** The agent reads only the YAML frontmatter `name` and `description` (~260 tokens). Global context stays minimal.
2. **Activation (Task Match):** When your prompt matches MapTiler or geospatial development, the agent loads `skills/maptiler/SKILL.md` (< 250 lines / < 5,000 tokens), which contains core negative constraints, lifecycle contracts, and a fast topic router.
3. **Execution (MCP-First, Offline Fallback Only):** When `maptiler-docs` MCP is connected, the agent queries live MCP tools (`docs.maptiler.com/mcp`) first; only if MCP is unavailable or errors does it read targeted recipes from `skills/maptiler/examples/` or specs from `skills/maptiler/references/`.

```text
┌─────────────────────────┐    Match Prompt    ┌───────────────────────────────┐
│ 1. Discovery (Startup)  │ ─────────────────> │ 2. Activation (Load SKILL.md) │
│    name & description   │                    │    Guardrails & MCP Router    │
└─────────────────────────┘                    └───────────────┬───────────────┘
                                                               │
                              ┌────────────────────────────────┴────────────────────────────────┐
                              v MCP Connected (Primary)                                         v MCP Unavailable (Fallback Only)
             ┌──────────────────────────────────┐                              ┌───────────────────────────────────┐
             │ 3a. Query docs.maptiler.com/mcp  │                              │ 3b. Read Local Skill Corpus       │
             │     Live Docs, Schemas & Specs   │                              │     examples/ & references/       │
             └──────────────────────────────────┘                              └───────────────────────────────────┘
```

<br>

## 🎯 Example Prompts That Trigger This Skill

No special slash commands are required — ask naturally:

- *"Create an interactive MapTiler map centered on Prague using `@maptiler/sdk` with Streets v4 and navigation controls."*
- *"Build a European population density choropleth map using MapTiler vector tiles with a legend and hover readout."*
- *"Create a 3D outdoor mountain terrain map of Zermatt with terrain controls and elevation click lookup."*
- *"Build a React component with MapTiler SDK that toggles dark mode without recreating the WebGL context."*
- *"Add custom pulsing HTML markers and point clustering for 1,000 store locations."*
- *"Set up an iOS SwiftUI view or Android Compose screen showing a MapTiler Streets vector map."*

<br>

## 📦 Installation

### Option 1: Universal — via Skills CLI (`npx skills`, Recommended)

Works across Claude Code, Cursor, Grok Build, Antigravity, Gemini CLI, Windsurf, GitHub Copilot, and dozens of other agents — compatible with **[Grok Build Directory](https://grok-build.directory/)** and **[skills.sh](https://skills.sh/)**:

```bash
# Auto-detect installed agents
npx skills add maptiler/maptiler-skills

# Or target a specific agent directly
npx skills add maptiler/maptiler-skills -a grok
npx skills add maptiler/maptiler-skills -a cursor
```

### Option 2: Claude Code, Cursor & Grok Build Plugin Directories

- **Claude Code:**
  ```bash
  /plugin marketplace add maptiler/maptiler-skills
  /plugin install maptiler@maptiler-skills
  /reload-plugins
  ```
- **[Cursor Directory](https://cursor.directory/) & [Grok Build Directory](https://grok-build.directory/):** Repository ships native [`.cursor-plugin/plugin.json`](./.cursor-plugin/plugin.json) and [`.grok-plugin/plugin.json`](./.grok-plugin/plugin.json) manifests (bundling `skills/maptiler/` + `.mcp.json`).

### Option 3: Manual Installation by Client

Copy `skills/maptiler` into your coding tool's skills folder:

| Agent / Tool | Target Directory | Install Command |
| :--- | :--- | :--- |
| **Cursor** | `.cursor/skills/maptiler` | `mkdir -p .cursor/skills && cp -r skills/maptiler .cursor/skills/` |
| **Grok Build** | `.grok/skills/maptiler` | `mkdir -p .grok/skills && cp -r skills/maptiler .grok/skills/` |
| **VS Code / Copilot / OpenHands** | `.agents/skills/maptiler` | `mkdir -p .agents/skills && cp -r skills/maptiler .agents/skills/` |
| **Gemini CLI / Antigravity** | `~/.gemini/skills/maptiler` | `mkdir -p ~/.gemini/skills && cp -r skills/maptiler ~/.gemini/skills/` |
| **Windsurf (Cascade)** | `.windsurf/skills/maptiler` | `mkdir -p .windsurf/skills && cp -r skills/maptiler .windsurf/skills/` |
| **Roo Code / Cline** | `.roo/skills/maptiler` | `mkdir -p .roo/skills && cp -r skills/maptiler .roo/skills/` |

**Gemini CLI quick one-liner (Windows PowerShell):**
```powershell
git clone https://github.com/maptiler/maptiler-skills.git; New-Item -ItemType Directory -Force -Path "$HOME\.gemini\skills" | Out-Null; Copy-Item -Recurse -Force "maptiler-skills\skills\maptiler" "$HOME\.gemini\skills\maptiler"; Remove-Item -Recurse -Force maptiler-skills
```

**Gemini CLI quick one-liner (Linux & macOS bash):**
```bash
git clone https://github.com/maptiler/maptiler-skills.git && mkdir -p ~/.gemini/skills && cp -r maptiler-skills/skills/maptiler ~/.gemini/skills/ && rm -rf maptiler-skills
```

<br>

## 🔌 Live Docs MCP Server (`maptiler-docs`) — Primary Source

This skill uses an **MCP-first, offline-fallback** architecture powered by the hosted **[MapTiler Docs MCP server](https://docs.maptiler.com/guides/developer/ai/mcp/)** (`https://docs.maptiler.com/mcp`):

1. **Primary Source (MCP Connected):** The agent queries `maptiler-docs` MCP tools first for live SDK docs, OpenAPI 3.1 specs, vector schemas, and code examples without reading large static dumps.
2. **Offline / Failure Fallback Only:** Local static dumps in `skills/maptiler/references/` and `examples/` are kept automatically synchronized with `docs.maptiler.com/mcp` via [`.github/scripts/sync_from_mcp.py`](./.github/scripts/sync_from_mcp.py) and are used only when MCP is unreachable, fails, or is not configured.

- **Claude Code Plugin:** Automatically configured via [`.mcp.json`](./.mcp.json) when you install `maptiler@maptiler-skills`.
- **Claude Code CLI:**
  ```bash
  claude mcp add --transport http maptiler-docs https://docs.maptiler.com/mcp
  ```
- **Cursor / VS Code / Windsurf / Claude Desktop (`.mcp.json` / `.cursor/mcp.json`):**
  ```json
  {
    "mcpServers": {
      "maptiler-docs": {
        "type": "http",
        "url": "https://docs.maptiler.com/mcp"
      }
    }
  }
  ```

Available live MCP tools: `search_docs`, `read_page`, `get_code_example`, `get_schema`, `get_api_spec`, `styles_catalog`, and `get_best_practices`.

<br>

## 📘 Repository Architecture

This repository follows the [`agentskills.io`](https://agentskills.io/specification) `dir_name == name` layout:

```text
maptiler/maptiler-skills/
├── .claude-plugin/
│   ├── marketplace.json                 — Claude Code marketplace catalog manifest
│   └── plugin.json                      — Claude Code plugin metadata
├── .cursor-plugin/
│   ├── marketplace.json                 — Cursor Directory marketplace catalog manifest
│   └── plugin.json                      — Cursor Directory plugin metadata
├── .grok-plugin/
│   ├── marketplace.json                 — Grok Build Directory marketplace catalog manifest
│   └── plugin.json                      — Grok Build Directory plugin metadata
├── .mcp.json                            — Remote MapTiler Docs MCP server config (https://docs.maptiler.com/mcp)
├── .github/
│   ├── scripts/
│   │   ├── build_indexes.py             — Rebuilds the full catalogs in references/ and examples/ INDEX.md
│   │   ├── sync_from_mcp.py             — Syncs offline fallback dumps & versions.md from MCP
│   │   └── update_version.py            — Automated versions.md dependency updater
│   └── workflows/
│       ├── sync_from_mcp.yml            — Scheduled weekly MCP fallback sync workflow
│       └── update_version.yml           — Release sync GitHub Action
├── skills/
│   └── maptiler/                        — Matches `name: maptiler` in SKILL.md
│       ├── SKILL.md                     — Tier 1: Fast MCP-first router & negative constraints (< 250 lines)
│       ├── evals/
│       │   ├── evals.json               — Standardized mapping evaluation test cases
│       │   └── run_eval.py              — 3-layer eval harness (Live MCP, Fallback, Playwright)
│       ├── examples/                    — Tier 3: 28 flagship recipes + 357 docs examples
│       │   ├── INDEX.md                 — Categorized index of runnable examples
│       │   ├── display-vector-map.md    — Canonical @maptiler/sdk map setup
│       │   ├── vector-countries-choropleth.md — Native Countries vector tileset recipe
│       │   └── ...                      — 3D terrain, markers, clustering, React, Leaflet, GeoSplats
│       └── references/                  — Tier 2: Declarative specs, schemas & platform guides
│           ├── INDEX.md                 — Searchable catalog of references
│           ├── versions.md              — Pinned SDK/CDN releases & v4 style mapping
│           ├── patterns-gotchas.md      — Runtime anti-patterns & cross-platform guardrails
│           ├── platform-guides.md       — React/Vue/Svelte/Angular, Swift/Kotlin & REST starters
│           └── ...                      — sdk-js-*, cloud-api-*, mobile-sdks-*, on-prem-*, schemas
├── README.md                            — Project documentation
└── LICENSE.md                           — MIT License
```

<br>

## 💡 Platform Coverage & File Prefix Conventions

Target your searches inside `skills/maptiler/references/` and `skills/maptiler/examples/` using these filename prefixes:

| Target Platform | Tier-2 `references/` Prefix | Tier-3 `examples/` Prefix |
| :--- | :--- | :--- |
| **Web (Core JS SDK & GeoSplats)** | `sdk-js-*`, `platform-guides.md` | `display-vector-map.md`, `examples-sdk-js-*` |
| **Web Frameworks (React, Vue, Svelte, Angular)** | `web-libraries-*`, `platform-guides.md` | `react-map-component.md`, `examples-react-*`, `examples-vuejs-*`, `examples-svelte-*`, `examples-angular-*` |
| **Web Mapping Engines (Leaflet, OpenLayers, Cesium, deck.gl)** | `web-libraries-leaflet.md`, `web-libraries-openlayers.md`, `web-libraries-cesium.md`, `web-libraries-deck-gl.md` | `leaflet-maptiler-basemap.md`, `examples-leaflet-*`, `examples-openlayers-*`, `examples-cesium-*` |
| **Android (Kotlin / Java)** | `mobile-sdks-android-*` | `examples-android-*` |
| **iOS (Swift)** | `mobile-sdks-ios-*` | `examples-ios-*` |
| **Cross-Platform Mobile (Flutter / React Native)** | `mobile-sdks-flutter-*`, `mobile-sdks-react-native-*` | `platform-guides.md` |
| **Cloud REST & Admin APIs** | `cloud-api-*`, `cloud-admin-api-*` | `geocoding-autocomplete.md`, `elevation-profile-lookup.md` |
| **On-Premise Server & Engine CLI** | `on-prem-*` | — |
| **Vector Schemas & GL Style Spec** | `map-resources-schemas-*`, `map-resources-specifications-*` | `vector-countries-choropleth.md`, `3d-buildings-extrusion.md` |

<br>

## 🚀 Prerequisites

- A free MapTiler API key from [cloud.maptiler.com](https://cloud.maptiler.com/account/keys/).

<br>

## 🗺️ Quickstart Example

```javascript
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

const map = new maptilersdk.Map({
  container: 'map',
  style: maptilersdk.MapStyle.STREETS,
  center: [14.4178, 50.1167], // [lng, lat]
  zoom: 12,
  navigationControl: 'top-right',
  scaleControl: 'bottom-left',
});
```

<br>

## 🧪 Evaluation & Validation

This repository includes an automated 3-layer evaluation and validation suite in [`skills/maptiler/evals/`](./skills/maptiler/evals/):

- **17 Evaluation Cases (`evals/evals.json`):** map initialization, Planet v4 style switcher, 3D terrain & globe, geocoding control, countries choropleth, clustering & HTML markers, MCP-first live lookup, MCP-offline fallback (Leaflet 512px), routing & directions, EU endpoint, static maps, IP geolocation & language, coordinate transforms, image viewer, multi-stop routing, Node.js geocoding + routing, and the routing control UI.
- **3-Layer Test Harness (`evals/run_eval.py`):** Validates live `docs.maptiler.com/mcp` handshake & `versions.md` parity, offline fallback & 28 flagship recipes, Headless Chromium Playwright execution, and optional OpenAI-compatible local LLM benchmarking (`--llm-url`, `--enable-mcp-tools`, `--maptiler-api-key`).

```bash
# Validate against the official Agent Skills specification
npx -y skills-ref validate skills/maptiler

# Run the 3-layer evaluation suite (Live MCP + Offline Fallback + Headless Playwright)
python skills/maptiler/evals/run_eval.py --mode all

# Refresh local offline fallback dumps & versions.md from live docs.maptiler.com/mcp
python .github/scripts/sync_from_mcp.py
```

---

## 🏷️ Versioning

There are two kinds of version in this repo:

- **Library versions** (SDK, CDN, geocoding control, iOS, Android and so on) live in [`references/versions.md`](./skills/maptiler/references/versions.md). That file is generated by the weekly sync, so do not edit it by hand: it copies the docs version table and adds a **Latest Release** column (from npm / GitHub), rows for libraries the docs do not list yet (marked *proposed*, for example `@maptiler/routing-control`) and short *Skill note* lines for known docs errors. These extras show the docs team what to update, and disappear once the docs list them.
- **Skill version** is the `version` field in the plugin manifests: [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json), [`.claude-plugin/marketplace.json`](./.claude-plugin/marketplace.json), [`.cursor-plugin/plugin.json`](./.cursor-plugin/plugin.json) and [`.grok-plugin/plugin.json`](./.grok-plugin/plugin.json). All four always carry the same number.

The skill version follows [semantic versioning](https://semver.org/):

| Change | Bump | Example |
| --- | --- | --- |
| A new SDK major version changes the code the skill writes, or the skill layout changes | **Major** | SDK v4 → v5 |
| New docs areas, recipes or guardrails; a new library minor version | **Minor** | Routing recipes added |
| Weekly docs sync, library patch versions, fixes | **Patch** | Android SDK 2.6.1 → 2.6.2 |

Raise the version in all four manifests in the same pull request as the change.

## 🔗 Links

- [MapTiler Cloud Console](https://cloud.maptiler.com) · [Documentation](https://docs.maptiler.com/)
- MapTiler SDK JS · [Docs](https://docs.maptiler.com/sdk-js/) · [GitHub](https://github.com/maptiler/maptiler-sdk-js) · [NPM](https://www.npmjs.com/package/@maptiler/sdk)
- [MapTiler GeoSplats SDK](https://docs.maptiler.com/geosplats-sdk/)
- Framework Guides: [React](https://docs.maptiler.com/react/) · [Vue](https://docs.maptiler.com/vuejs/) · [Svelte](https://docs.maptiler.com/svelte/) · [Angular](https://docs.maptiler.com/angular/)
- Mobile & On-Premise: [iOS SDK](https://docs.maptiler.com/mobile-sdk/ios/) · [Android SDK](https://docs.maptiler.com/mobile-sdk/android/) · [MapTiler Server](https://docs.maptiler.com/guides/on-prem/server/) · [MapTiler Engine](https://docs.maptiler.com/guides/on-prem/engine/)

<br>

## 💬 Support

- 📚 [Documentation](https://docs.maptiler.com/) — Comprehensive guides and API reference
- ✉️ [Contact MapTiler Support](https://docs.maptiler.com/support/requests/) — Get in touch or submit feedback
- 💬 [Discord Community](https://discord.gg/4NGjwUFGj4) — Join the community for questions and discussions
- 🐦 [X / Twitter](https://x.com/maptiler) — Follow us for updates

<br>

## 🍴 Forking & Customization

This repository is maintained by [MapTiler](https://www.maptiler.com/) for automated distribution to AI coding agents. To keep maintenance lightweight and synchronized with live MapTiler documentation, external pull requests and public code contributions are not accepted.

However, you are completely free to fork, customize, and extend this skill for your own private agents, corporate workflows, or specialized mapping tools under the permissive [MIT License](./LICENSE.md).

<br>

## 📄 License

This project is licensed under the MIT License — see [LICENSE.md](./LICENSE.md) for details.

<br>

<p align="center" style="margin-top:20px;margin-bottom:20px;">
  <a href="https://cloud.maptiler.com/account/keys/" style="display:inline-block;padding:12px 32px;background:#F2F6FF;color:#000;font-weight:bold;border-radius:6px;text-decoration:none;">
    Get Your API Key <sup style="background-color:#0000ff;color:#fff;padding:2px 6px;font-size:12px;border-radius:3px;">FREE</sup><br />
    <span style="font-size:90%;font-weight:400;">Start building with 100,000 free map loads per month ・ No credit card required.</span>
  </a>
</p>

<br>

<p align="center">
  💜 Made with love by the <a href="https://www.maptiler.com/">MapTiler</a> team
</p>
<p align="center">
  <a href="https://www.maptiler.com/">Website</a> •
  <a href="https://docs.maptiler.com/">Documentation</a> •
  <a href="https://github.com/maptiler/maptiler-skills">GitHub</a>
</p>
