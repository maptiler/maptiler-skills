# MapTiler Agent Skill — Reference Catalog (1:1 MCP-Synced Offline Fallback)

> [!IMPORTANT]
> **MCP-First Policy:** These files form the **1:1 MCP-synced offline fallback catalog**. When the live `maptiler-docs` MCP server (`https://docs.maptiler.com/mcp`) is available, query `get_best_practices`, `get_schema`, `get_api_spec`, `search_docs`, or `read_page` first. Read files here only when MCP is unavailable, offline, or fails. Load individual files on demand.

---

## Fast Search & Directory Routing

| Topic Area | Location / Prefix | Contents |
| :--- | :--- | :--- |
| **Runnable Examples (Tier 3)** | **[../examples/INDEX.md](../examples/INDEX.md)** | 28 curated flagship recipes + 388 platform examples (`examples-sdk-js-*`, `examples-deck-gl-*`, `examples-react-*`, `examples-ios-*`, `examples-android-*`) |
| **Pinned Versions & Styles** | **[versions.md](versions.md)** · **[styles-catalog.md](styles-catalog.md)** | Authoritative SDK/CDN versions (`@maptiler/sdk v5.0.0`), official styles catalog, and legacy `v2` -> Planet `v4` mapping |
| **Anti-Patterns & MCP Guides** | **[patterns-gotchas.md](patterns-gotchas.md)** · **[mcp-core-rules.md](mcp-core-rules.md)** · **[mcp-gotchas.md](mcp-gotchas.md)** | Empirical negative constraints, marker DOM wrapper, 0px CSS fix, `isStyleLoaded`, OMT -> Planet v4 migration |
| **Platform Quickstarts** | **[platform-guides.md](platform-guides.md)** · **[mcp-framework-lifecycle.md](mcp-framework-lifecycle.md)** | React/Vue/Svelte/Angular lifecycle, CDN ESM vs UMD, Swift/Kotlin quickstarts, Cloud API & Ecosystem matrix |
| **Web SDK JS & Modules** | `sdk-js-*`, `client-js*`, `upload-js*`, `geosplats-sdk*` | Core `Map` v5 API, controls, helpers, Weather/3D/AR/Elevation/MarkerLayout/Geocoding modules, GeoSplats, Client/Upload JS |
| **Web Frameworks & Engines** | `web-libraries-*` | React, Vue, Svelte, Angular, Leaflet, OpenLayers, CesiumJS, deck.gl integration specs |
| **Mobile & 3D Game Engines** | `mobile-sdks-*`, `unity.md`, `unreal.md`, `vite.md` | iOS (Swift), Android (Kotlin/Java), Flutter, React Native, Unity, Unreal, Vite guides and API reference |
| **Cloud REST, Admin & OpenAPI** | `cloud-api-*`, `cloud-admin-api-*`, `openapi-*` | Geocoding, routing, elevation, weather, static maps, coordinates, tiles, data, other/OGC, ingest, analytics, keys |
| **Vector & Raster Schemas** | `map-resources-*`, `omt-planet-v4-migration.md` | 20 vector schemas (`planet-v4`, `countries`, `buildings`, regional), 8 raster/DEM schemas, 12 GL Style Spec chapters |
| **On-Premise Infrastructure** | `on-prem-*`, `openapi-server-*` | MapTiler Server setup, REST & Admin APIs (`openapi-server-*`), hosting, virtual tilesets, styling, MapTiler Engine CLI |
| **Developer & Index Guides** | `guides-*`, `updates-*`, `llms-index.md` | EU endpoint, GraphQL API, credentials, coordinate/geocoding/elevation API guides, release updates & full `llms-index` |

---

## Topic Router by Docs Area

Entry pages for every docs.maptiler.com area (moved here from SKILL.md, which keeps a short version). Columns: docs area · entry pages in `references/` · search prefixes and examples.

