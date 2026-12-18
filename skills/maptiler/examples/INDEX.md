# MapTiler Agent Skill — Task Examples Index (MCP-Synced Offline Fallback)

> [!IMPORTANT]
> **MCP-First Policy:** When the live `maptiler-docs` MCP server (`https://docs.maptiler.com/mcp`) is connected, prefer `get_code_example` and `read_page` first for live documentation examples. Use this local catalog of **28 standalone flagship recipes** and **388 platform docs examples** whenever MCP is unavailable, offline, or fails — or when applying curated negative-constraint templates directly.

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

### 4. Routing, Geocoding, Elevation, Weather & Layer Helpers
* **[geocoding-autocomplete.md](geocoding-autocomplete.md)** — Search bar integration with `@maptiler/geocoding-control` (`select` event) + reverse click geocoding.
* **[routing-profiles-alternatives.md](routing-profiles-alternatives.md)** — Car / bicycle / pedestrian / truck `profile` + typed `profileOptions`, up to 3 `alternates`, selectable route list.
* **[routing-multi-stop-waypoints.md](routing-multi-stop-waypoints.md)** — Ordered multi-stop routes, pass-through `waypoint: false`, `avoidances` (tolls / highway / ferry), `avoidLocations` no-go zone, draggable v5 markers.
* **[routing-elevation-profile.md](routing-elevation-profile.md)** — Bicycle route + `elevation.fromLineString()` SVG elevation chart with ascent / descent.
* **[routing-node-backend.md](routing-node-backend.md)** — Node.js backend: `@maptiler/client` geocoding → routing → JSON summary, plus raw REST `curl`.
* **[routing-control-directions.md](routing-control-directions.md)** — Ready-made route planner UI: `DirectionsControl` from `@maptiler/routing-control/directions` v1.0.0 (SDK v5 + Geocoding control v4), sidebar / corner / element placement, events.
* **[routing-directions.md](routing-directions.md)** — Turn-by-turn routing via SDK v5 `maptilersdk.routing.directionsPost()` (`car`/`truck`/`bicycle`/`pedestrian`), route line, `fitBounds`, time/distance, instructions.
* **[vector-layer-helpers.md](vector-layer-helpers.md)** — One-line `helpers.addPolyline` and `helpers.addHeatmap` inserted cleanly beneath basemap labels (`beforeId: 'waterway-label'`).
* **[elevation-profile-lookup.md](elevation-profile-lookup.md)** — Point ground altitude lookup via `maptilersdk.elevation.at()`.
* **[weather-wind-radar.md](weather-wind-radar.md)** — 60 FPS animated global wind layer with `@maptiler/weather` and time scrubber.

### 5. Location Services, Static Images & Non-Georeferenced Images
* **[ip-geolocation-language.md](ip-geolocation-language.md)** — Center on the visitor by IP (`geolocate: GeolocationType.POINT`), `maptilersdk.geolocation.info()`, and `Language.*` / `map.setLanguage()` switching.
* **[coordinates-transform.md](coordinates-transform.md)** — `maptilersdk.coordinates.transform()` WGS84 → national grid (EPSG:5514) on click + `coordinates.search()`.
* **[static-map-image.md](static-map-image.md)** — `maptilersdk.staticMaps.centered / bounded / automatic` URL builders (`markers`, `path`, HiDPI, WebP) + raw REST URLs.
* **[image-viewer.md](image-viewer.md)** — `maptilersdk.ImageViewer` for floor plans and scans served by the Images API (`imageUUID`, ready/error events).

### 6. Frameworks & Multi-Engine Integrations
* **[react-map-component.md](react-map-component.md)** — Production React / Next.js component enforcing Strict-Mode guard, `useRef`, `stateRef`, and `map.remove()`.
* **[leaflet-maptiler-basemap.md](leaflet-maptiler-basemap.md)** — Vector (`@maptiler/leaflet-maptilersdk`) and 512px raster (`tileSize: 512, zoomOffset: -1`) basemaps with `[lat, lng]` handling.

---

## Part 2: Extended Platform Examples Corpus (388 Docs Examples)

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

---

<!-- BEGIN AUTO-CATALOG (generated by .github/scripts/build_indexes.py; do not edit by hand) -->

## Full examples catalog (416 files)

Every file in this folder, one per line, grouped by family. Link text drops the family prefix shown in the heading.

### Curated & standalone, 28

