---
name: maptiler
description: >-
  Expert skill for the whole MapTiler platform — SDK JS v5, GeoSplats, Cloud REST and
  Service APIs, Client/Upload JS, mobile SDKs, Server/Engine, schemas, and Map Designer.
  USE WHEN building web or mobile maps; markers, popups, clustering, heatmaps; routing
  and directions; geocoding; IP geolocation; map language; elevation; weather; CRS/EPSG
  transforms; static map images; ImageViewer floor plans; uploading data or tilesets;
  3D terrain, globe, buildings, satellite; styles, icons, attribution; tile schemas
  (Planet v4, Buildings, Countries, Contours, Outdoor, Ocean, Landcover, Cadastre);
  API keys, service tokens, sessions billing, EU data residency (api.maptiler.eu);
  React, Vue, Svelte, Angular, Next.js, Leaflet, OpenLayers, MapLibre GL JS, Cesium,
  deck.gl, Unity, Unreal, QGIS, Tableau; iOS, Android, Flutter, React Native; or
  self-hosting MapTiler Server/Engine.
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
2. **Primary Source — Query `maptiler-docs` MCP Server First (`https://docs.maptiler.com/mcp`):** Whenever `maptiler-docs` MCP tools are connected, call them **FIRST** for documentation, tile schemas, OpenAPI 3.1 specs, framework best practices, and code examples. **Do NOT read static fallback dumps (`references/` or `examples/examples-*.md`) when MCP succeeds.** One exception, **version numbers:** docs pages can lag behind a release, so compare with [references/versions.md](references/versions.md) (latest npm / GitHub releases) and pin the higher number.
3. **Offline / Failure Fallback ONLY — Local `examples/` & `references/`:** Consult local curated recipes ([examples/INDEX.md](examples/INDEX.md)), [references/versions.md](references/versions.md), [references/patterns-gotchas.md](references/patterns-gotchas.md), [references/platform-guides.md](references/platform-guides.md), and static dumps in [references/INDEX.md](references/INDEX.md) **ONLY when `maptiler-docs` MCP is unavailable, unreachable, returns an error, or is not configured** in the client.

| Live MCP Tool (`maptiler-docs`) | Primary Call For |
| :--- | :--- |
| `get_best_practices` / `search_docs` / `read_page` | Framework lifecycles, anti-patterns, and clean `docs.maptiler.com` Markdown |
| `get_code_example` / `styles_catalog` | Up-to-date feature snippets (`npm-esm` / `standalone-html`) and `MapStyle.*` variants |
| `get_schema` / `get_api_spec` | Live Planet v4, Buildings, Countries schemas and Cloud/Server OpenAPI 3.1 endpoints |

---

## 2. Critical Negative Constraints & Anti-Patterns