| Docs Area | Tier-2 Reference Entry | Tier-3 Examples / Search Prefix |
| :--- | :--- | :--- |
| **Pinned Versions, v4 Styles & Gotchas** | [versions](versions.md), [styles](styles-catalog.md), [gotchas](patterns-gotchas.md), [deprecated](updates-deprecated.md) | Replace every `site.*` template variable |
| **SDK JS Core (v5)** | [map](sdk-js-map.md), [controls](sdk-js-controls.md), [helpers](sdk-js-helpers.md), [config](sdk-js-config.md), [API client](sdk-js-api-client.md); layers, sources, color ramp, animation: `sdk-js-*` | `examples-sdk-js-*` |
| **Markers, Popups & v4→v5 Migration** | [markers](sdk-js-markers-popups.md), [v4→v5](sdk-js-v4-to-v5-migration-guide.md) | `examples-sdk-js-marker-*` |
| **Map Language & Worldview** | [languages](sdk-js-languages.md), [worldview](guides-map-design-worldview.md) (language, units, borders) | `examples-sdk-js-language-*`, `examples-sdk-js-ip-*` |
| **SDK Modules** | [3D objects](sdk-js-module-3d.md), [AR](sdk-js-module-ar.md), [elevation profile](sdk-js-module-elevation-profile.md), [geocoding control](sdk-js-module-geocoding.md), [marker layout](sdk-js-module-marker-layout.md), [weather](sdk-js-module-weather.md) | `sdk-js-module-*`, `sdk-js-modules-*-examples-index.md` |
| **GeoSplats (WebGPU 3D scenes)** | [SDK](geosplats-sdk.md), [guides](guides-geosplats.md) | [examples](geosplats-sdk-examples-index.md), `guides-geosplats-*` |
| **Web Frameworks & Bundlers** | [platform-guides](platform-guides.md), [React](web-libraries-react.md), [Vite](vite.md), [PWA](../examples/examples-sdk-js-mobile-pwa.md); Vue/Svelte/Angular: `web-libraries-*` | `examples-react-*`, `examples-vuejs-*`, `examples-svelte-*`, `examples-angular-*` |
| **3rd-Party Engines** | [Leaflet](web-libraries-leaflet.md), [OpenLayers](web-libraries-openlayers.md), [MapLibre](maplibre.md), [Unity](unity.md), [Unreal](unreal.md); deck.gl/Cesium: `web-libraries-*` | `examples-leaflet-*`, `examples-openlayers-*`, `examples-cesium-*` |
| **Mobile SDKs** | [iOS](mobile-sdks-ios.md), [Android](mobile-sdks-android.md), [Flutter](mobile-sdks-flutter.md), [React Native](mobile-sdks-react-native.md), weather modules ([iOS](mobile-sdk-ios-modules-weather.md), [Android](mobile-sdk-android-modules-weather.md)) | `examples-ios-*`, `examples-android-*`, `mobile-sdks-*` |
| **Cloud REST APIs** | [index](cloud-api-index.md); maps, static-maps, tiles, data, images, geocoding, routing, geolocation, coordinates, elevation, weather, other: `cloud-api-<name>.md` | `cloud-api-*`, `openapi-cloud-api.md` |
| **Location Services Guides** | [overview](guides-developer-location-services.md) (geocoding search & batch, IP geolocation, elevation, coordinates) | `guides-developer-location-services-*` |
| **API Clients (Client JS, Upload JS)** | [client-js](client-js.md), [upload-js](upload-js.md) | SDK re-exports Client JS: `maptilersdk.geocoding / routing / geolocation / coordinates / data / staticMaps / elevation` |
| **Service APIs, Credentials & Billing** | [service API](cloud-admin-api-index.md) (ingest, tilesets, georeference, keys, analytics), [credentials](guides-developer-credentials.md), [sessions vs requests](guides-account-sessions-vs-requests.md), [GraphQL](guides-developer-api-graphql-api.md) | `cloud-admin-api-*`, `guides-developer-credentials-*`, `guides-account-*` |
| **EU Data Residency (`api.maptiler.eu`)** | [EU endpoint guide](guides-developer-api-eu-based-api-endpoint.md) | SDK / Client JS: `config.useEuEndpoints = true`; raw URLs: swap `api.maptiler.com` → `api.maptiler.eu` |
| **Use a Map without Code** | [using a map](guides-using-map.md) (link, iframe, ATAK), [desktop GIS](guides-maps-apis-maps-platform-how-to-load-maps-to-desktop-gis.md), [Tableau](guides-maps-apis-maps-platform-how-to-add-maps-to-tableau.md), [GEOlayers video](guides-using-map-geolayers.md) | `guides-using-map-*`, `guides-maps-apis-*` |
| **Map Design (Map Designer)** | [overview](guides-map-design.md), [editor](guides-map-design-editor.md), [icons](guides-map-design-icons.md), [attribution](guides-map-design-attribution-add-attribution.md); terrain, highlighting, tutorials: `guides-map-design-*` | `guides-map-design-*` |
| **Add Your Data** | [overview](guides-adding-data.md), [formats & limits](guides-adding-data-upload-formats-and-limits.md), [weather data](guides-adding-data-weather-data.md), [georeferencer](guides-georeferencer.md), [data editor](guides-vector-data-editor.md) | `guides-adding-data-*`, `guides-vector-data-editor-*`, `guides-georeferencer-*` |
| **Schemas, Data & Style Spec** | [datasets](guides-how-maps-work-maptiler-datasets.md), [planet-v4](map-resources-schemas-planet-v4.md), [OMT migration](omt-planet-v4-migration.md), [style spec](map-resources-specifications-overview.md), [DDS](complex-dds-expressions-guide.md), [tilestats](guides-map-reference-tilestats.md), [raster tile sizes](guides-map-reference-raster-tile-sizes.md) | `map-resources-schemas-*`, `map-resources-specifications-*` |
| **How Maps Work** | [overview](guides-how-maps-work.md), [map transformations](guides-georeferencer-map-transformations.md) | `map-resources-how-maps-work-*` |
| **MapTiler Server (on-prem)** | [overview](guides-on-prem-server.md) (install: Docker, K8s, RPi), [getting started](on-prem-server-getting-started.md), [API](openapi-server-api.md) | `on-prem-server-*`, `guides-on-prem-*`, `openapi-server-*` |
| **MapTiler Engine** | [overview](guides-on-prem-engine.md), [CLI](on-prem-engine-getting-started-cli.md) | `on-prem-engine-*`, `guides-map-tiling-*` |
| **AI-Assisted Development** | [MCP server](guides-developer-ai-mcp.md), [core rules](mcp-core-rules.md), [gotchas](mcp-gotchas.md) | `maptiler-docs` MCP tools first (§ 1) |

---

## 1. Core Architecture, Guardrails, MCP Guides & Pinned Versions
* **[patterns-gotchas.md](patterns-gotchas.md)** — Critical runtime anti-patterns, negative constraints table, framework/mobile/CLI traps, and API key hygiene.
* **[versions.md](versions.md)** · **[styles-catalog.md](styles-catalog.md)** — Authoritative pinned releases for all MapTiler SDKs, plugins, third-party engines, and Planet v4 style catalog.
* **[platform-guides.md](platform-guides.md)** · **[mcp-core-rules.md](mcp-core-rules.md)** · **[mcp-gotchas.md](mcp-gotchas.md)** · **[mcp-framework-lifecycle.md](mcp-framework-lifecycle.md)** — Core MCP skill rules, gotchas, SPA lifecycles, and starter templates.
* **[complex-dds-expressions-guide.md](complex-dds-expressions-guide.md)** — Composable MapLibre data-driven styling (`interpolate`, `step`, `match`, `case`) patterns.

---

## 2. Web — MapTiler SDK JS v5, Modules & Framework Integrations
* **Core SDK:** [sdk-js-index.md](sdk-js-index.md) · [sdk-js-api.md](sdk-js-api.md) · [sdk-js-api-reference.md](sdk-js-api-reference.md) · [sdk-js-v4-to-v5-migration-guide.md](sdk-js-v4-to-v5-migration-guide.md) · [sdk-js-map.md](sdk-js-map.md) · [sdk-js-map-styles.md](sdk-js-map-styles.md) · [sdk-js-controls.md](sdk-js-controls.md) · [sdk-js-helpers.md](sdk-js-helpers.md)
* **SDK Subsystems & Utilities:** [sdk-js-layers.md](sdk-js-layers.md) · [sdk-js-sources.md](sdk-js-sources.md) · [sdk-js-markers-popups.md](sdk-js-markers-popups.md) · [sdk-js-languages.md](sdk-js-languages.md) · [sdk-js-animation.md](sdk-js-animation.md) · [sdk-js-color-ramp.md](sdk-js-color-ramp.md) · [sdk-js-config.md](sdk-js-config.md) · [sdk-js-coordinates.md](sdk-js-coordinates.md) · [sdk-js-api-client.md](sdk-js-api-client.md) · [sdk-js-image-viewer.md](sdk-js-image-viewer.md) · [sdk-js-examples-index.md](sdk-js-examples-index.md)
* **SDK Companion Modules:** [sdk-js-module-geocoding-overview.md](sdk-js-module-geocoding-overview.md) · [sdk-js-module-geocoding.md](sdk-js-module-geocoding.md) · [sdk-js-module-geocoding-migration.md](sdk-js-module-geocoding-migration.md) · [sdk-js-module-weather.md](sdk-js-module-weather.md) · [sdk-js-module-3d.md](sdk-js-module-3d.md) · [sdk-js-module-elevation-profile.md](sdk-js-module-elevation-profile.md) · [sdk-js-module-marker-layout.md](sdk-js-module-marker-layout.md) · [sdk-js-module-ar.md](sdk-js-module-ar.md)
* **Standalone JS SDKs:** [geosplats-sdk.md](geosplats-sdk.md) · [sdk-js-geosplats.md](sdk-js-geosplats.md) · [client-js.md](client-js.md) · [client-js-api.md](client-js-api.md) · [upload-js.md](upload-js.md) · [upload-js-api.md](upload-js-api.md)
* **Web Frameworks & Bundlers:** [web-libraries-react.md](web-libraries-react.md) · [web-libraries-vue.md](web-libraries-vue.md) · [web-libraries-svelte.md](web-libraries-svelte.md) · [web-libraries-angular.md](web-libraries-angular.md) · [vite.md](vite.md)
* **Web Mapping Engines:** [web-libraries-leaflet.md](web-libraries-leaflet.md) · [web-libraries-openlayers.md](web-libraries-openlayers.md) · [web-libraries-cesium.md](web-libraries-cesium.md) · [web-libraries-deck-gl.md](web-libraries-deck-gl.md)

