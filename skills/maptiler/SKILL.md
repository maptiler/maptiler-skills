---
name: maptiler
description: >-
  Expert skill for the MapTiler platform — SDK JS, GeoSplats, Cloud REST/Admin APIs,
  mobile SDKs, MapTiler Server/Engine, and vector schemas. USE WHEN adding web or mobile
  maps, showing locations or routes, geocoding, reverse geocoding, elevation, IP
  geolocation, weather, CRS/EPSG transforms, static maps, vector tilesets (Planet v4,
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

## 1. Mandatory Agent Workflow

1. **Check Standalone Recipes First ([examples/INDEX.md](examples/INDEX.md)):** Pick a curated runnable recipe before writing boilerplate or guessing imports.
2. **Resolve Versions & Styles ([references/versions.md](references/versions.md)):** Read current pinned package/CDN versions (`@maptiler/sdk v4.2.0`) and Planet v4 style constants before emitting code. Never leak unresolved Liquid/Jekyll template placeholders (`{{` ... `}}`).
3. **Consult Deep Specs & Guardrails ([references/INDEX.md](references/INDEX.md)):** Read [references/patterns-gotchas.md](references/patterns-gotchas.md) for runtime constraints and [references/platform-guides.md](references/platform-guides.md) for React/Vue/Svelte/Angular, SwiftUI/Kotlin, CDN, and Cloud API templates.
4. **Use Live Docs MCP When Connected (`maptiler-docs` at `https://docs.maptiler.com/mcp`):** For OpenAPI 3.1 Cloud/Server endpoints, live tile schemas, framework best practices, or long-tail platform APIs, prefer querying the live MCP tools below instead of reading large static reference dumps; fall back to local `references/` and `examples/` when offline or when MCP is unavailable.

| Live MCP Tool (`maptiler-docs`) | When to Call |
| :--- | :--- |
| `search_docs` / `read_page` | Search live MapTiler docs or read clean Markdown for any `docs.maptiler.com` path |
| `get_code_example` / `get_best_practices` | Fetch up-to-date feature snippets and framework lifecycle/negative-constraint rules |
| `get_schema` / `styles_catalog` | Inspect live Planet v4, Buildings, Countries, or raster schemas and `MapStyle.*` variants |
| `get_api_spec` | Fetch OpenAPI 3.1 endpoints, auth, parameters, and schemas for Cloud REST & Server APIs |

---

## 2. Critical Negative Constraints & Anti-Patterns

| Forbidden Pattern (DO NOT EMIT) | Enforced MapTiler Standard |
| :--- | :--- |
| `import mapboxgl from 'mapbox-gl'` or raw `maplibre-gl` for MapTiler web maps | Import `* as maptilersdk from '@maptiler/sdk'` + `@maptiler/sdk/dist/maptiler-sdk.css` (`maptiler-sdk.mjs` in `<script type="module">`) |
| Deprecated v2 styles (`streets-v2`, `basic-v2`, `outdoor-v2`, `satellite-v2`, `hybrid`, `topo-v2`, `dataviz-dark`) | Use `maptilersdk.MapStyle.*` (`STREETS`, `BASE`, `OUTDOOR`, `SATELLITE`, `HYBRID`, `DATAVIZ.DARK`) or `*-v4` IDs |
| `#map` container with missing height (causes `0px` invisible canvas collapse) | Always enforce explicit height: `#map { position: relative; width: 100%; height: 100vh; }` |
| CSS `@keyframes` `transform` directly on `Marker` root DOM element (snaps marker to `0,0`) | Use a two-level wrapper: un-animated `.marker-anchor` root + animated `.pulse-dot` child |
| Synchronous `map.addSource()` / `map.addLayer()` without readiness guard | Wrap in `if (map.isStyleLoaded()) ... else map.once('load', ...)` and re-add on `styledata` after `setStyle()` |
| Bloated multi-hundred-line inline GeoJSON for countries/states choropleths | Use MapTiler Countries tileset (`tiles/countries/tiles.json`, `source-layer: 'administrative'`, `level == 0`, `iso_a2`) |
| Client-side GeoJSON clustering above `50,000` points or >100 MB GeoJSON files | Cap browser clustering at `<= 50,000` points; recommend MapTiler Cloud Data / Tilesets Admin API above that |
| Planet v4 `render_height` or legacy OMT `transportation` / `place` names on specialized layers | Specialized `buildings` tileset uses `height`/`height_min`/`facade_color`; Planet v4 uses `road`, `road_label`, `country_label` |
| Swapped `[lat, lng]` coordinates or Leaflet raster tiles without 512px sizing / `/512/` URL path | Keep `[lng, lat]` for MapTiler SDK/GeoJSON/REST; swap for `[lat, lng]` Leaflet/iOS CoreLocation; Leaflet raster needs `tileSize: 512, zoomOffset: -1` |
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
  import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v4.2.0/maptiler-sdk.mjs';
  maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY'; // Vite: import.meta.env.VITE_MAPTILER_API_KEY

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
  new maptilersdk.Marker({ element: anchor }).setLngLat([14.4178, 50.1167]).addTo(map);

  // SPA unmount teardown: map.remove(); (prevents WebGL context exhaustion)
</script>
```
> Constructor flags (`navigationControl`, `geolocateControl`, `scaleControl`, `terrainControl`, `fullscreenControl`, `projectionControl`, `minimap`) accept `true`, a corner string, or options. Also supports single-flag `terrain: true` and `projection: 'globe'`. See [references/sdk-js-map.md](references/sdk-js-map.md) & [references/sdk-js-controls.md](references/sdk-js-controls.md).

---

## 4. Platform & Topic Router (`references/` & `examples/`)

| Platform / Topic | Tier-2 Reference Entry | Tier-3 Examples / Search Prefix |
| :--- | :--- | :--- |
| **Pinned Versions & v4 Styles** | [references/versions.md](references/versions.md) | Replace all unresolved `site.*` template variables |
| **Anti-Patterns & Gotchas** | [references/patterns-gotchas.md](references/patterns-gotchas.md) | `ColorRamp`, `mapbox-gl-draw`, Engine `-o`, GeoSplats WebGPU |
| **Core JS SDK & Helpers** | [references/sdk-js-map.md](references/sdk-js-map.md), [sdk-js-helpers.md](references/sdk-js-helpers.md) | `examples-sdk-js-*` |
| **Web Frameworks** | [references/platform-guides.md](references/platform-guides.md), [web-libraries-react.md](references/web-libraries-react.md) | `examples-react-*`, `examples-vuejs-*`, `examples-svelte-*`, `examples-angular-*` |
| **Leaflet / OpenLayers / Cesium / deck.gl** | [web-libraries-leaflet.md](references/web-libraries-leaflet.md), [web-libraries-openlayers.md](references/web-libraries-openlayers.md) | `examples-leaflet-*`, `examples-openlayers-*`, `examples-cesium-*` |
| **Mobile SDKs (iOS / Android / Flutter / RN)** | [mobile-sdks-ios.md](references/mobile-sdks-ios.md), [mobile-sdks-android.md](references/mobile-sdks-android.md), [flutter](references/mobile-sdks-flutter.md), [RN](references/mobile-sdks-react-native.md) | `examples-ios-*`, `examples-android-*` |
| **Cloud REST & Admin APIs** | [cloud-api-index.md](references/cloud-api-index.md), [cloud-admin-api-index.md](references/cloud-admin-api-index.md), [auth](references/cloud-api-authentication.md) | `cloud-api-*`, `cloud-admin-api-*` |
| **Vector Schemas & Style Spec** | [planet-v4](references/map-resources-schemas-planet-v4.md), [countries](references/map-resources-schemas-countries.md), [buildings](references/map-resources-schemas-buildings.md) | `map-resources-schemas-*`, `map-resources-specifications-*`, [DDS](references/complex-dds-expressions-guide.md) |
| **On-Premise Server & Engine** | [server](references/on-prem-server-getting-started.md), [engine](references/on-prem-engine-getting-started-cli.md) | `on-prem-*` |

---

## 5. Highlighted Runnable Recipes (`examples/`)

Browse **[examples/INDEX.md](examples/INDEX.md)** for all 18 flagship recipes and 358 platform docs examples:
- [examples/display-vector-map.md](examples/display-vector-map.md) — Minimal `@maptiler/sdk` setup with Planet v4 Streets and constructor controls.
- [examples/switch-map-styles.md](examples/switch-map-styles.md) — Runtime Planet v4 style switcher preserving overlays across `styledata`.
- [examples/3d-terrain-elevation.md](examples/3d-terrain-elevation.md) — Single-flag 3D DEM terrain and pitch controls (`MapStyle.OUTDOOR`).
- [examples/globe-projection.md](examples/globe-projection.md) — 3D globe view with atmospheric `halo`, `space`, and `projectionControl`.
- [examples/3d-buildings-extrusion.md](examples/3d-buildings-extrusion.md) — Specialized `buildings` vector tileset extrusion (`height`, `facade_color`).
- [examples/custom-html-markers.md](examples/custom-html-markers.md) — Two-level animated pulsing HTML markers and interactive popups.
- [examples/marker-clustering.md](examples/marker-clustering.md) — High-density point clustering with count badges and click-to-zoom.
- [examples/vector-countries-choropleth.md](examples/vector-countries-choropleth.md) — Thematic choropleth via native MapTiler Countries vector tileset (`iso_a2`).
- [examples/geocoding-autocomplete.md](examples/geocoding-autocomplete.md) — Address autocomplete control (`@maptiler/geocoding-control`) + reverse click lookup.
- [examples/react-map-component.md](examples/react-map-component.md) — Strict-Mode React / Next.js lifecycle, `useRef` guards, and WebGL teardown.
- [examples/leaflet-maptiler-basemap.md](examples/leaflet-maptiler-basemap.md) — Leaflet vector plugin + 512px raster fallback (`tileSize: 512, zoomOffset: -1`).
- [examples/geosplats-3d-scene.md](examples/geosplats-3d-scene.md) — WebGPU 3D Gaussian Splatting (`@maptiler/geosplats`) with `navigator.gpu` guard.
