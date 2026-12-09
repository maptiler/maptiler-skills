<!-- Source URI: maptiler://skills/gotchas -->
<!-- Synced from maptiler-docs MCP (resource) -->

# MapTiler Critical Gotchas & Troubleshooting Guide

Authoritative compilation of cross-platform gotchas, common developer failure modes, and edge cases when working with MapTiler SDKs, APIs, and frameworks. Sourced from the official MapTiler agent skill repository.

---

## Quick Reference Table of 23 Gotchas

| # | Problem | Symptom | Immediate Fix |
| :-: | :--- | :--- | :--- |
| **1** | **Map container 0px height** | Map is completely blank or invisible | Set explicit container dimensions (`height: 100vh` or fixed px, `position: relative`) |
| **2** | **Reversed coordinates** | Markers or map center appear in Antarctica or wrong continent | Pass `[lng, lat]` to SDK JS, GeoJSON, and REST APIs; swap to `[lat, lng]` **only** for Leaflet |
| **3** | **Layers vanish after `setStyle()`** | Custom GeoJSON or raster layers disappear after switching style | Re-add layers inside `map.once('styledata', ...)` listener |
| **4** | **Data covers map labels** | Polygons or lines render on top of city/street text | Pass `beforeId: 'waterway-label'` or `beforeId: 'road_label'` to insert layers beneath labels |
| **5** | **Browser lag with 1000+ points** | Map stuttering or freezing on zoom/pan | Enable `cluster: true` on the GeoJSON source or use `helpers.addPoint({ cluster: true })` |
| **6** | **SPA memory leak / WebGL context loss** | Browser crashes or displays "Too many active WebGL contexts" | Always call `map.remove()` and set `mapRef.current = null` in component unmount cleanup |
| **7** | **Raw `maplibre-gl` import** | API keys must be passed manually; session billing disabled | Always import `@maptiler/sdk`, which extends MapLibre GL JS with auto auth and 3D terrain |
| **8** | **React map re-creates on state update** | Map flashes, resets zoom, or canvas flickers | Keep `useEffect` dependency array strictly empty `[]`; mutate with `map.flyTo()` or `map.setPaintProperty()` |
| **9** | **Stale closures in event handlers** | Click listeners read initial state instead of current state | Mirror state in a `useRef` (`stateRef.current = state`) and read `stateRef.current` inside handlers |
| **10** | **Browser ESM script errors** | `SyntaxError: The requested module does not provide an export named 'Map'` | In `<script type="module">`, target the `.mjs` build (`maptiler-sdk.mjs`), never the UMD build |
| **11** | **3D buildings look flat on mobile** | Buildings render as 2D flat footprints | The standard style lacks detailed 3D height fields; add the specialized `buildings` tileset source |
| **12** | **Style 404 errors on mobile** | Map style fails to load with HTTP 404 | Update endpoint from deprecated `streets-v2` family to `streets-v4` |
| **13** | **Geocoding API returns HTTP 403** | Geocoding requests rejected despite valid key | Check allowed HTTP referrers / IP whitelist in the API key settings on MapTiler Cloud Console |
| **14** | **Template tag leaks (`{{ }}`)** | Raw template placeholders (e.g. `site.versions.sdk` inside `{{ }}`) appear in generated code | Replace all Jekyll template tags with literal version strings before emitting code |
| **15** | **MapTiler Engine CLI fails to start** | `Error: output path already exists` | The output file (`.mbtiles`) or folder must NOT already exist; Engine has no `-f` / `--force` flag |
| **16** | **iOS tiles return HTTP 403** | Map view loads but all tile requests fail | `MTConfig.shared.setAPIKey(_:)` is `async` and must be called with `await` inside a `Task` before map init |
| **17** | **`mapbox-gl-draw` cursors broken** | Drawing tools display default pointer instead of crosshair | Plugin CSS targets `.mapboxgl-canvas`; add CSS fallback rule for `.maplibregl-canvas` |
| **18** | **`ColorRamp` method hallucination** | `TypeError: ColorRamp.getExpression is not a function` | The SDK `ColorRamp` class has NO `.getExpression()`. Iterate `ColorRamp.getRawColorStops()` to build MapLibre expressions manually |
| **19** | **GeoSplats blank canvas / rendering fails** | Model does not appear or throws WebGPU errors | GeoSplats SDK **requires WebGPU**. Always check `navigator.gpu` and provide a fallback UI overlay |
| **20** | **Live API key pasted in chat** | Security leak / credential exposure | Flag it immediately for rotation at `cloud.maptiler.com/account/keys/` and use `YOUR_MAPTILER_API_KEY` placeholder |
| **21** | **Inventing `addControl(new XControl())`** | Redundant or broken custom control instances | Prefer built-in constructor flags (`minimap`, `navigationControl`, `geolocateControl`, `scaleControl`, `terrainControl`, `fullscreenControl`, `projectionControl`) |
| **22** | **Hallucinated SDK class names** | Class not found errors (e.g. `MinimapControl`) | Canonical SDK classes use `Maptiler` prefix (e.g. `MaptilerMinimapControl`) |
| **23** | **GeoJSON local `file://` CORS block** | `fetch('data.geojson')` or URL-based GeoJSON source fails when loading `index.html` from disk | Browsers block `fetch` / XHR on `file://`. Serve files over a local HTTP server (e.g. `npx serve`, `python -m http.server`) or inline the GeoJSON object directly into the code (`data: { type: 'FeatureCollection', ... }`) |