---

## 3. Cloud REST, Admin & OpenAPI 3.1 Specifications
* **API Overviews & OpenAPI Specs:** [apis-summary.md](apis-summary.md) · [openapi-cloud-api.md](openapi-cloud-api.md) · [openapi-cloud-admin-api.md](openapi-cloud-admin-api.md) · [openapi-server-api.md](openapi-server-api.md) · [openapi-server-admin-api.md](openapi-server-admin-api.md)
* **Core Cloud REST APIs:** [cloud-api-index.md](cloud-api-index.md) · [cloud-api-authentication.md](cloud-api-authentication.md) · [cloud-api-geocoding.md](cloud-api-geocoding.md) · [cloud-api-routing.md](cloud-api-routing.md) · [cloud-api-geolocation.md](cloud-api-geolocation.md) · [cloud-api-elevation.md](cloud-api-elevation.md) · [cloud-api-weather.md](cloud-api-weather.md) · [cloud-api-static-maps.md](cloud-api-static-maps.md) · [cloud-api-coordinates.md](cloud-api-coordinates.md)
* **Maps, Data & Other (Sprites / Fonts / OGC):** [cloud-api-maps.md](cloud-api-maps.md) · [cloud-api-tiles.md](cloud-api-tiles.md) · [cloud-api-data.md](cloud-api-data.md) · [cloud-api-images.md](cloud-api-images.md) · [cloud-api-other.md](cloud-api-other.md)
* **Cloud Admin / Service API:** [cloud-admin-api-index.md](cloud-admin-api-index.md) · [cloud-admin-api-tilesets.md](cloud-admin-api-tilesets.md) · [cloud-admin-api-tileset-ingest.md](cloud-admin-api-tileset-ingest.md) · [cloud-admin-api-auto-georeference.md](cloud-admin-api-auto-georeference.md) · [cloud-admin-api-api-keys.md](cloud-admin-api-api-keys.md) · [cloud-admin-api-analytics.md](cloud-admin-api-analytics.md)

---

## 4. Native Mobile SDKs & 3D Game Engines
* **iOS (Swift):** [mobile-sdks-ios.md](mobile-sdks-ios.md) · [mobile-sdks-ios-api-root.md](mobile-sdks-ios-api-root.md) · [mobile-sdks-ios-api-classes.md](mobile-sdks-ios-api-classes.md) · [mobile-sdks-ios-api-structs.md](mobile-sdks-ios-api-structs.md)
* **Android (Kotlin):** [mobile-sdks-android.md](mobile-sdks-android.md) · [mobile-sdks-android-api-root.md](mobile-sdks-android-api-root.md) · [mobile-sdks-android-api-com-maptiler-maptilersdk-map.md](mobile-sdks-android-api-com-maptiler-maptilersdk-map.md)
* **Cross-Platform & Engines:** [mobile-sdks-flutter.md](mobile-sdks-flutter.md) · [mobile-sdks-react-native.md](mobile-sdks-react-native.md) · [unity.md](unity.md) · [unreal.md](unreal.md)

---

## 5. Vector & Raster Tileset Schemas & GL Style Specifications
* **Schema Overview & Migration:** [map-resources-schemas-summary.md](map-resources-schemas-summary.md) · [omt-planet-v4-migration.md](omt-planet-v4-migration.md)
* **Global Vector Tile Schemas:** [map-resources-schemas-planet-v4.md](map-resources-schemas-planet-v4.md) · [map-resources-schemas-countries.md](map-resources-schemas-countries.md) · [map-resources-schemas-buildings.md](map-resources-schemas-buildings.md) · [map-resources-schemas-contours.md](map-resources-schemas-contours.md) · [map-resources-schemas-outdoor.md](map-resources-schemas-outdoor.md) · [map-resources-schemas-ocean.md](map-resources-schemas-ocean.md) · [map-resources-schemas-landcover.md](map-resources-schemas-landcover.md) · [map-resources-schemas-landform.md](map-resources-schemas-landform.md) · [map-resources-schemas-land.md](map-resources-schemas-land.md) · [map-resources-schemas-grid.md](map-resources-schemas-grid.md) · [map-resources-schemas-cadastre.md](map-resources-schemas-cadastre.md) · [map-resources-schemas-omt-planet.md](map-resources-schemas-omt-planet.md) · [map-resources-schemas-planet-v3.md](map-resources-schemas-planet-v3.md) · [map-resources-schemas-planet-lite.md](map-resources-schemas-planet-lite.md)
* **Regional Vector Schemas:** [map-resources-schemas-ch-swisstopo-lbm.md](map-resources-schemas-ch-swisstopo-lbm.md) · [map-resources-schemas-fr-cadastre.md](map-resources-schemas-fr-cadastre.md) · [map-resources-schemas-jp-gsi.md](map-resources-schemas-jp-gsi.md) · [map-resources-schemas-jp-gsi-building.md](map-resources-schemas-jp-gsi-building.md) · [map-resources-schemas-nl-cartiqo.md](map-resources-schemas-nl-cartiqo.md) · [map-resources-schemas-uk-openzoomstack.md](map-resources-schemas-uk-openzoomstack.md)
* **Raster / DEM / Mesh Schemas:** [map-resources-schemas-raster-satellite.md](map-resources-schemas-raster-satellite.md) · [map-resources-schemas-raster-satellite-night.md](map-resources-schemas-raster-satellite-night.md) · [map-resources-schemas-raster-terrain-rgb.md](map-resources-schemas-raster-terrain-rgb.md) · [map-resources-schemas-raster-terrain-3d.md](map-resources-schemas-raster-terrain-3d.md) · [map-resources-schemas-raster-ocean-rgb.md](map-resources-schemas-raster-ocean-rgb.md) · [map-resources-schemas-raster-hand-drawn-hillshading.md](map-resources-schemas-raster-hand-drawn-hillshading.md) · [map-resources-schemas-raster-land-gradient.md](map-resources-schemas-raster-land-gradient.md) · [map-resources-schemas-raster-weather.md](map-resources-schemas-raster-weather.md)
* **MapLibre / MapTiler GL Style Spec (12 Chapters):** [map-resources-specifications-overview.md](map-resources-specifications-overview.md) · [map-resources-specifications-root.md](map-resources-specifications-root.md) · [map-resources-specifications-sources.md](map-resources-specifications-sources.md) · [map-resources-specifications-layers.md](map-resources-specifications-layers.md) · [map-resources-specifications-expressions.md](map-resources-specifications-expressions.md) · [map-resources-specifications-sky.md](map-resources-specifications-sky.md) · [map-resources-specifications-projection.md](map-resources-specifications-projection.md) · [map-resources-specifications-light.md](map-resources-specifications-light.md) · [map-resources-specifications-glyphs.md](map-resources-specifications-glyphs.md) · [map-resources-specifications-sprite.md](map-resources-specifications-sprite.md) · [map-resources-specifications-transition.md](map-resources-specifications-transition.md) · [map-resources-specifications-types.md](map-resources-specifications-types.md)