- [3d-buildings-extrusion](3d-buildings-extrusion.md)
- [3d-terrain-elevation](3d-terrain-elevation.md)
- [coordinates-transform](coordinates-transform.md)
- [custom-html-markers](custom-html-markers.md)
- [display-vector-map](display-vector-map.md)
- [draw-polygon-geojson](draw-polygon-geojson.md)
- [elevation-profile-lookup](elevation-profile-lookup.md)
- [fly-to-camera](fly-to-camera.md)
- [geocoding-autocomplete](geocoding-autocomplete.md)
- [geosplats-3d-scene](geosplats-3d-scene.md)
- [globe-projection](globe-projection.md)
- [hover-feature-state](hover-feature-state.md)
- [image-viewer](image-viewer.md)
- [ip-geolocation-language](ip-geolocation-language.md)
- [leaflet-maptiler-basemap](leaflet-maptiler-basemap.md)
- [marker-clustering](marker-clustering.md)
- [react-map-component](react-map-component.md)
- [routing-control-directions](routing-control-directions.md)
- [routing-directions](routing-directions.md)
- [routing-elevation-profile](routing-elevation-profile.md)
- [routing-multi-stop-waypoints](routing-multi-stop-waypoints.md)
- [routing-node-backend](routing-node-backend.md)
- [routing-profiles-alternatives](routing-profiles-alternatives.md)
- [static-map-image](static-map-image.md)
- [switch-map-styles](switch-map-styles.md)
- [vector-countries-choropleth](vector-countries-choropleth.md)
- [vector-layer-helpers](vector-layer-helpers.md)
- [weather-wind-radar](weather-wind-radar.md)

### SDK JS (web) (`examples-sdk-js-*`), 286