---

## Detailed Explanations & Solutions

### 1. WebGL Container Height (Web)
MapLibre and MapTiler SDK canvas renderers calculate size based on parent DOM element dimensions. If the parent element lacks an explicit height, the canvas height will be `0px`:
```css
/* CORRECT */
#map {
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100%;
}
/* OR */
.map-container {
  width: 100%;
  height: 100vh;
}
```

### 2. Coordinate Order Rule
- **MapTiler SDK JS / MapLibre**: `[longitude, latitude]` — e.g. `[14.4178, 50.1167]`
- **Leaflet**: `[latitude, longitude]` — **REVERSED** — e.g. `[50.1167, 14.4178]`
- **iOS CoreLocation**: `CLLocationCoordinate2D(latitude: 50.1167, longitude: 14.4178)` — **REVERSED at struct level**

### 3. Preserving Custom Layers Across Style Switches
When calling `map.setStyle(newStyle)`, all user layers and sources attached to the previous style are removed by the WebGL engine. To preserve them:
```js
map.setStyle(maptilersdk.MapStyle.OUTDOOR);
map.once('styledata', () => {
  addCustomDataLayers(map);
});
```

### 4. 3D Building Heights and Colors: Planet v4 vs Specialized Buildings Tileset
When styling 3D buildings:
- Both MapTiler Planet v4 and the specialized `buildings` tileset use `height` and `height_min` (migrated from legacy OpenMapTiles `render_height` and `render_min_height`).
- Planet v4 provides footprint extrusion heights (`height`, `height_min`), but contains **no color attributes** (use a constant or zoom-interpolated `fill-extrusion-color`).
- The specialized `buildings` tileset provides rich 3D attributes including `facade_color`, `roof_color`, `roof_shape`, and interactive feature IDs (`unique_id: true` at z14+).
- Using legacy `render_height` in Planet v4 or the `buildings` tileset will cause 3D extrusions to fail silently with 0 height.

### 5. SDK Constructor Controls vs Manual Plugin Instantiation
Many built-in controls should be enabled directly via constructor flags rather than calling `map.addControl()`:
```js
new maptilersdk.Map({
  container: 'map',
  style: maptilersdk.MapStyle.STREETS,
  navigationControl: true, // adds NavigationControl
  geolocateControl: true,  // adds GeolocateControl
  scaleControl: true,      // adds ScaleControl
  terrainControl: true,    // adds TerrainControl
  minimap: true,           // adds MaptilerMinimapControl
});
```

### 6. Local Testing with GeoJSON (`file://` Protocol CORS Failure)
Opening an `index.html` file directly from local disk (`file:///path/to/index.html`) prevents loading external data via `fetch('data.geojson')` or `map.addSource('id', { type: 'geojson', data: './data.geojson' })`. Modern web browsers enforce security policies that block asynchronous network/file requests from the `file://` scheme:
- **Fix A (Local HTTP Server - Recommended):** Serve files over a lightweight local web server:
  ```bash
  npx serve
  # or: python3 -m http.server 8080
  ```
- **Fix B (Inline GeoJSON Data):** If testing offline without a local server, embed the GeoJSON object directly into your JavaScript code:
  ```js
  map.addSource('my-data', {
    type: 'geojson',
    data: {
      type: 'FeatureCollection',
      features: [ /* ... */ ]
    }
  });
  ```
