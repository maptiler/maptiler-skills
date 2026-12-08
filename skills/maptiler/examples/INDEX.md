# MapTiler Agent Skill — Task Examples Index (MCP-Synced Offline Fallback)

> [!IMPORTANT]
> **MCP-First Policy:** When the live `maptiler-docs` MCP server (`https://docs.maptiler.com/mcp`) is connected, prefer `get_code_example` and `read_page` first for live documentation examples. Use this local catalog of **18 standalone flagship recipes** and **358 platform docs examples** whenever MCP is unavailable, offline, or fails — or when applying curated negative-constraint templates directly.

---

## Part 1: Curated Flagship Task Recipes

### 1. Core & Basemaps
* **[display-vector-map.md](display-vector-map.md)** — Canonical `@maptiler/sdk` vector map with `MapStyle.STREETS`, constructor controls, and `[lng, lat]`.
* **[switch-map-styles.md](switch-map-styles.md)** — Runtime Planet v4 style switcher (`STREETS`, `OUTDOOR`, `SATELLITE`, `DATAVIZ.DARK`) preserving overlays across `styledata`.
* **[fly-to-camera.md](fly-to-camera.md)** — Cinematic `map.flyTo()` camera waypoints and `map.fitBounds()` with asymmetric HUD padding.

### 2. 3D Terrain, Buildings, Globe & GeoSplats
* **[3d-terrain-elevation.md](3d-terrain-elevation.md)** — Single-flag 3D DEM terrain (`terrain: true`, `terrainExaggeration`, `terrainControl`).
* **[globe-projection.md](globe-projection.md)** — Interactive 3D globe (`projection: 'globe'`, `halo: true`, `space: true`, `projectionControl`).
* **[3d-buildings-extrusion.md](3d-buildings-extrusion.md)** — Granular 3D buildings via the specialized `buildings` vector tileset (`height`, `height_min`, `facade_color`).
* **[geosplats-3d-scene.md](geosplats-3d-scene.md)** — WebGPU 3D Gaussian Splatting via `@maptiler/geosplats` with `navigator.gpu` fallback guard.

### 3. Markers, Clustering, Choropleths & Styling
* **[custom-html-markers.md](custom-html-markers.md)** — Two-level animated pulsing HTML markers (`.marker-anchor` + `.pulse-dot`) preventing CSS transform collision.
* **[marker-clustering.md](marker-clustering.md)** — High-density GeoJSON clustering with dynamic count badges and click-to-expand zoom (`<= 50,000` points).
* **[vector-countries-choropleth.md](vector-countries-choropleth.md)** — Thematic choropleth using MapTiler's native Countries vector tileset (`tiles/countries/tiles.json`, `iso_a2`).
* **[hover-feature-state.md](hover-feature-state.md)** — 60 FPS GPU polygon hover highlighting (`generateId: true`, `setFeatureState`, fill + outline composite).
* **[draw-polygon-geojson.md](draw-polygon-geojson.md)** — Interactive polygon digitizing with `MapboxDraw` and required `.maplibregl-canvas` / `pointer-events` fixes.

### 4. Geocoding, Elevation, Weather & Layer Helpers
* **[geocoding-autocomplete.md](geocoding-autocomplete.md)** — Search bar integration with `@maptiler/geocoding-control` (`select` event) + reverse click geocoding.
* **[route-and-helpers.md](route-and-helpers.md)** — One-line `helpers.addPolyline` and `helpers.addHeatmap` inserted cleanly beneath basemap labels (`beforeId: 'waterway-label'`).
* **[elevation-profile-lookup.md](elevation-profile-lookup.md)** — Point ground altitude lookup via `maptilersdk.elevation.at()`.
* **[weather-wind-radar.md](weather-wind-radar.md)** — 60 FPS animated global wind layer with `@maptiler/weather` and time scrubber.

### 5. Frameworks & Multi-Engine Integrations
* **[react-map-component.md](react-map-component.md)** — Production React / Next.js component enforcing Strict-Mode guard, `useRef`, `stateRef`, and `map.remove()`.
* **[leaflet-maptiler-basemap.md](leaflet-maptiler-basemap.md)** — Vector (`@maptiler/leaflet-maptilersdk`) and 512px raster (`tileSize: 512, zoomOffset: -1`) basemaps with `[lat, lng]` handling.

---

## Part 2: Extended Platform Examples Corpus (358 Docs Examples)

Use glob / search filters inside `skills/maptiler/examples/` with these platform prefixes (or jump to the platform get-started examples below):

| Platform | File Prefix Filter | Direct Entry Point |
| :--- | :--- | :--- |
| **MapTiler SDK JS (Web)** | `examples-sdk-js-*` | [examples-sdk-js-3d-buildings.md](examples-sdk-js-3d-buildings.md) |
| **React** | `examples-react-*` | [examples-react-sdk-get-started.md](examples-react-sdk-get-started.md) |
| **Vue.js** | `examples-vuejs-*` | [examples-vuejs-sdk-get-started.md](examples-vuejs-sdk-get-started.md) |
| **Svelte** | `examples-svelte-*` | [examples-svelte-sdk-get-started.md](examples-svelte-sdk-get-started.md) |
| **Angular** | `examples-angular-*` | [examples-angular-sdk-get-started.md](examples-angular-sdk-get-started.md) |
| **Leaflet** | `examples-leaflet-*` | [examples-leaflet-get-started.md](examples-leaflet-get-started.md) |
| **OpenLayers** | `examples-openlayers-*` | [examples-openlayers-get-started.md](examples-openlayers-get-started.md) |
| **CesiumJS** | `examples-cesium-*` | [examples-cesium-how-to-use-cesium.md](examples-cesium-how-to-use-cesium.md) |
| **iOS (Swift)** | `examples-ios-*` | [examples-ios-get-started.md](examples-ios-get-started.md) |
| **Android (Kotlin)** | `examples-android-*` | [examples-android-get-started.md](examples-android-get-started.md) |