- [3d-buildings](examples-sdk-js-3d-buildings.md)
- [3d-extrusion-floorplan](examples-sdk-js-3d-extrusion-floorplan.md)
- [3d-js-animated-flight](examples-sdk-js-3d-js-animated-flight.md)
- [3d-js-animated](examples-sdk-js-3d-js-animated.md)
- [3d-js-cinematic-path](examples-sdk-js-3d-js-cinematic-path.md)
- [3d-js-events](examples-sdk-js-3d-js-events.md)
- [3d-js-flight](examples-sdk-js-3d-js-flight.md)
- [3d-js-get-started](examples-sdk-js-3d-js-get-started.md)
- [3d-js-intersections](examples-sdk-js-3d-js-intersections.md)
- [3d-js-model-interaction](examples-sdk-js-3d-js-model-interaction.md)
- [3d-js-multi](examples-sdk-js-3d-js-multi.md)
- [3d-js-pitch](examples-sdk-js-3d-js-pitch.md)
- [3d-js-plane](examples-sdk-js-3d-js-plane.md)
- [3d-js-point-cad](examples-sdk-js-3d-js-point-cad.md)
- [3d-js-point-cloud-dundee](examples-sdk-js-3d-js-point-cloud-dundee.md)
- [3d-js-point-cloud-lidar](examples-sdk-js-3d-js-point-cloud-lidar.md)
- [3d-js-point-cloud-nmh](examples-sdk-js-3d-js-point-cloud-nmh.md)
- [3d-js-position-relative](examples-sdk-js-3d-js-position-relative.md)
- [3d-js-roll-pitch](examples-sdk-js-3d-js-roll-pitch.md)
- [3d-js-roll](examples-sdk-js-3d-js-roll.md)
- [3d-map](examples-sdk-js-3d-map.md)
- [add-3d-model-terrain](examples-sdk-js-add-3d-model-terrain.md)
- [add-3d-model](examples-sdk-js-add-3d-model.md)
- [add-image-animated](examples-sdk-js-add-image-animated.md)
- [add-image-generated](examples-sdk-js-add-image-generated.md)
- [add-image-missing-generated](examples-sdk-js-add-image-missing-generated.md)
- [add-image-stretchable](examples-sdk-js-add-image-stretchable.md)
- [add-image](examples-sdk-js-add-image.md)
- [add-map](examples-sdk-js-add-map.md)
- [animate-a-line](examples-sdk-js-animate-a-line.md)
- [animate-camera-around-point](examples-sdk-js-animate-camera-around-point.md)
- [animate-images](examples-sdk-js-animate-images.md)
- [animate-marker](examples-sdk-js-animate-marker.md)
- [animate-point-along-line](examples-sdk-js-animate-point-along-line.md)
- [animate-point-along-route](examples-sdk-js-animate-point-along-route.md)
- [animated-route](examples-sdk-js-animated-route.md)
- [ar-control-custom](examples-sdk-js-ar-control-custom.md)
- [ar-control-geojson-line](examples-sdk-js-ar-control-geojson-line.md)
- [ar-control-no-button](examples-sdk-js-ar-control-no-button.md)
- [ar-control-qr](examples-sdk-js-ar-control-qr.md)
- [ar-control](examples-sdk-js-ar-control.md)
- [attribution-position](examples-sdk-js-attribution-position.md)
- [built-in-styles](examples-sdk-js-built-in-styles.md)
- [cadastre](examples-sdk-js-cadastre.md)
- [camera-animation](examples-sdk-js-camera-animation.md)
- [canvas-source](examples-sdk-js-canvas-source.md)
- [center-on-symbol](examples-sdk-js-center-on-symbol.md)
- [change-building-color-based-on-zoom-level](examples-sdk-js-change-building-color-based-on-zoom-level.md)
- [change-case-of-labels](examples-sdk-js-change-case-of-labels.md)
- [change-map-styles](examples-sdk-js-change-map-styles.md)
- [choropleth-geojson](examples-sdk-js-choropleth-geojson.md)
- [cluster-html](examples-sdk-js-cluster-html.md)
- [cluster](examples-sdk-js-cluster.md)
- [color-ramp-custom](examples-sdk-js-color-ramp-custom.md)
- [color-ramp-resample](examples-sdk-js-color-ramp-resample.md)
- [color-switcher](examples-sdk-js-color-switcher.md)
- [contour-lines](examples-sdk-js-contour-lines.md)
- [contour-meter-feet](examples-sdk-js-contour-meter-feet.md)
- [control-legend-choropleth](examples-sdk-js-control-legend-choropleth.md)
- [control-legend](examples-sdk-js-control-legend.md)
- [control-minimap](examples-sdk-js-control-minimap.md)
- [control-scale](examples-sdk-js-control-scale.md)
- [control-style-switcher](examples-sdk-js-control-style-switcher.md)
- [cooperative-gestures](examples-sdk-js-cooperative-gestures.md)
- [countries-filter](examples-sdk-js-countries-filter.md)
- [countries-with-own-data](examples-sdk-js-countries-with-own-data.md)
- [custom-control-compass-rose](examples-sdk-js-custom-control-compass-rose.md)
- [custom-control](examples-sdk-js-custom-control.md)
- [custom-controls-declarative](examples-sdk-js-custom-controls-declarative.md)
- [custom-controls-programmatic](examples-sdk-js-custom-controls-programmatic.md)
- [custom-map](examples-sdk-js-custom-map.md)
- [custom-marker-icons](examples-sdk-js-custom-marker-icons.md)
- [custom-points-icon-png](examples-sdk-js-custom-points-icon-png.md)
- [custom-points-icon-svg](examples-sdk-js-custom-points-icon-svg.md)
- [custom-style-layer](examples-sdk-js-custom-style-layer.md)
- [data-driven-lines](examples-sdk-js-data-driven-lines.md)
- [default-marker](examples-sdk-js-default-marker.md)
- [disable-rotation](examples-sdk-js-disable-rotation.md)
- [disable-scroll-zoom](examples-sdk-js-disable-scroll-zoom.md)
- [display-and-style-rich-text-labels](examples-sdk-js-display-and-style-rich-text-labels.md)
- [drag-a-marker](examples-sdk-js-drag-a-marker.md)
- [drag-a-point](examples-sdk-js-drag-a-point.md)
- [dynamic-hillshade](examples-sdk-js-dynamic-hillshade.md)
- [election-map-usa](examples-sdk-js-election-map-usa.md)
- [elevation-at](examples-sdk-js-elevation-at.md)
- [elevation-profile-control-customized](examples-sdk-js-elevation-profile-control-customized.md)
- [elevation-profile-control-gpx](examples-sdk-js-elevation-profile-control-gpx.md)
- [elevation-profile-control-marker](examples-sdk-js-elevation-profile-control-marker.md)
- [elevation-profile-control-simple](examples-sdk-js-elevation-profile-control-simple.md)
- [elevation-profile-control-zoomed-section](examples-sdk-js-elevation-profile-control-zoomed-section.md)
- [event-ready](examples-sdk-js-event-ready.md)
- [fallback-image](examples-sdk-js-fallback-image.md)
- [fill-extrusion](examples-sdk-js-fill-extrusion.md)
- [fill-pattern](examples-sdk-js-fill-pattern.md)
- [filter-markers-by-input](examples-sdk-js-filter-markers-by-input.md)
- [filter-markers](examples-sdk-js-filter-markers.md)
- [filter-within-layer](examples-sdk-js-filter-within-layer.md)
- [fitbounds](examples-sdk-js-fitbounds.md)
- [flyto-options](examples-sdk-js-flyto-options.md)
- [flyto](examples-sdk-js-flyto.md)
- [fullscreen](examples-sdk-js-fullscreen.md)
- [game-controls](examples-sdk-js-game-controls.md)
- [geocoder-component](examples-sdk-js-geocoder-component.md)
- [geocoding-adjusturl](examples-sdk-js-geocoding-adjusturl.md)
- [geocoding-filter-bbox](examples-sdk-js-geocoding-filter-bbox.md)
- [geocoding-filter-country](examples-sdk-js-geocoding-filter-country.md)
- [geocoding-filter-draw-bbox](examples-sdk-js-geocoding-filter-draw-bbox.md)
- [geocoding-filter-proximity](examples-sdk-js-geocoding-filter-proximity.md)
- [geocoding-filter-types](examples-sdk-js-geocoding-filter-types.md)
- [geocoding-language](examples-sdk-js-geocoding-language.md)
- [geocoding-reverse-json](examples-sdk-js-geocoding-reverse-json.md)
- [geocoding-reverse](examples-sdk-js-geocoding-reverse.md)
- [geocoding-vanilla-js](examples-sdk-js-geocoding-vanilla-js.md)
- [geocoding](examples-sdk-js-geocoding.md)
- [geojson-layer-in-stack](examples-sdk-js-geojson-layer-in-stack.md)
- [geojson-line](examples-sdk-js-geojson-line.md)
- [geojson-markers](examples-sdk-js-geojson-markers.md)
- [geojson-multigeometry](examples-sdk-js-geojson-multigeometry.md)
- [geojson-point](examples-sdk-js-geojson-point.md)
- [geojson-polygon](examples-sdk-js-geojson-polygon.md)
- [geolocate-control](examples-sdk-js-geolocate-control.md)
- [globe-3d-model-animated](examples-sdk-js-globe-3d-model-animated.md)
- [globe-3d-model](examples-sdk-js-globe-3d-model.md)
- [globe-bathymetry](examples-sdk-js-globe-bathymetry.md)
- [globe-control](examples-sdk-js-globe-control.md)
- [globe-marker-layout-weather](examples-sdk-js-globe-marker-layout-weather.md)
- [globe-marker-layout](examples-sdk-js-globe-marker-layout.md)
- [globe-projection-switch](examples-sdk-js-globe-projection-switch.md)
- [globe-projection](examples-sdk-js-globe-projection.md)
- [globe-terrain](examples-sdk-js-globe-terrain.md)
- [halo-custom](examples-sdk-js-halo-custom.md)
- [halo-simple](examples-sdk-js-halo-simple.md)
- [halo-space-night](examples-sdk-js-halo-space-night.md)
- [hash](examples-sdk-js-hash.md)
- [heatmap-animated](examples-sdk-js-heatmap-animated.md)
- [heatmap-layer](examples-sdk-js-heatmap-layer.md)
- [helper-heatmap-color-ramp](examples-sdk-js-helper-heatmap-color-ramp.md)
- [helper-heatmap-intensity](examples-sdk-js-helper-heatmap-intensity.md)
- [helper-heatmap-min-max-zoom](examples-sdk-js-helper-heatmap-min-max-zoom.md)
- [helper-heatmap-minimal](examples-sdk-js-helper-heatmap-minimal.md)
- [helper-heatmap-no-zoom-compensation](examples-sdk-js-helper-heatmap-no-zoom-compensation.md)
- [helper-heatmap-opacity](examples-sdk-js-helper-heatmap-opacity.md)
- [helper-heatmap-radius-weight-property](examples-sdk-js-helper-heatmap-radius-weight-property.md)
- [helper-heatmap-ramped-radius-property](examples-sdk-js-helper-heatmap-ramped-radius-property.md)
- [helper-heatmap-ramped-radius](examples-sdk-js-helper-heatmap-ramped-radius.md)
- [helper-heatmap-weight](examples-sdk-js-helper-heatmap-weight.md)
- [helper-point-cluster](examples-sdk-js-helper-point-cluster.md)
- [helper-point-label](examples-sdk-js-helper-point-label.md)
- [helper-point-min-max-radius](examples-sdk-js-helper-point-min-max-radius.md)
- [helper-point-minimal](examples-sdk-js-helper-point-minimal.md)
- [helper-point-no-zoom-compensation](examples-sdk-js-helper-point-no-zoom-compensation.md)
- [helper-point-outline](examples-sdk-js-helper-point-outline.md)
- [helper-point-property-style](examples-sdk-js-helper-point-property-style.md)
- [helper-point-ramped-property](examples-sdk-js-helper-point-ramped-property.md)
- [helper-point-ramped-radius](examples-sdk-js-helper-point-ramped-radius.md)
- [helper-polygon-minimal](examples-sdk-js-helper-polygon-minimal.md)
- [helper-polygon-pattern](examples-sdk-js-helper-polygon-pattern.md)
- [helper-polygon-ramped-style](examples-sdk-js-helper-polygon-ramped-style.md)
- [helper-polyline-blur](examples-sdk-js-helper-polyline-blur.md)
- [helper-polyline-dash-array](examples-sdk-js-helper-polyline-dash-array.md)
- [helper-polyline-gpx](examples-sdk-js-helper-polyline-gpx.md)
- [helper-polyline-kml](examples-sdk-js-helper-polyline-kml.md)
- [helper-polyline-minimal](examples-sdk-js-helper-polyline-minimal.md)
- [helper-polyline-ramped-style](examples-sdk-js-helper-polyline-ramped-style.md)
- [helper-polyline-simple](examples-sdk-js-helper-polyline-simple.md)
- [helper-screenshot-download](examples-sdk-js-helper-screenshot-download.md)
- [helper-screenshot-feedback](examples-sdk-js-helper-screenshot-feedback.md)
- [helper-screenshot-usersnap](examples-sdk-js-helper-screenshot-usersnap.md)
- [helper-screenshot-ybug](examples-sdk-js-helper-screenshot-ybug.md)
- [helper-screenshot](examples-sdk-js-helper-screenshot.md)
- [hillshade](examples-sdk-js-hillshade.md)
- [hover-styles](examples-sdk-js-hover-styles.md)
- [how-to-use](examples-sdk-js-how-to-use.md)
- [image-viewer-marker](examples-sdk-js-image-viewer-marker.md)
- [image-viewer](examples-sdk-js-image-viewer.md)
- [interactive-choropleth](examples-sdk-js-interactive-choropleth.md)
- [interactive-false](examples-sdk-js-interactive-false.md)
- [ip-center-map](examples-sdk-js-ip-center-map.md)
- [ip-cookie-bar](examples-sdk-js-ip-cookie-bar.md)
- [ip-country-map](examples-sdk-js-ip-country-map.md)
- [ip-disputed-borders](examples-sdk-js-ip-disputed-borders.md)
- [ip-map-language](examples-sdk-js-ip-map-language.md)
- [jump-to](examples-sdk-js-jump-to.md)
- [landmarks-interactions](examples-sdk-js-landmarks-interactions.md)
- [language-map](examples-sdk-js-language-map.md)
- [language-switch](examples-sdk-js-language-switch.md)
- [level-of-detail-control](examples-sdk-js-level-of-detail-control.md)
- [line-across-180th-meridian](examples-sdk-js-line-across-180th-meridian.md)
- [line-gradient](examples-sdk-js-line-gradient.md)
- [list-of-places](examples-sdk-js-list-of-places.md)
- [live-geojson](examples-sdk-js-live-geojson.md)
- [live-update-feature](examples-sdk-js-live-update-feature.md)
- [local-geojson-experimental](examples-sdk-js-local-geojson-experimental.md)
- [local-geojson](examples-sdk-js-local-geojson.md)
- [local-ideographs](examples-sdk-js-local-ideographs.md)
- [map-projections](examples-sdk-js-map-projections.md)
- [map-terrain](examples-sdk-js-map-terrain.md)
- [map-tiles](examples-sdk-js-map-tiles.md)
- [mapbox-gl-draw](examples-sdk-js-mapbox-gl-draw.md)
- [maptiler-animation](examples-sdk-js-maptiler-animation.md)
- [marker-altitude](examples-sdk-js-marker-altitude.md)
- [marker-animation-states](examples-sdk-js-marker-animation-states.md)
- [marker-collision-management](examples-sdk-js-marker-collision-management.md)
- [marker-custom-shapes](examples-sdk-js-marker-custom-shapes.md)
- [marker-layout-basic](examples-sdk-js-marker-layout-basic.md)
- [marker-layout-many](examples-sdk-js-marker-layout-many.md)
- [marker-layout-weather](examples-sdk-js-marker-layout-weather.md)
- [marker-lifecycle-animations](examples-sdk-js-marker-lifecycle-animations.md)
- [measure](examples-sdk-js-measure.md)
- [mobile-pwa](examples-sdk-js-mobile-pwa.md)
- [mouse-position](examples-sdk-js-mouse-position.md)
- [move-marker](examples-sdk-js-move-marker.md)
- [navigation](examples-sdk-js-navigation.md)
- [ocean-bathymetry](examples-sdk-js-ocean-bathymetry.md)
- [offset-vanishing-point-with-padding](examples-sdk-js-offset-vanishing-point-with-padding.md)
- [point-filtering](examples-sdk-js-point-filtering.md)
- [pois-info](examples-sdk-js-pois-info.md)
- [polygon-popup-on-click](examples-sdk-js-polygon-popup-on-click.md)
- [popup-on-click](examples-sdk-js-popup-on-click.md)
- [popup-on-hover](examples-sdk-js-popup-on-hover.md)
- [popup](examples-sdk-js-popup.md)
- [queryrenderedfeatures](examples-sdk-js-queryrenderedfeatures.md)
- [raster-layer](examples-sdk-js-raster-layer.md)
- [render-world-copies](examples-sdk-js-render-world-copies.md)
- [restrict-bounds](examples-sdk-js-restrict-bounds.md)
- [reverse-geocoding](examples-sdk-js-reverse-geocoding.md)
- [rich-text-format](examples-sdk-js-rich-text-format.md)
- [routing-control-button](examples-sdk-js-routing-control-button.md)
- [routing-control-configuration](examples-sdk-js-routing-control-configuration.md)
- [routing-control-custom-profiles](examples-sdk-js-routing-control-custom-profiles.md)
- [routing-control-custom-style](examples-sdk-js-routing-control-custom-style.md)
- [routing-control-dropdown](examples-sdk-js-routing-control-dropdown.md)
- [routing-control-error](examples-sdk-js-routing-control-error.md)
- [routing-control-events](examples-sdk-js-routing-control-events.md)
- [routing-control-in-element](examples-sdk-js-routing-control-in-element.md)
- [routing-control-in-map-corner](examples-sdk-js-routing-control-in-map-corner.md)
- [routing-control-language](examples-sdk-js-routing-control-language.md)
- [routing-control-number-input](examples-sdk-js-routing-control-number-input.md)
- [routing-control-sidebar-always-visible](examples-sdk-js-routing-control-sidebar-always-visible.md)
- [routing-control-sidebar-left](examples-sdk-js-routing-control-sidebar-left.md)
- [routing-control-simple](examples-sdk-js-routing-control-simple.md)
- [routing-control-skeleton](examples-sdk-js-routing-control-skeleton.md)
- [routing-control-standalone-router](examples-sdk-js-routing-control-standalone-router.md)
- [routing-control-toggle](examples-sdk-js-routing-control-toggle.md)
- [routing-control-with-geocoding](examples-sdk-js-routing-control-with-geocoding.md)
- [satellite-map](examples-sdk-js-satellite-map.md)
- [scroll-fly-to](examples-sdk-js-scroll-fly-to.md)
- [set-perspective](examples-sdk-js-set-perspective.md)
- [set-popup](examples-sdk-js-set-popup.md)
- [sky-fog-terrain](examples-sdk-js-sky-fog-terrain.md)
- [space-milkyway-halo](examples-sdk-js-space-milkyway-halo.md)
- [space-milkyway](examples-sdk-js-space-milkyway.md)
- [space-simple-color](examples-sdk-js-space-simple-color.md)
- [space-simple](examples-sdk-js-space-simple.md)
- [style-by-daytime](examples-sdk-js-style-by-daytime.md)
- [style-by-settings](examples-sdk-js-style-by-settings.md)
- [style-by-tunnel](examples-sdk-js-style-by-tunnel.md)
- [switch-from-mapbox](examples-sdk-js-switch-from-mapbox.md)
- [switch-from-maplibre](examples-sdk-js-switch-from-maplibre.md)
- [third-party](examples-sdk-js-third-party.md)
- [timeline-animation](examples-sdk-js-timeline-animation.md)
- [toggle-interaction-handlers](examples-sdk-js-toggle-interaction-handlers.md)
- [ts-get-started](examples-sdk-js-ts-get-started.md)
- [variable-label-placement](examples-sdk-js-variable-label-placement.md)
- [vector-source](examples-sdk-js-vector-source.md)
- [video-on-a-map](examples-sdk-js-video-on-a-map.md)
- [visualize-population-density](examples-sdk-js-visualize-population-density.md)
- [weather-custom-dataset-population-density](examples-sdk-js-weather-custom-dataset-population-density.md)
- [weather-custom-popup](examples-sdk-js-weather-custom-popup.md)
- [weather-layer-switcher](examples-sdk-js-weather-layer-switcher.md)
- [weather-plus-pressure-isolines-animated](examples-sdk-js-weather-plus-pressure-isolines-animated.md)
- [weather-plus-pressure-isolines-labels](examples-sdk-js-weather-plus-pressure-isolines-labels.md)
- [weather-plus-pressure-isolines](examples-sdk-js-weather-plus-pressure-isolines.md)
- [weather-plus-wind-arrow-animated](examples-sdk-js-weather-plus-wind-arrow-animated.md)
- [weather-plus-wind-arrow](examples-sdk-js-weather-plus-wind-arrow.md)
- [weather-precipitation](examples-sdk-js-weather-precipitation.md)
- [weather-pressure](examples-sdk-js-weather-pressure.md)
- [weather-radar-cloud](examples-sdk-js-weather-radar-cloud.md)
- [weather-radar](examples-sdk-js-weather-radar.md)
- [weather-temperature-color-ramp](examples-sdk-js-weather-temperature-color-ramp.md)
- [weather-temperature](examples-sdk-js-weather-temperature.md)
- [weather-wind-direction](examples-sdk-js-weather-wind-direction.md)
- [weather-wind-temperature](examples-sdk-js-weather-wind-temperature.md)
- [weather-wind](examples-sdk-js-weather-wind.md)
- [wms](examples-sdk-js-wms.md)
- [zoomto-linestring](examples-sdk-js-zoomto-linestring.md)