| Forbidden Pattern (DO NOT EMIT) | Enforced MapTiler Standard |
| :--- | :--- |
| `import mapboxgl from 'mapbox-gl'` or raw `maplibre-gl` for MapTiler web maps | Import `* as maptilersdk from '@maptiler/sdk'` + `@maptiler/sdk/dist/maptiler-sdk.css` (`maptiler-sdk.min.mjs` in `<script type="module">`) |
| Deprecated v2 map styles (`streets-v2`, `basic-v2`, `outdoor-v2`, `satellite-v2`, `hybrid`, `topo-v2`, `dataviz-dark`) | Use `maptilersdk.MapStyle.*` (`STREETS`, `BASE`, `OUTDOOR`, `SATELLITE`, `HYBRID`, `DATAVIZ.DARK`) or `*-v4` IDs. Datasets under `/tiles/` keep their `-v2` IDs (`satellite-v2`, `terrain-rgb-v2`) |
| `#map` container with missing height (causes `0px` invisible canvas collapse) | Always enforce explicit height: `#map { position: relative; width: 100%; height: 100vh; }` |
| CSS `@keyframes` `transform` directly on `Marker` root DOM element (snaps marker to `0,0`) | Use a two-level wrapper: un-animated `.marker-anchor` root + animated `.pulse-dot` child |
| `map.addSource()` / `map.addLayer()` without a readiness guard, or guarded by `if (map.isStyleLoaded()) … else map.once('load', …)` (called after load while tiles are loading, it never runs) | `await map.onReadyAsync();` first (resolves at once when the map is ready); after `setStyle()` re-add on `map.once('styledata', …)` |
| `beforeId: 'waterway-label'` / `'road_label'` (in no MapTiler style: the layer is dropped **without any error**) | Find the label layers: `const l = map.getStyle().layers; const labelsId = l[l.findLastIndex((x) => x.type !== 'symbol') + 1]?.id;` |
| Next.js: `dynamic(() => import('./Map'), { ssr: false })` in a page or layout, as some docs show (the build fails) | Put `'use client'` on top of the map component and import it directly in the page |
| Bloated multi-hundred-line inline GeoJSON for countries/states choropleths | Use MapTiler Countries tileset (`tiles/countries/tiles.json`, `source-layer: 'administrative'`, `level == 0`, `iso_a2`) |
| Client-side GeoJSON clustering above `50,000` points or >100 MB GeoJSON files | Cap browser clustering at `<= 50,000` points; recommend MapTiler Cloud Data / Tilesets Admin API above that |
| Legacy OMT `render_height` / `transportation` / `place` names | Planet v4 and `buildings` use `height`/`height_min` (`buildings` adds `facade_color`); Planet v4 uses `road`, `road_label`, `country_label` |
| Swapped `[lat, lng]` coordinates or Leaflet raster tiles without 512px sizing / `/512/` URL path | Keep `[lng, lat]` for MapTiler SDK/GeoJSON/REST; swap for `[lat, lng]` Leaflet/iOS CoreLocation; Leaflet raster needs `tileSize: 512, zoomOffset: -1` |
| v4-era SDK code on v5: `marker.addTo(map)`, `Marker({ color })`, `scale: 1.5`, `rtlTextPlugin`, `addImage()` inside `styleimagemissing`, `JSON.parse()` on nested feature props | `map.addMarker(marker)` / `map.removeMarker(id)`; `innerColor`/`outerColor`/`contentColor`/`outlineColor`; `scale: [x, y]`; drop `rtlTextPlugin`; `map.setMissingStyleImageResolver()`; read nested props directly. Plain v4 marker = `MarkerMLGL` |
| Invented routing APIs (`routing.create`, `/tiles/routing/`), OSRM, Mapbox Directions, `profile: 'walking' / 'driving' / 'cycling'` | Data: `maptilersdk.routing.directionsPost({ profile, locations: [{ lon, lat }, …] })` → `route.legs[].geometry`, `route.summary`, `alternates`. UI panel: `DirectionsControl` from `@maptiler/routing-control/directions` (SDK v5, geocoding v4). Profiles only `car`, `truck`, `bicycle`, `pedestrian`; see `examples/routing-*.md` and `examples/examples-sdk-js-routing-control-*.md` |
| `gc.addEventListener('pick', …)` on a `GeocodingControl` (that API belongs to the `<maptiler-geocoder>` web component); geocoding-control v1–v3 builds (exception: Leaflet 1.9 uses `v3.1.1/leaflet.umd.js`) | Map control: `new GeocodingControl({...})` from `maptilersdk.cdn.mjs` (v4), `map.addControl(gc)`, `gc.on('pick' \| 'select', (e) => …)`. Web component `<maptiler-geocoder>`: `el.addEventListener('pick', (e) => e.detail)` |
| SDK v5 with `@maptiler/leaflet-maptilersdk`, or with `@maptiler/3d` / `@maptiler/weather` v4; `helpers.add*` (deprecated in SDK 5.1) | Leaflet plugin: pin SDK `v4.2.1` (as docs examples do). 3D and Weather: use their v5 releases. Elevation-profile, marker-layout, AR run on SDK v5 via CDN (npm caveats: gotchas). Instead of helpers: `HeatmapLayer` / `LineLayer` / `PolygonLayer` / `PointLayer` |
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
  import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';
  maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY'; // Vite: import.meta.env.VITE_MAPTILER_API_KEY
  // EU data residency (paid plans only): maptilersdk.config.useEuEndpoints = true; — set before new Map()

  const map = new maptilersdk.Map({
    container: 'map',
    style: maptilersdk.MapStyle.STREETS,
    center: [14.4178, 50.1167], // [lng, lat] — NEVER [lat, lng]
    zoom: 12,
    navigationControl: 'top-right',
    // Optional: geolocate: maptilersdk.GeolocationType.POINT (IP-based, no prompt), language: maptilersdk.Language.AUTO
    scaleControl: 'bottom-left',
  });

  // Wait until the map is ready, then add sources and layers (also safe in late callbacks)
  await map.onReadyAsync();
  map.addSource('countries', { type: 'vector', url: 'https://api.maptiler.com/tiles/countries/tiles.json' });

  // Two-level HTML Marker: root handles SDK translate3d, child handles CSS animations
  const anchor = document.createElement('div');
  const dot = document.createElement('div');
  dot.className = 'pulse-dot';
  anchor.appendChild(dot);
  const marker = new maptilersdk.Marker({ element: anchor }).setLngLat([14.4178, 50.1167]);
  map.addMarker(marker); // v5: map.addMarker() (marker.addTo(map) is deprecated); remove via map.removeMarker(marker.id)

  // Routing (only when the task needs a route; 8 requests per call): locations are { lon, lat }; geometry comes back as [lng, lat]
  const { route } = await maptilersdk.routing.directionsPost({ profile: 'pedestrian', locations: [{ lon: 14.4213, lat: 50.0875 }, { lon: 14.4005, lat: 50.0909 }] });
  const routeLine = { type: 'LineString', coordinates: route.legs.flatMap((leg) => leg.geometry) }; // route.summary.totalTime (s), totalLength

  // SPA unmount teardown: map.remove(); (prevents WebGL context exhaustion)