---

## 6. On-Premise Infrastructure & Developer Guides
* **MapTiler Server:** [on-prem-server-getting-started.md](on-prem-server-getting-started.md) · [on-prem-server-hosting-data.md](on-prem-server-hosting-data.md) · [on-prem-server-virtual-tilesets.md](on-prem-server-virtual-tilesets.md) · [on-prem-server-map-styling.md](on-prem-server-map-styling.md) · [on-prem-server-geocoding.md](on-prem-server-geocoding.md) · [on-prem-server-api-index.md](on-prem-server-api-index.md) · [on-prem-server-admin-api-index.md](on-prem-server-admin-api-index.md)
* **MapTiler Engine CLI:** [on-prem-engine-getting-started-cli.md](on-prem-engine-getting-started-cli.md) · [on-prem-engine-getting-started-desktop.md](on-prem-engine-getting-started-desktop.md) · [on-prem-engine-input-options.md](on-prem-engine-input-options.md) · [on-prem-engine-output-options.md](on-prem-engine-output-options.md) · [on-prem-engine-output-formats.md](on-prem-engine-output-formats.md) · [on-prem-engine-advanced-options.md](on-prem-engine-advanced-options.md)
* **Developer Architecture & Catalog Index:** [guides-developer.md](guides-developer.md) · [guides-developer-api-eu-based-api-endpoint.md](guides-developer-api-eu-based-api-endpoint.md) · [guides-developer-api-graphql-api.md](guides-developer-api-graphql-api.md) · [guides-developer-ai-mcp.md](guides-developer-ai-mcp.md) · [updates-deprecated.md](updates-deprecated.md) · [llms-index.md](llms-index.md)

---

> For copy-pasteable HTML/JS/framework implementations, see **[../examples/INDEX.md](../examples/INDEX.md)**.

---

<!-- BEGIN AUTO-CATALOG (generated by .github/scripts/build_indexes.py; do not edit by hand) -->

## Full reference catalog (393 files)

Every file in this folder, one per line, grouped by family. Link text drops the family prefix shown in the heading.

### Curated & standalone, 27

- [angular-examples-index](angular-examples-index.md)
- [api-clients](api-clients.md)
- [apis-summary](apis-summary.md)
- [cesium](cesium.md)
- [complex-dds-expressions-guide](complex-dds-expressions-guide.md)
- [deck-gl-examples-index](deck-gl-examples-index.md)
- [deck-gl](deck-gl.md)
- [flutter](flutter.md)
- [leaflet-examples-index](leaflet-examples-index.md)
- [leaflet](leaflet.md)
- [llms-index](llms-index.md)
- [maplibre-examples-index](maplibre-examples-index.md)
- [maplibre](maplibre.md)
- [omt-planet-v4-migration](omt-planet-v4-migration.md)
- [openlayers-examples-index](openlayers-examples-index.md)
- [openlayers](openlayers.md)
- [patterns-gotchas](patterns-gotchas.md)
- [platform-guides](platform-guides.md)
- [react-examples-index](react-examples-index.md)
- [schema-planet](schema-planet.md)
- [styles-catalog](styles-catalog.md)
- [svelte-examples-index](svelte-examples-index.md)
- [unity](unity.md)
- [unreal](unreal.md)
- [versions](versions.md)
- [vite](vite.md)
- [vuejs-examples-index](vuejs-examples-index.md)

### SDK JS companion modules (geocoding, weather, 3D, AR, elevation, marker layout) (`sdk-js-module-*`), 32

- [3d-api](sdk-js-module-3d-api.md)
- [3d-migration-v4-to-v5](sdk-js-module-3d-migration-v4-to-v5.md)
- [3d](sdk-js-module-3d.md)
- [ar-api](sdk-js-module-ar-api.md)
- [ar](sdk-js-module-ar.md)
- [elevation-profile-api](sdk-js-module-elevation-profile-api.md)
- [elevation-profile](sdk-js-module-elevation-profile.md)
- [geocoding-api-api-reference](sdk-js-module-geocoding-api-api-reference.md)
- [geocoding-api-migration-v3-to-v4](sdk-js-module-geocoding-api-migration-v3-to-v4.md)
- [geocoding-migration](sdk-js-module-geocoding-migration.md)
- [geocoding-overview](sdk-js-module-geocoding-overview.md)
- [geocoding](sdk-js-module-geocoding.md)
- [index](sdk-js-module-index.md)
- [marker-layout-api](sdk-js-module-marker-layout-api.md)
- [marker-layout](sdk-js-module-marker-layout.md)
- [routing-api](sdk-js-module-routing-api.md)
- [routing](sdk-js-module-routing.md)
- [weather-api-arrow](sdk-js-module-weather-api-arrow.md)
- [weather-api-color-ramp](sdk-js-module-weather-api-color-ramp.md)
- [weather-api-coloring-fragments](sdk-js-module-weather-api-coloring-fragments.md)
- [weather-api-intensity](sdk-js-module-weather-api-intensity.md)
- [weather-api-isolines](sdk-js-module-weather-api-isolines.md)
- [weather-api-particles](sdk-js-module-weather-api-particles.md)
- [weather-api-precipitation](sdk-js-module-weather-api-precipitation.md)
- [weather-api-pressure-isolines](sdk-js-module-weather-api-pressure-isolines.md)
- [weather-api-pressure](sdk-js-module-weather-api-pressure.md)
- [weather-api-radar](sdk-js-module-weather-api-radar.md)
- [weather-api-reference](sdk-js-module-weather-api-reference.md)
- [weather-api-temperature](sdk-js-module-weather-api-temperature.md)
- [weather-api-wind-arrow](sdk-js-module-weather-api-wind-arrow.md)
- [weather-api-wind](sdk-js-module-weather-api-wind.md)
- [weather](sdk-js-module-weather.md)

### SDK JS core (`sdk-js-*`), 28

