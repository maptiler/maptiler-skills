# MapTiler Agent Skill — Reference Catalog (1:1 MCP-Synced Offline Fallback)

> [!IMPORTANT]
> **MCP-First Policy:** These files form the **1:1 MCP-synced offline fallback catalog**. When the live `maptiler-docs` MCP server (`https://docs.maptiler.com/mcp`) is available, query `get_best_practices`, `get_schema`, `get_api_spec`, `search_docs`, or `read_page` first. Read files here only when MCP is unavailable, offline, or fails. Load individual files on demand.

---

## Fast Search & Directory Routing

| Topic Area | Location / Prefix | Contents |
| :--- | :--- | :--- |
| **Runnable Examples (Tier 3)** | **[../examples/INDEX.md](../examples/INDEX.md)** | 18 curated flagship recipes + 357 platform examples (`examples-sdk-js-*`, `examples-react-*`, `examples-ios-*`, `examples-android-*`) |
| **Pinned Versions & Styles** | **[versions.md](versions.md)** · **[styles-catalog.md](styles-catalog.md)** | Authoritative SDK/CDN versions (`@maptiler/sdk v5.0.0`), official styles catalog, and legacy `v2` -> Planet `v4` mapping |
| **Anti-Patterns & MCP Guides** | **[patterns-gotchas.md](patterns-gotchas.md)** · **[mcp-core-rules.md](mcp-core-rules.md)** · **[mcp-gotchas.md](mcp-gotchas.md)** | Empirical negative constraints, marker DOM wrapper, 0px CSS fix, `isStyleLoaded`, OMT -> Planet v4 migration |
| **Platform Quickstarts** | **[platform-guides.md](platform-guides.md)** · **[mcp-framework-lifecycle.md](mcp-framework-lifecycle.md)** | React/Vue/Svelte/Angular lifecycle, CDN ESM vs UMD, Swift/Kotlin quickstarts, Cloud API & Ecosystem matrix |
| **Web SDK JS & Modules** | `sdk-js-*`, `client-js*`, `upload-js*`, `geosplats-sdk*` | Core `Map` v5 API, controls, helpers, Weather/3D/AR/Elevation/MarkerLayout/Geocoding modules, GeoSplats, Client/Upload JS |
| **Web Frameworks & Engines** | `web-libraries-*` | React, Vue, Svelte, Angular, Leaflet, OpenLayers, CesiumJS, deck.gl integration specs |
| **Mobile & 3D Game Engines** | `mobile-sdks-*`, `unity.md`, `unreal.md`, `vite.md` | iOS (Swift), Android (Kotlin/Java), Flutter, React Native, Unity, Unreal, Vite guides and API reference |
| **Cloud REST, Admin & OpenAPI** | `cloud-api-*`, `cloud-admin-api-*`, `openapi-*` | Geocoding, routing, elevation, weather, static maps, coordinates, tiles, data, other/OGC, ingest, analytics, keys |
| **Vector & Raster Schemas** | `map-resources-*`, `omt-planet-v4-migration.md` | 19 vector schemas (`planet-v4`, `countries`, `buildings`, regional), 8 raster/DEM schemas, 12 GL Style Spec chapters |
| **On-Premise Infrastructure** | `on-prem-*`, `openapi-server-*` | MapTiler Server setup, REST & Admin APIs (`openapi-server-*`), hosting, virtual tilesets, styling, MapTiler Engine CLI |
| **Developer & Index Guides** | `guides-*`, `updates-*`, `llms-index.md` | EU endpoint, GraphQL API, credentials, coordinate/geocoding/elevation API guides, release updates & full `llms-index` |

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