### React (`examples-react-*`), 10

- [maplibre-geocoding](examples-react-maplibre-geocoding.md)
- [maplibre-get-started](examples-react-maplibre-get-started.md)
- [sdk-3d-map](examples-react-sdk-3d-map.md)
- [sdk-geocoding-component](examples-react-sdk-geocoding-component.md)
- [sdk-geocoding-control](examples-react-sdk-geocoding-control.md)
- [sdk-geojson-points](examples-react-sdk-geojson-points.md)
- [sdk-get-started](examples-react-sdk-get-started.md)
- [sdk-heatmap](examples-react-sdk-heatmap.md)
- [sdk-material-ui](examples-react-sdk-material-ui.md)
- [sdk-popup-sidebar](examples-react-sdk-popup-sidebar.md)

### Vue.js (`examples-vuejs-*`), 2

- [maplibre-get-started](examples-vuejs-maplibre-get-started.md)
- [sdk-get-started](examples-vuejs-sdk-get-started.md)

### Svelte (`examples-svelte-*`), 4

- [maplibre-geocoding](examples-svelte-maplibre-geocoding.md)
- [maplibre-get-started](examples-svelte-maplibre-get-started.md)
- [sdk-geocoding](examples-svelte-sdk-geocoding.md)
- [sdk-get-started](examples-svelte-sdk-get-started.md)