- [animation](sdk-js-animation.md)
- [api-client](sdk-js-api-client.md)
- [api-reference](sdk-js-api-reference.md)
- [api](sdk-js-api.md)
- [color-ramp](sdk-js-color-ramp.md)
- [config](sdk-js-config.md)
- [controls](sdk-js-controls.md)
- [coordinates](sdk-js-coordinates.md)
- [examples-index](sdk-js-examples-index.md)
- [geosplats](sdk-js-geosplats.md)
- [helpers](sdk-js-helpers.md)
- [image-viewer](sdk-js-image-viewer.md)
- [index-overview](sdk-js-index-overview.md)
- [index](sdk-js-index.md)
- [languages](sdk-js-languages.md)
- [layers](sdk-js-layers.md)
- [map-styles](sdk-js-map-styles.md)
- [map](sdk-js-map.md)
- [markers-popups](sdk-js-markers-popups.md)
- [modules-3d-examples-index](sdk-js-modules-3d-examples-index.md)
- [modules-ar-examples-index](sdk-js-modules-ar-examples-index.md)
- [modules-elevation-profile-examples-index](sdk-js-modules-elevation-profile-examples-index.md)
- [modules-geocoding-examples-index](sdk-js-modules-geocoding-examples-index.md)
- [modules-marker-layout-examples-index](sdk-js-modules-marker-layout-examples-index.md)
- [modules-routing-examples-index](sdk-js-modules-routing-examples-index.md)
- [modules-weather-examples-index](sdk-js-modules-weather-examples-index.md)
- [sources](sdk-js-sources.md)
- [v4-to-v5-migration-guide](sdk-js-v4-to-v5-migration-guide.md)

### Client JS (`client-js-*`), 2

- [api](client-js-api.md)
- [client-js](client-js.md)

### Upload JS (`upload-js-*`), 2

- [api](upload-js-api.md)
- [upload-js](upload-js.md)

### GeoSplats SDK (`geosplats-*`), 2

- [sdk-examples-index](geosplats-sdk-examples-index.md)
- [sdk](geosplats-sdk.md)

### Web frameworks & engines (`web-libraries-*`), 8

- [angular](web-libraries-angular.md)
- [cesium](web-libraries-cesium.md)
- [deck-gl](web-libraries-deck-gl.md)
- [leaflet](web-libraries-leaflet.md)
- [openlayers](web-libraries-openlayers.md)
- [react](web-libraries-react.md)
- [svelte](web-libraries-svelte.md)
- [vue](web-libraries-vue.md)

### Mobile: iOS (Swift) (`mobile-sdks-ios-*`), 8

- [api-actors](mobile-sdks-ios-api-actors.md)
- [api-classes](mobile-sdks-ios-api-classes.md)
- [api-enums](mobile-sdks-ios-api-enums.md)
- [api-extensions](mobile-sdks-ios-api-extensions.md)
- [api-protocols](mobile-sdks-ios-api-protocols.md)
- [api-root](mobile-sdks-ios-api-root.md)
- [api-structs](mobile-sdks-ios-api-structs.md)
- [mobile-sdks-ios](mobile-sdks-ios.md)

### Mobile: Android (Kotlin) (`mobile-sdks-android-*`), 31

- [api-com-maptiler-maptilersdk-annotations](mobile-sdks-android-api-com-maptiler-maptilersdk-annotations.md)
- [api-com-maptiler-maptilersdk-bridge](mobile-sdks-android-api-com-maptiler-maptilersdk-bridge.md)
- [api-com-maptiler-maptilersdk-colorramp](mobile-sdks-android-api-com-maptiler-maptilersdk-colorramp.md)
- [api-com-maptiler-maptilersdk-events](mobile-sdks-android-api-com-maptiler-maptilersdk-events.md)
- [api-com-maptiler-maptilersdk-helpers](mobile-sdks-android-api-com-maptiler-maptilersdk-helpers.md)
- [api-com-maptiler-maptilersdk-location](mobile-sdks-android-api-com-maptiler-maptilersdk-location.md)
- [api-com-maptiler-maptilersdk-logging](mobile-sdks-android-api-com-maptiler-maptilersdk-logging.md)
- [api-com-maptiler-maptilersdk-map-gestures](mobile-sdks-android-api-com-maptiler-maptilersdk-map-gestures.md)
- [api-com-maptiler-maptilersdk-map-options](mobile-sdks-android-api-com-maptiler-maptilersdk-map-options.md)
- [api-com-maptiler-maptilersdk-map-style-dsl](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-dsl.md)
- [api-com-maptiler-maptilersdk-map-style-image](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-image.md)
- [api-com-maptiler-maptilersdk-map-style-layer-background](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-background.md)
- [api-com-maptiler-maptilersdk-map-style-layer-circle](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-circle.md)
- [api-com-maptiler-maptilersdk-map-style-layer-fill](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-fill.md)
- [api-com-maptiler-maptilersdk-map-style-layer-fillextrusion](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-fillextrusion.md)
- [api-com-maptiler-maptilersdk-map-style-layer-heatmap](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-heatmap.md)
- [api-com-maptiler-maptilersdk-map-style-layer-hillshade](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-hillshade.md)
- [api-com-maptiler-maptilersdk-map-style-layer-line](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-line.md)
- [api-com-maptiler-maptilersdk-map-style-layer-raster](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-raster.md)
- [api-com-maptiler-maptilersdk-map-style-layer-symbol](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer-symbol.md)
- [api-com-maptiler-maptilersdk-map-style-layer](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-layer.md)
- [api-com-maptiler-maptilersdk-map-style-source](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style-source.md)
- [api-com-maptiler-maptilersdk-map-style](mobile-sdks-android-api-com-maptiler-maptilersdk-map-style.md)
- [api-com-maptiler-maptilersdk-map-types](mobile-sdks-android-api-com-maptiler-maptilersdk-map-types.md)
- [api-com-maptiler-maptilersdk-map-workers-navigable](mobile-sdks-android-api-com-maptiler-maptilersdk-map-workers-navigable.md)
- [api-com-maptiler-maptilersdk-map-workers-stylable](mobile-sdks-android-api-com-maptiler-maptilersdk-map-workers-stylable.md)
- [api-com-maptiler-maptilersdk-map-workers-zoomable](mobile-sdks-android-api-com-maptiler-maptilersdk-map-workers-zoomable.md)
- [api-com-maptiler-maptilersdk-map](mobile-sdks-android-api-com-maptiler-maptilersdk-map.md)
- [api-com-maptiler-maptilersdk](mobile-sdks-android-api-com-maptiler-maptilersdk.md)
- [api-root](mobile-sdks-android-api-root.md)
- [mobile-sdks-android](mobile-sdks-android.md)

### Mobile: Flutter (`mobile-sdks-flutter-*`), 1

- [mobile-sdks-flutter](mobile-sdks-flutter.md)

### Mobile: React Native (`mobile-sdks-react-native-*`), 1