</script>
```
> **v5 runtime:** WebGL2 required. The MapLibre worker loads separately — strict CSP needs `worker-src 'self' blob: https://cdn.maptiler.com`; to bundle it, import `@maptiler/sdk/vite-worker`, `@maptiler/sdk/webpack-worker`, or `@maptiler/sdk/next-worker` (+ `withMaptilerWorker` in `next.config.mjs`) before the SDK; self-hosted builds must serve `maplibre-gl-worker.mjs` + `maplibre-gl-shared.mjs` beside the bundle. See [references/sdk-js-v4-to-v5-migration-guide.md](references/sdk-js-v4-to-v5-migration-guide.md).
>
> Constructor flags (`navigationControl`, `geolocateControl`, `scaleControl`, `terrainControl`, `fullscreenControl`, `projectionControl`, `minimap`) accept `true` or a corner string. Only `minimap` also accepts options: an options object breaks the others, so use `map.addControl(new maptilersdk.ScaleControl({ unit: 'metric' }), 'bottom-left')` for those. Also supports single-flag `terrain: true` and `projection: 'globe'`. See [references/sdk-js-map.md](references/sdk-js-map.md) & [references/sdk-js-controls.md](references/sdk-js-controls.md).

---

## 4. Platform & Topic Router (`references/` & `examples/`)