### Angular (`examples-angular-*`), 2

- [maplibre-get-started](examples-angular-maplibre-get-started.md)
- [sdk-get-started](examples-angular-sdk-get-started.md)

### Leaflet (`examples-leaflet-*`), 28

- [choropleth-geojson](examples-leaflet-choropleth-geojson.md)
- [cluster](examples-leaflet-cluster.md)
- [custom-map](examples-leaflet-custom-map.md)
- [custom-marker](examples-leaflet-custom-marker.md)
- [default-marker](examples-leaflet-default-marker.md)
- [detect-retina](examples-leaflet-detect-retina.md)
- [geocoding-control](examples-leaflet-geocoding-control.md)
- [geojson-polygon](examples-leaflet-geojson-polygon.md)
- [geolocate-user](examples-leaflet-geolocate-user.md)
- [get-started](examples-leaflet-get-started.md)
- [helpers-heatmap](examples-leaflet-helpers-heatmap.md)
- [helpers-point](examples-leaflet-helpers-point.md)
- [helpers-polygon](examples-leaflet-helpers-polygon.md)
- [helpers-polyline](examples-leaflet-helpers-polyline.md)
- [how-to-use-leaflet](examples-leaflet-how-to-use-leaflet.md)
- [map-events](examples-leaflet-map-events.md)
- [map-language](examples-leaflet-map-language.md)
- [map-style](examples-leaflet-map-style.md)
- [map-with-pins](examples-leaflet-map-with-pins.md)
- [nextjs](examples-leaflet-nextjs.md)
- [npm-get-started](examples-leaflet-npm-get-started.md)
- [raster-layer](examples-leaflet-raster-layer.md)
- [raster-tiles-in-leaflet-js](examples-leaflet-raster-tiles-in-leaflet-js.md)
- [react](examples-leaflet-react.md)
- [ts-get-started](examples-leaflet-ts-get-started.md)
- [vector-tiles-in-leaflet-js](examples-leaflet-vector-tiles-in-leaflet-js.md)
- [vite-vanilla-js-default](examples-leaflet-vite-vanilla-js-default.md)
- [vite-vanilla-js-named](examples-leaflet-vite-vanilla-js-named.md)