- [mobile-sdks-react-native](mobile-sdks-react-native.md)

### Mobile: iOS modules & examples index (`mobile-sdk-ios-*`), 4

- [examples-index](mobile-sdk-ios-examples-index.md)
- [modules-weather-api](mobile-sdk-ios-modules-weather-api.md)
- [modules-weather-examples-index](mobile-sdk-ios-modules-weather-examples-index.md)
- [modules-weather](mobile-sdk-ios-modules-weather.md)

### Mobile: Android modules & examples index (`mobile-sdk-android-*`), 4

- [examples-index](mobile-sdk-android-examples-index.md)
- [modules-weather-api](mobile-sdk-android-modules-weather-api.md)
- [modules-weather-examples-index](mobile-sdk-android-modules-weather-examples-index.md)
- [modules-weather](mobile-sdk-android-modules-weather.md)

### Cloud Admin API (`cloud-admin-api-*`), 6

- [analytics](cloud-admin-api-analytics.md)
- [api-keys](cloud-admin-api-api-keys.md)
- [auto-georeference](cloud-admin-api-auto-georeference.md)
- [index](cloud-admin-api-index.md)
- [tileset-ingest](cloud-admin-api-tileset-ingest.md)
- [tilesets](cloud-admin-api-tilesets.md)

### Cloud REST API (`cloud-api-*`), 14

- [authentication](cloud-api-authentication.md)
- [coordinates](cloud-api-coordinates.md)
- [data](cloud-api-data.md)
- [elevation](cloud-api-elevation.md)
- [geocoding](cloud-api-geocoding.md)
- [geolocation](cloud-api-geolocation.md)
- [images](cloud-api-images.md)
- [index](cloud-api-index.md)
- [maps](cloud-api-maps.md)
- [other](cloud-api-other.md)
- [routing](cloud-api-routing.md)
- [static-maps](cloud-api-static-maps.md)
- [tiles](cloud-api-tiles.md)
- [weather](cloud-api-weather.md)

### OpenAPI 3.1 specs (`openapi-*`), 4

- [cloud-admin-api](openapi-cloud-admin-api.md)
- [cloud-api](openapi-cloud-api.md)
- [server-admin-api](openapi-server-admin-api.md)
- [server-api](openapi-server-api.md)

### Tile schemas (vector, raster, DEM) (`map-resources-schemas-*`), 29

- [buildings](map-resources-schemas-buildings.md)
- [cadastre](map-resources-schemas-cadastre.md)
- [ch-swisstopo-lbm](map-resources-schemas-ch-swisstopo-lbm.md)
- [contours](map-resources-schemas-contours.md)
- [countries](map-resources-schemas-countries.md)
- [fr-cadastre](map-resources-schemas-fr-cadastre.md)
- [grid](map-resources-schemas-grid.md)
- [jp-gsi-building](map-resources-schemas-jp-gsi-building.md)
- [jp-gsi](map-resources-schemas-jp-gsi.md)
- [land](map-resources-schemas-land.md)
- [landcover](map-resources-schemas-landcover.md)
- [landform](map-resources-schemas-landform.md)
- [nl-cartiqo](map-resources-schemas-nl-cartiqo.md)
- [ocean](map-resources-schemas-ocean.md)
- [omt-planet](map-resources-schemas-omt-planet.md)
- [outdoor](map-resources-schemas-outdoor.md)
- [planet-lite](map-resources-schemas-planet-lite.md)
- [planet-v3](map-resources-schemas-planet-v3.md)
- [planet-v4](map-resources-schemas-planet-v4.md)
- [raster-hand-drawn-hillshading](map-resources-schemas-raster-hand-drawn-hillshading.md)
- [raster-land-gradient](map-resources-schemas-raster-land-gradient.md)
- [raster-ocean-rgb](map-resources-schemas-raster-ocean-rgb.md)
- [raster-satellite-night](map-resources-schemas-raster-satellite-night.md)
- [raster-satellite](map-resources-schemas-raster-satellite.md)
- [raster-terrain-3d](map-resources-schemas-raster-terrain-3d.md)
- [raster-terrain-rgb](map-resources-schemas-raster-terrain-rgb.md)
- [raster-weather](map-resources-schemas-raster-weather.md)
- [summary](map-resources-schemas-summary.md)
- [uk-openzoomstack](map-resources-schemas-uk-openzoomstack.md)

### Style specification (`map-resources-specifications-*`), 13

- [expressions](map-resources-specifications-expressions.md)
- [glyphs](map-resources-specifications-glyphs.md)
- [layers](map-resources-specifications-layers.md)
- [light](map-resources-specifications-light.md)
- [overview-overview](map-resources-specifications-overview-overview.md)
- [overview](map-resources-specifications-overview.md)
- [projection](map-resources-specifications-projection.md)
- [root](map-resources-specifications-root.md)
- [sky](map-resources-specifications-sky.md)
- [sources](map-resources-specifications-sources.md)
- [sprite](map-resources-specifications-sprite.md)
- [transition](map-resources-specifications-transition.md)
- [types](map-resources-specifications-types.md)

### Map resources (other) (`map-resources-*`), 6

- [how-maps-work-coordinate-systems](map-resources-how-maps-work-coordinate-systems.md)
- [how-maps-work-map-data](map-resources-how-maps-work-map-data.md)
- [how-maps-work-raster-vs-vector](map-resources-how-maps-work-raster-vs-vector.md)
- [how-maps-work-resolution](map-resources-how-maps-work-resolution.md)
- [how-maps-work-vector-features](map-resources-how-maps-work-vector-features.md)
- [how-maps-work-zoomable-maps](map-resources-how-maps-work-zoomable-maps.md)

### On-prem: MapTiler Server (`on-prem-server-*`), 16

- [admin-api-authentication](on-prem-server-admin-api-authentication.md)
- [admin-api-index](on-prem-server-admin-api-index.md)
- [admin-api-maps](on-prem-server-admin-api-maps.md)
- [admin-api-tile-ingest](on-prem-server-admin-api-tile-ingest.md)
- [admin-api-tiles](on-prem-server-admin-api-tiles.md)
- [api-geocoding](on-prem-server-api-geocoding.md)
- [api-index](on-prem-server-api-index.md)
- [api-maps](on-prem-server-api-maps.md)
- [api-other](on-prem-server-api-other.md)
- [api-static-maps](on-prem-server-api-static-maps.md)
- [api-tiles](on-prem-server-api-tiles.md)
- [geocoding](on-prem-server-geocoding.md)
- [getting-started](on-prem-server-getting-started.md)
- [hosting-data](on-prem-server-hosting-data.md)
- [map-styling](on-prem-server-map-styling.md)
- [virtual-tilesets](on-prem-server-virtual-tilesets.md)

### On-prem: MapTiler Engine (`on-prem-engine-*`), 12

