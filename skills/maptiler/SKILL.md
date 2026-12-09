---
name: maptiler
description: >-
  Expert skill for the MapTiler platform — SDK JS, GeoSplats, Cloud REST/Admin APIs,
  mobile SDKs, MapTiler Server/Engine, and vector schemas. USE WHEN adding web or mobile
  maps, showing locations, routing and turn-by-turn directions, geocoding, reverse geocoding, elevation, IP
  geolocation, weather, CRS/EPSG transforms, EU data residency (`api.maptiler.eu`), static maps, vector tilesets (Planet v4,
  Buildings, Contours, Outdoor, Ocean, Landcover, Cadastre, Countries), data-driven
  expressions, 3D terrain, globe view, 3D buildings, satellite imagery, markers, popups,
  heatmaps, or clustering; integrating React, Vue, Svelte, Angular, Next.js, Leaflet,
  OpenLayers, Cesium, or deck.gl; building iOS (Swift), Android (Kotlin), Flutter, or
  React Native maps; or self-hosting MapTiler Server/Engine. Also USE WHEN mentioning
  MapLibre GL JS.
license: MIT
metadata:
  author: maptiler
  homepage: https://docs.maptiler.com/
---

# MapTiler — Agent Skill

> [@maptiler/sdk](https://www.npmjs.com/package/@maptiler/sdk) · [Docs](https://docs.maptiler.com/) · [Cloud Console](https://cloud.maptiler.com/) · [GitHub](https://github.com/maptiler)

Progressive 3-tier skill covering MapTiler Web SDK JS, frameworks, GeoSplats, mobile SDKs (iOS/Android/Flutter/RN), Cloud REST/Admin APIs, on-premise Server/Engine, and vector schemas.

---

## 1. Mandatory Agent Workflow (MCP-First, Local Fallback Only)

1. **Enforce Negative Constraints & Core Contracts (§ 2 & § 3):** Apply all runtime guardrails below on every MapTiler response.
2. **Primary Source — Query `maptiler-docs` MCP Server First (`https://docs.maptiler.com/mcp`):** Whenever `maptiler-docs` MCP tools are connected, call them **FIRST** for documentation, versions, tile schemas, OpenAPI 3.1 specs, framework best practices, and code examples. **Do NOT read static fallback dumps (`references/` or `examples/examples-*.md`) when MCP succeeds.**
3. **Offline / Failure Fallback ONLY — Local `examples/` & `references/`:** Consult local curated recipes ([examples/INDEX.md](examples/INDEX.md)), [references/versions.md](references/versions.md), [references/patterns-gotchas.md](references/patterns-gotchas.md), [references/platform-guides.md](references/platform-guides.md), and static dumps in [references/INDEX.md](references/INDEX.md) **ONLY when `maptiler-docs` MCP is unavailable, unreachable, returns an error, or is not configured** in the client.

| Live MCP Tool (`maptiler-docs`) | Primary Call For |
| :--- | :--- |
| `get_best_practices` / `search_docs` / `read_page` | Live versions, framework lifecycles, anti-patterns, and clean `docs.maptiler.com` Markdown |
| `get_code_example` / `styles_catalog` | Up-to-date feature snippets (`npm-esm` / `standalone-html`) and `MapStyle.*` variants |
| `get_schema` / `get_api_spec` | Live Planet v4, Buildings, Countries schemas and Cloud/Server OpenAPI 3.1 endpoints |

---

## 2. Critical Negative Constraints & Anti-Patterns

| Forbidden Pattern (DO NOT EMIT) | Enforced MapTiler Standard |
| :--- | :--- |
| `import mapboxgl from 'mapbox-gl'` or raw `maplibre-gl` for MapTiler web maps | Import `* as maptilersdk from '@maptiler/sdk'` + `@maptiler/sdk/dist/maptiler-sdk.css` (`maptiler-sdk.min.mjs` in `<script type="module">`) |
| Deprecated v2 styles (`streets-v2`, `basic-v2`, `outdoor-v2`, `satellite-v2`, `hybrid`, `topo-v2`, `dataviz-dark`) | Use `maptilersdk.MapStyle.*` (`STREETS`, `BASE`, `OUTDOOR`, `SATELLITE`, `HYBRID`, `DATAVIZ.DARK`) or `*-v4` IDs |
| `#map` container with missing height (causes `0px` invisible canvas collapse) | Always enforce explicit height: `#map { position: relative; width: 100%; height: 100vh; }` |
| CSS `@keyframes` `transform` directly on `Marker` root DOM element (snaps marker to `0,0`) | Use a two-level wrapper: un-animated `.marker-anchor` root + animated `.pulse-dot` child |
| Synchronous `map.addSource()` / `map.addLayer()` without readiness guard | Wrap in `if (map.isStyleLoaded()) ... else map.once('load', ...)` and re-add on `styledata` after `setStyle()` |
| Bloated multi-hundred-line inline GeoJSON for countries/states choropleths | Use MapTiler Countries tileset (`tiles/countries/tiles.json`, `source-layer: 'administrative'`, `level == 0`, `iso_a2`) |
| Client-side GeoJSON clustering above `50,000` points or >100 MB GeoJSON files | Cap browser clustering at `<= 50,000` points; recommend MapTiler Cloud Data / Tilesets Admin API above that |
| Planet v4 `render_height` or legacy OMT `transportation` / `place` names on specialized layers | Specialized `buildings` tileset uses `height`/`height_min`/`facade_color`; Planet v4 uses `road`, `road_label`, `country_label` |
| Swapped `[lat, lng]` coordinates or Leaflet raster tiles without 512px sizing / `/512/` URL path | Keep `[lng, lat]` for MapTiler SDK/GeoJSON/REST; swap for `[lat, lng]` Leaflet/iOS CoreLocation; Leaflet raster needs `tileSize: 512, zoomOffset: -1` |
| v4-era SDK code on v5: `marker.addTo(map)`, `Marker({ color })`, `scale: 1.5`, `rtlTextPlugin`, `addImage()` inside `styleimagemissing`, `JSON.parse()` on nested feature props | `map.addMarker(marker)` / `map.removeMarker(id)`; `innerColor`/`outerColor`/`contentColor`/`outlineColor`; `scale: [x, y]`; drop `rtlTextPlugin`; `map.setMissingStyleImageResolver()`; read nested props directly. Plain v4 marker = `MarkerMLGL` |
| Pairing SDK `v5.0.0` with `@maptiler/leaflet-maptilersdk` or `@maptiler/3d` | Pin SDK `v4.2.1` for those two plugins (as the official docs examples do); weather, geocoding-control, elevation-profile, marker-layout run on `v5.0.0` |
| Echoing user API keys, client `service.maptiler.com` tokens, raw `{{ }}`, or fake control classes | Prompt rotation & use `YOUR_MAPTILER_API_KEY`; prefer constructor flags (`navigationControl`, `minimap`, `terrainControl`) |

---

## 3. Core Web Structural Contracts

### Universal `@maptiler/sdk` Lifecycle & Two-Level Marker
```html
<style>
  html, body { margin: 0; padding: 0; width: 100%; height: 100%; }
  #map { position: relative; width: 100%; height: 100vh; }
</style>
<div id="map"></div>
<script type="module">
  import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';
  maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY'; // Vite: import.meta.env.VITE_MAPTILER_API_KEY
  // EU data residency (paid plans only): maptilersdk.config.useEuEndpoints = true; — set before new Map()

  const map = new maptilersdk.Map({
    container: 'map',
    style: maptilersdk.MapStyle.STREETS,
    center: [14.4178, 50.1167], // [lng, lat] — NEVER [lat, lng]
    zoom: 12,
    navigationControl: 'top-right',
    scaleControl: 'bottom-left',
  });

  // Guard layers on load / style readiness
  const initLayers = () => {
    if (map.getSource('countries')) return;
    map.addSource('countries', { type: 'vector', url: 'https://api.maptiler.com/tiles/countries/tiles.json' });
  };
  if (map.isStyleLoaded()) initLayers(); else map.once('load', initLayers);

  // Two-level HTML Marker: root handles SDK translate3d, child handles CSS animations
  const anchor = document.createElement('div');
  const dot = document.createElement('div');
  dot.className = 'pulse-dot';
  anchor.appendChild(dot);
  const marker = new maptilersdk.Marker({ element: anchor }).setLngLat([14.4178, 50.1167]);
  map.addMarker(marker); // v5: map.addMarker() (marker.addTo(map) is deprecated); remove via map.removeMarker(marker.id)

  // SPA unmount teardown: map.remove(); (prevents WebGL context exhaustion)
</script>
```
> **v5 runtime:** WebGL2 required. The MapLibre worker loads separately — strict CSP needs `worker-src 'self' blob: https://cdn.maptiler.com`; to bundle it, import `@maptiler/sdk/vite-worker`, `@maptiler/sdk/webpack-worker`, or `@maptiler/sdk/next-worker` (+ `withMaptilerWorker` in `next.config.mjs`) before the SDK; self-hosted builds must serve `maplibre-gl-worker.mjs` + `maplibre-gl-shared.mjs` beside the bundle. See [references/sdk-js-v4-to-v5-migration-guide.md](references/sdk-js-v4-to-v5-migration-guide.md).
>
> Constructor flags (`navigationControl`, `geolocateControl`, `scaleControl`, `terrainControl`, `fullscreenControl`, `projectionControl`, `minimap`) accept `true`, a corner string, or options. Also supports single-flag `terrain: true` and `projection: 'globe'`. See [references/sdk-js-map.md](references/sdk-js-map.md) & [references/sdk-js-controls.md](references/sdk-js-controls.md).

---

## 4. Platform & Topic Router (`references/` & `examples/`)

| Platform / Topic | Tier-2 Reference Entry | Tier-3 Examples / Search Prefix |
| :--- | :--- | :--- |
| **Pinned Versions & v4 Styles** | [references/versions.md](references/versions.md) | Replace all unresolved `site.*` template variables |
| **Anti-Patterns & Gotchas** | [references/patterns-gotchas.md](references/patterns-gotchas.md) | `ColorRamp`, `mapbox-gl-draw`, Engine `-o`, GeoSplats WebGPU |
| **Core JS SDK & Helpers** | [references/sdk-js-map.md](references/sdk-js-map.md), [sdk-js-helpers.md](references/sdk-js-helpers.md) | `examples-sdk-js-*` |
| **SDK v5 Markers & v4→v5 Migration** | [sdk-js-markers-popups.md](references/sdk-js-markers-popups.md), [v4-to-v5 guide](references/sdk-js-v4-to-v5-migration-guide.md) | `examples-sdk-js-marker-*` |
| **Web Frameworks** | [references/platform-guides.md](references/platform-guides.md), [web-libraries-react.md](references/web-libraries-react.md) | `examples-react-*`, `examples-vuejs-*`, `examples-svelte-*`, `examples-angular-*` |
| **Leaflet / OpenLayers / Cesium / deck.gl** | [web-libraries-leaflet.md](references/web-libraries-leaflet.md), [web-libraries-openlayers.md](references/web-libraries-openlayers.md) | `examples-leaflet-*`, `examples-openlayers-*`, `examples-cesium-*` |
| **Mobile SDKs (iOS / Android / Flutter / RN)** | [mobile-sdks-ios.md](references/mobile-sdks-ios.md), [mobile-sdks-android.md](references/mobile-sdks-android.md), [flutter](references/mobile-sdks-flutter.md), [RN](references/mobile-sdks-react-native.md) | `examples-ios-*`, `examples-android-*` |
| **Vector Schemas & Style Spec** | [planet-v4](references/map-resources-schemas-planet-v4.md), [migration](references/omt-planet-v4-migration.md), [countries](references/map-resources-schemas-countries.md), [buildings](references/map-resources-schemas-buildings.md) | `map-resources-schemas-*`, `map-resources-specifications-*`, [DDS](references/complex-dds-expressions-guide.md) |
| **Cloud REST, Admin & Server APIs** | [cloud-api](references/cloud-api-index.md), [routing](references/cloud-api-routing.md) (SDK: `maptilersdk.routing.directionsPost`), [openapi-server](references/openapi-server-api.md), [auth](references/cloud-api-authentication.md) | `cloud-api-*`, `cloud-admin-api-*`, `openapi-*` |
| **EU Data Residency (`api.maptiler.eu`)** | [EU endpoint guide](references/guides-developer-api-eu-based-api-endpoint.md) | SDK / Client JS: `config.useEuEndpoints = true`; raw URLs (Leaflet, OpenLayers, mobile, REST): swap `api.maptiler.com` → `api.maptiler.eu` |
| **On-Premise Server & Engine** | [server](references/on-prem-server-getting-started.md), [engine](references/on-prem-engine-getting-started-cli.md) | `on-prem-*` |

---

## 5. Highlighted Runnable Recipes (`examples/`)

Browse **[examples/INDEX.md](examples/INDEX.md)** for all 19 flagship recipes and 357 platform docs examples:
- [examples/display-vector-map.md](examples/display-vector-map.md) — Minimal `@maptiler/sdk` setup with Planet v4 Streets and constructor controls.
- [examples/switch-map-styles.md](examples/switch-map-styles.md) — Runtime Planet v4 style switcher preserving overlays across `styledata`.
- [examples/3d-terrain-elevation.md](examples/3d-terrain-elevation.md) — Single-flag 3D DEM terrain and pitch controls (`MapStyle.OUTDOOR`).
- [examples/globe-projection.md](examples/globe-projection.md) — 3D globe view with atmospheric `halo`, `space`, and `projectionControl`.
- [examples/3d-buildings-extrusion.md](examples/3d-buildings-extrusion.md) — Specialized `buildings` vector tileset extrusion (`height`, `facade_color`).
- [examples/custom-html-markers.md](examples/custom-html-markers.md) — Two-level animated pulsing HTML markers and interactive popups.
- [examples/marker-clustering.md](examples/marker-clustering.md) — High-density point clustering with count badges and click-to-zoom.
- [examples/vector-countries-choropleth.md](examples/vector-countries-choropleth.md) — Thematic choropleth via native MapTiler Countries vector tileset (`iso_a2`).
- [examples/routing-directions.md](examples/routing-directions.md) — Turn-by-turn directions with `maptilersdk.routing.directionsPost()`, route line, and instructions.
- [examples/geocoding-autocomplete.md](examples/geocoding-autocomplete.md) — Address autocomplete control (`@maptiler/geocoding-control`) + reverse click lookup.
- [examples/react-map-component.md](examples/react-map-component.md) — Strict-Mode React / Next.js lifecycle, `useRef` guards, and WebGL teardown.
- [examples/leaflet-maptiler-basemap.md](examples/leaflet-maptiler-basemap.md) — Leaflet vector plugin + 512px raster fallback (`tileSize: 512, zoomOffset: -1`).
- [examples/geosplats-3d-scene.md](examples/geosplats-3d-scene.md) — WebGPU 3D Gaussian Splatting (`@maptiler/geosplats`) with `navigator.gpu` guard.