### OpenLayers (`examples-openlayers-*`), 14

- [choropleth-geojson](examples-openlayers-choropleth-geojson.md)
- [custom-map](examples-openlayers-custom-map.md)
- [default-marker](examples-openlayers-default-marker.md)
- [geocoding-control](examples-openlayers-geocoding-control.md)
- [geojson-multigeometry](examples-openlayers-geojson-multigeometry.md)
- [geojson-points](examples-openlayers-geojson-points.md)
- [geojson-polygon](examples-openlayers-geojson-polygon.md)
- [get-started](examples-openlayers-get-started.md)
- [how-to-use-openlayers](examples-openlayers-how-to-use-openlayers.md)
- [raster-layer](examples-openlayers-raster-layer.md)
- [raster-tiles-in-openlayers](examples-openlayers-raster-tiles-in-openlayers.md)
- [vector-tiles-in-openlayers](examples-openlayers-vector-tiles-in-openlayers.md)
- [vector-tiles-with-polygon-from-geojson](examples-openlayers-vector-tiles-with-polygon-from-geojson.md)
- [wmts](examples-openlayers-wmts.md)

### CesiumJS (`examples-cesium-*`), 1

- [how-to-use-cesium](examples-cesium-how-to-use-cesium.md)

### deck.gl (`examples-deck-*`), 6