- [advanced-options](on-prem-engine-advanced-options.md)
- [bug-report](on-prem-engine-bug-report.md)
- [getting-started-cli](on-prem-engine-getting-started-cli.md)
- [getting-started-desktop](on-prem-engine-getting-started-desktop.md)
- [input-options](on-prem-engine-input-options.md)
- [installation](on-prem-engine-installation.md)
- [license-activation](on-prem-engine-license-activation.md)
- [map-hosting](on-prem-engine-map-hosting.md)
- [merging-mbtiles](on-prem-engine-merging-mbtiles.md)
- [output-formats](on-prem-engine-output-formats.md)
- [output-options](on-prem-engine-output-options.md)
- [overlay-corners-leaflet](on-prem-engine-overlay-corners-leaflet.md)

### Guides: developer (`guides-developer-*`), 22

- [ai-how-to-use-with-ai](guides-developer-ai-how-to-use-with-ai.md)
- [ai-mcp](guides-developer-ai-mcp.md)
- [api-eu-based-api-endpoint](guides-developer-api-eu-based-api-endpoint.md)
- [api-graphql-api](guides-developer-api-graphql-api.md)
- [credentials-api-key](guides-developer-credentials-api-key.md)
- [credentials-service-token](guides-developer-credentials-service-token.md)
- [credentials](guides-developer-credentials.md)
- [location-services-coordinates-convert-coordinates-in-batch](guides-developer-location-services-coordinates-convert-coordinates-in-batch.md)
- [location-services-coordinates-convert-coordinates](guides-developer-location-services-coordinates-convert-coordinates.md)
- [location-services-coordinates-search-coordinate-systems](guides-developer-location-services-coordinates-search-coordinate-systems.md)
- [location-services-coordinates](guides-developer-location-services-coordinates.md)
- [location-services-elevation](guides-developer-location-services-elevation.md)
- [location-services-geocoding-search-batch](guides-developer-location-services-geocoding-search-batch.md)
- [location-services-geocoding-search-parameters](guides-developer-location-services-geocoding-search-parameters.md)
- [location-services-geocoding-search-place-types-values](guides-developer-location-services-geocoding-search-place-types-values.md)
- [location-services-geocoding-search-poi-category](guides-developer-location-services-geocoding-search-poi-category.md)
- [location-services-geocoding-search](guides-developer-location-services-geocoding-search.md)
- [location-services-ip-geolocation](guides-developer-location-services-ip-geolocation.md)
- [location-services-routing](guides-developer-location-services-routing.md)
- [location-services](guides-developer-location-services.md)
- [mobile](guides-developer-mobile.md)
- [guides-developer](guides-developer.md)

### Guides: map design (`guides-map-design-*`), 38

- [attribution-add-attribution](guides-map-design-attribution-add-attribution.md)
- [attribution-remove-attribution](guides-map-design-attribution-remove-attribution.md)
- [editor-data-sources](guides-map-design-editor-data-sources.md)
- [editor-default-view](guides-map-design-editor-default-view.md)
- [editor-json](guides-map-design-editor-json.md)
- [editor-layers-filtering](guides-map-design-editor-layers-filtering.md)
- [editor-layers-new-layer](guides-map-design-editor-layers-new-layer.md)
- [editor-layers-styling](guides-map-design-editor-layers-styling.md)
- [editor-layers-zoom-range](guides-map-design-editor-layers-zoom-range.md)
- [editor](guides-map-design-editor.md)
- [feature-highlighting-boundaries](guides-map-design-feature-highlighting-boundaries.md)
- [feature-highlighting-buildings](guides-map-design-feature-highlighting-buildings.md)
- [feature-highlighting-coastlines](guides-map-design-feature-highlighting-coastlines.md)
- [feature-highlighting-countries](guides-map-design-feature-highlighting-countries.md)
- [feature-highlighting-drop-shadow](guides-map-design-feature-highlighting-drop-shadow.md)
- [feature-highlighting-masking](guides-map-design-feature-highlighting-masking.md)
- [how-to-publish-a-map](guides-map-design-how-to-publish-a-map.md)
- [icons-manage-icon-sets](guides-map-design-icons-manage-icon-sets.md)
- [icons-migrated-sets](guides-map-design-icons-migrated-sets.md)
- [icons-patterns](guides-map-design-icons-patterns.md)
- [icons-prepare-custom-icons](guides-map-design-icons-prepare-custom-icons.md)
- [icons-sprites](guides-map-design-icons-sprites.md)
- [icons-watermark](guides-map-design-icons-watermark.md)
- [icons](guides-map-design-icons.md)
- [terrain-color-relief](guides-map-design-terrain-color-relief.md)
- [terrain-hand-drawn-hillshading](guides-map-design-terrain-hand-drawn-hillshading.md)
- [terrain-hillshading](guides-map-design-terrain-hillshading.md)
- [tutorials-custom-3d-globe](guides-map-design-tutorials-custom-3d-globe.md)
- [tutorials-how-to-make-an-oktoberfest-map](guides-map-design-tutorials-how-to-make-an-oktoberfest-map.md)
- [tutorials-how-to-style-a-pop-art-map](guides-map-design-tutorials-how-to-style-a-pop-art-map.md)
- [tutorials-how-to-style-a-retro-map](guides-map-design-tutorials-how-to-style-a-retro-map.md)
- [tutorials-how-to-use-maptiler-ocean](guides-map-design-tutorials-how-to-use-maptiler-ocean.md)
- [tutorials-map-styled-like-a-picture](guides-map-design-tutorials-map-styled-like-a-picture.md)
- [worldview-borders](guides-map-design-worldview-borders.md)
- [worldview-language](guides-map-design-worldview-language.md)
- [worldview-units](guides-map-design-worldview-units.md)
- [worldview](guides-map-design-worldview.md)
- [guides-map-design](guides-map-design.md)

### Guides: map tiling (`guides-map-tiling-*`), 11

- [hosting-data-hosting-global-rgb-bathymetry-tileset](guides-map-tiling-hosting-data-hosting-global-rgb-bathymetry-tileset.md)
- [hosting-data-hosting-how-to-upload-mbtiles-or-geopackage-into-maptiler-cloud-using-api](guides-map-tiling-hosting-data-hosting-how-to-upload-mbtiles-or-geopackage-into-maptiler-cloud-using-api.md)
- [hosting-data-hosting-maptiler-cadastre-dataset](guides-map-tiling-hosting-data-hosting-maptiler-cadastre-dataset.md)
- [hosting-data-hosting-maptiler-countries-dataset](guides-map-tiling-hosting-data-hosting-maptiler-countries-dataset.md)
- [hosting-data-hosting-origin-of-the-maptiler-planet-data](guides-map-tiling-hosting-data-hosting-origin-of-the-maptiler-planet-data.md)
- [hosting-data-hosting-rgb-terrain-by-maptiler](guides-map-tiling-hosting-data-hosting-rgb-terrain-by-maptiler.md)
- [hosting-data-hosting-satellite-maps](guides-map-tiling-hosting-data-hosting-satellite-maps.md)
- [hosting-data-processing-global-settings](guides-map-tiling-hosting-data-processing-global-settings.md)
- [hosting-data-processing-intelligent-workflows](guides-map-tiling-hosting-data-processing-intelligent-workflows.md)
- [hosting-data-processing-maptiler-engine-technical-specification](guides-map-tiling-hosting-data-processing-maptiler-engine-technical-specification.md)
- [hosting-data-processing-supported-formats](guides-map-tiling-hosting-data-processing-supported-formats.md)