Every docs.maptiler.com page has a 1:1 offline copy, named by prefix. Entry pages for every area: [references/INDEX.md § Topic Router](references/INDEX.md#topic-router-by-docs-area); full catalogs: [references/INDEX.md](references/INDEX.md), [examples/INDEX.md](examples/INDEX.md).

| Area | Start Here | Search Prefixes |
| :--- | :--- | :--- |
| Versions, styles, gotchas | [versions](references/versions.md) (resolve every `site.*` variable), [gotchas](references/patterns-gotchas.md), [styles](references/styles-catalog.md) | `updates-*` |
| SDK JS v5 core, markers, language | [map](references/sdk-js-map.md), [controls](references/sdk-js-controls.md), [markers](references/sdk-js-markers-popups.md), [v4→v5](references/sdk-js-v4-to-v5-migration-guide.md), [languages](references/sdk-js-languages.md) | `sdk-js-*`, `examples-sdk-js-*` |
| SDK modules, GeoSplats | [geocoding](references/sdk-js-module-geocoding.md), [weather](references/sdk-js-module-weather.md), [GeoSplats](references/geosplats-sdk.md) | `sdk-js-module-*`, `geosplats-*` |
| Frameworks & engines | [platform-guides](references/platform-guides.md), [React](references/web-libraries-react.md), [Leaflet](references/web-libraries-leaflet.md) | `web-libraries-*`, `examples-react-*`, `examples-leaflet-*` |
| Mobile | [iOS](references/mobile-sdks-ios.md), [Android](references/mobile-sdks-android.md), [Flutter](references/mobile-sdks-flutter.md), [React Native](references/mobile-sdks-react-native.md) | `mobile-sdks-*`, `examples-ios-*`, `examples-android-*` |
| Cloud REST APIs & clients | [index](references/cloud-api-index.md), [client-js](references/client-js.md) (SDK re-exports it: `maptilersdk.geocoding / routing / …`) | `cloud-api-*`, `openapi-*` |
| Service API, keys, billing, EU | [service API](references/cloud-admin-api-index.md), [credentials](references/guides-developer-credentials.md), [EU endpoint](references/guides-developer-api-eu-based-api-endpoint.md) | `cloud-admin-api-*`, `guides-developer-*`, `guides-account-*` |
| Map design, your data, no-code | [map design](references/guides-map-design.md), [add data](references/guides-adding-data.md), [using a map](references/guides-using-map.md) | `guides-map-design-*`, `guides-adding-data-*`, `guides-*` |
| Schemas & style spec | [Planet v4](references/map-resources-schemas-planet-v4.md), [OMT migration](references/omt-planet-v4-migration.md), [style spec](references/map-resources-specifications-overview.md) | `map-resources-*` |
| Server & Engine (on-prem) | [Server](references/guides-on-prem-server.md), [Engine](references/guides-on-prem-engine.md) | `on-prem-*`, `openapi-server-*` |
| AI / MCP | [MCP server](references/guides-developer-ai-mcp.md), [core rules](references/mcp-core-rules.md) | `mcp-*` |

---

## 5. Task → Runnable Recipe (`examples/`)

All 28 curated recipes are standalone, use the versions in [versions](references/versions.md), and are listed in [examples/INDEX.md](examples/INDEX.md) with 388 docs examples.

| Task | Recipe |
| :--- | :--- |
| Basic map, style switching, camera | [display-vector-map](examples/display-vector-map.md) · [switch-map-styles](examples/switch-map-styles.md) · [fly-to-camera](examples/fly-to-camera.md) |
| 3D terrain, globe, buildings, GeoSplats | [3d-terrain-elevation](examples/3d-terrain-elevation.md) · [globe-projection](examples/globe-projection.md) · [3d-buildings-extrusion](examples/3d-buildings-extrusion.md) · [geosplats-3d-scene](examples/geosplats-3d-scene.md) |
| Markers, clustering, choropleth, hover, drawing | [custom-html-markers](examples/custom-html-markers.md) · [marker-clustering](examples/marker-clustering.md) · [vector-countries-choropleth](examples/vector-countries-choropleth.md) · [hover-feature-state](examples/hover-feature-state.md) · [draw-polygon-geojson](examples/draw-polygon-geojson.md) · [data layers: heatmap, line, polygon, point](examples/vector-layer-helpers.md) |
| Routing & directions | [routing-control-directions](examples/routing-control-directions.md) · [routing-directions](examples/routing-directions.md) · [routing-profiles-alternatives](examples/routing-profiles-alternatives.md) · [routing-multi-stop-waypoints](examples/routing-multi-stop-waypoints.md) · [routing-elevation-profile](examples/routing-elevation-profile.md) · [routing-node-backend](examples/routing-node-backend.md) |
| Geocoding, IP geolocation & language | [geocoding-autocomplete](examples/geocoding-autocomplete.md) · [ip-geolocation-language](examples/ip-geolocation-language.md) |
| Elevation, weather, CRS transforms | [elevation-profile-lookup](examples/elevation-profile-lookup.md) · [weather-wind-radar](examples/weather-wind-radar.md) · [coordinates-transform](examples/coordinates-transform.md) |
| Static images & non-georeferenced images | [static-map-image](examples/static-map-image.md) · [image-viewer](examples/image-viewer.md) |
| Frameworks & other engines | [react-map-component](examples/react-map-component.md) · [leaflet-maptiler-basemap](examples/leaflet-maptiler-basemap.md) |