- [gl-add-deck-gl-layer-rest-api](examples-deck-gl-add-deck-gl-layer-rest-api.md)
- [gl-geojson](examples-deck-gl-geojson.md)
- [gl-interleaved](examples-deck-gl-interleaved.md)
- [gl-mvt-extrude](examples-deck-gl-mvt-extrude.md)
- [gl-mvt-tooltip](examples-deck-gl-mvt-tooltip.md)
- [gl-toogle-deck-gl-layer](examples-deck-gl-toogle-deck-gl-layer.md)

### iOS (Swift) (`examples-ios-*`), 19

- [3d-terrain](examples-ios-3d-terrain.md)
- [add-data](examples-ios-add-data.md)
- [build-mac-app](examples-ios-build-mac-app.md)
- [cluster](examples-ios-cluster.md)
- [controls](examples-ios-controls.md)
- [custom-annotations](examples-ios-custom-annotations.md)
- [custom-style](examples-ios-custom-style.md)
- [fly-to](examples-ios-fly-to.md)
- [get-started](examples-ios-get-started.md)
- [globe](examples-ios-globe.md)
- [heatmap-helper](examples-ios-heatmap-helper.md)
- [point-helper-cluster](examples-ios-point-helper-cluster.md)
- [point-helper](examples-ios-point-helper.md)
- [polygon-helper](examples-ios-polygon-helper.md)
- [polyline-helper](examples-ios-polyline-helper.md)
- [satellite](examples-ios-satellite.md)
- [sources-layers](examples-ios-sources-layers.md)
- [switch-from-mapbox](examples-ios-switch-from-mapbox.md)
- [switch-from-maplibre](examples-ios-switch-from-maplibre.md)

### Android (Kotlin) (`examples-android-*`), 16

- [3d-terrain](examples-android-3d-terrain.md)
- [add-data](examples-android-add-data.md)
- [cluster](examples-android-cluster.md)
- [controls](examples-android-controls.md)
- [custom-annotations](examples-android-custom-annotations.md)
- [fly-to](examples-android-fly-to.md)
- [get-started](examples-android-get-started.md)
- [globe](examples-android-globe.md)
- [heatmap-helper](examples-android-heatmap-helper.md)
- [point-helper-cluster](examples-android-point-helper-cluster.md)
- [point-helper](examples-android-point-helper.md)
- [polygon-helper](examples-android-polygon-helper.md)
- [polyline-helper](examples-android-polyline-helper.md)
- [satellite](examples-android-satellite.md)
- [switch-from-mapbox](examples-android-switch-from-mapbox.md)
- [switch-from-maplibre](examples-android-switch-from-maplibre.md)

<!-- END AUTO-CATALOG -->