### Guides: maps APIs (`guides-maps-apis-*`), 9

- [maps-platform-how-to-add-maps-to-tableau](guides-maps-apis-maps-platform-how-to-add-maps-to-tableau.md)
- [maps-platform-how-to-build-mobile-apps-with-maps-using-sdk](guides-maps-apis-maps-platform-how-to-build-mobile-apps-with-maps-using-sdk.md)
- [maps-platform-how-to-load-maps-to-desktop-gis](guides-maps-apis-maps-platform-how-to-load-maps-to-desktop-gis.md)
- [maps-platform-use-maps-interactively-with-javascript](guides-maps-apis-maps-platform-use-maps-interactively-with-javascript.md)
- [static-maps-static-map-area](guides-maps-apis-static-maps-static-map-area.md)
- [static-maps-static-map-with-lines](guides-maps-apis-static-maps-static-map-with-lines.md)
- [static-maps-static-map-with-markers](guides-maps-apis-static-maps-static-map-with-markers.md)
- [static-maps-static-maps-for-your-web](guides-maps-apis-static-maps-static-maps-for-your-web.md)
- [weather-how-to-make-weather-maps](guides-maps-apis-weather-how-to-make-weather-maps.md)

### Guides: on-prem (`guides-on-prem-*`), 9

- [engine](guides-on-prem-engine.md)
- [server-installation-docker](guides-on-prem-server-installation-docker.md)
- [server-installation-kubernetes](guides-on-prem-server-installation-kubernetes.md)
- [server-installation-linux](guides-on-prem-server-installation-linux.md)
- [server-installation-macos](guides-on-prem-server-installation-macos.md)
- [server-installation-raspberry-pi](guides-on-prem-server-installation-raspberry-pi.md)
- [server-installation-windows](guides-on-prem-server-installation-windows.md)
- [server-installation](guides-on-prem-server-installation.md)
- [server](guides-on-prem-server.md)

### Guides: self-hosting (`guides-self-hosting-*`), 5

- [map-server-maptiler-server-technical-specification](guides-self-hosting-map-server-maptiler-server-technical-specification.md)
- [self-hosted-maps-global-contours-tileset](guides-self-hosting-self-hosted-maps-global-contours-tileset.md)
- [self-hosted-maps-maptiler-landcover-vector-data-tileset](guides-self-hosting-self-hosted-maps-maptiler-landcover-vector-data-tileset.md)
- [self-hosted-maps-openstreetmap-vector-data](guides-self-hosting-self-hosted-maps-openstreetmap-vector-data.md)
- [self-hosted-maps-satellite-medium-res-distribution](guides-self-hosting-self-hosted-maps-satellite-medium-res-distribution.md)

### Guides: vector data (`guides-vector-data-*`), 7

- [editor-add-vector-data](guides-vector-data-editor-add-vector-data.md)
- [editor-edit-properties](guides-vector-data-editor-edit-properties.md)
- [editor-export-vector-data](guides-vector-data-editor-export-vector-data.md)
- [editor-modify-vector-data](guides-vector-data-editor-modify-vector-data.md)
- [editor-prepare-data-file](guides-vector-data-editor-prepare-data-file.md)
- [editor-use-vector-data](guides-vector-data-editor-use-vector-data.md)
- [editor](guides-vector-data-editor.md)

### Guides: adding data (`guides-adding-data-*`), 7

- [add-3d-model](guides-adding-data-add-3d-model.md)
- [upload-files](guides-adding-data-upload-files.md)
- [upload-formats-and-limits](guides-adding-data-upload-formats-and-limits.md)
- [use-raster-data](guides-adding-data-use-raster-data.md)
- [use-vector-data](guides-adding-data-use-vector-data.md)
- [weather-data](guides-adding-data-weather-data.md)
- [guides-adding-data](guides-adding-data.md)

### Guides: GeoSplats (`guides-geosplats-*`), 5

- [3d-editor-get-started](guides-geosplats-3d-editor-get-started.md)
- [3d-editor-prepare-data](guides-geosplats-3d-editor-prepare-data.md)
- [3d-editor](guides-geosplats-3d-editor.md)
- [drone-capture](guides-geosplats-drone-capture.md)
- [guides-geosplats](guides-geosplats.md)

### Guides: other (`guides-*`), 22

- [account-controlling-expenses](guides-account-controlling-expenses.md)
- [account-export-multiplier](guides-account-export-multiplier.md)
- [account-personal-data-deletion](guides-account-personal-data-deletion.md)
- [account-sessions-vs-requests](guides-account-sessions-vs-requests.md)
- [account-team-account](guides-account-team-account.md)
- [account-usage-analytics](guides-account-usage-analytics.md)
- [data-visualization](guides-data-visualization.md)
- [georeferencer-get-started](guides-georeferencer-get-started.md)
- [georeferencer-map-transformations](guides-georeferencer-map-transformations.md)
- [georeferencer](guides-georeferencer.md)
- [getting-started](guides-getting-started.md)
- [how-maps-work-generalization-in-maps](guides-how-maps-work-generalization-in-maps.md)
- [how-maps-work-maptiler-datasets](guides-how-maps-work-maptiler-datasets.md)
- [how-maps-work](guides-how-maps-work.md)
- [map-reference-raster-tile-sizes](guides-map-reference-raster-tile-sizes.md)
- [map-reference-tilestats-tools](guides-map-reference-tilestats-tools.md)
- [map-reference-tilestats](guides-map-reference-tilestats.md)
- [using-map-atak-maps](guides-using-map-atak-maps.md)
- [using-map-geolayers](guides-using-map-geolayers.md)
- [using-map-iframe](guides-using-map-iframe.md)
- [using-map-link](guides-using-map-link.md)
- [using-map](guides-using-map.md)

### Release updates (`updates-*`), 5

- [data-planet-v4-latest](updates-data-planet-v4-latest.md)
- [deprecated](updates-deprecated.md)
- [geocoding-geocoding-latest](updates-geocoding-geocoding-latest.md)
- [index](updates-index.md)
- [routing-routing-latest](updates-routing-routing-latest.md)

### MCP rules & guides (`mcp-*`), 3

- [core-rules](mcp-core-rules.md)
- [framework-lifecycle](mcp-framework-lifecycle.md)
- [gotchas](mcp-gotchas.md)

<!-- END AUTO-CATALOG -->
