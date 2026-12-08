# MapTiler Agent Skill — Reference Catalog (MCP-Synced Offline Fallback)

> [!IMPORTANT]
> **MCP-First Policy:** These files form the **MCP-synced offline fallback catalog**. When the live `maptiler-docs` MCP server (`https://docs.maptiler.com/mcp`) is available, query `get_best_practices`, `get_schema`, `get_api_spec`, `search_docs`, or `read_page` first. Read files here only when MCP is unavailable, offline, or fails. Load individual files on demand.

---

## Fast Search & Directory Routing

| Topic Area | Location / Prefix | Contents |
| :--- | :--- | :--- |
| **Runnable Examples (Tier 3)** | **[../examples/INDEX.md](../examples/INDEX.md)** | 18 curated flagship recipes + 350+ platform examples (`examples-sdk-js-*`, `examples-react-*`, `examples-ios-*`, `examples-android-*`) |
| **Pinned Versions & Styles** | **[versions.md](versions.md)** | Authoritative SDK/CDN versions (`@maptiler/sdk v5.0.0`) and legacy `v2` -> Planet `v4` style mapping |
| **Anti-Patterns & Gotchas** | **[patterns-gotchas.md](patterns-gotchas.md)** | Empirical negative constraints, marker DOM wrapper, 0px CSS fix, `isStyleLoaded`, Countries/Buildings schema rules |
| **Platform Quickstarts** | **[platform-guides.md](platform-guides.md)** | React/Vue/Svelte/Angular lifecycle, CDN ESM vs UMD, Swift/Kotlin quickstarts, Cloud API & Ecosystem matrix |
| **Web SDK JS** | `sdk-js-*` | Core `Map`, controls, helpers, GeoSplats, styles, events, handlers, layers, sources, TypeScript types |
| **Web Frameworks & Engines** | `web-libraries-*` | React, Vue, Svelte, Angular, Leaflet, OpenLayers, CesiumJS, deck.gl integration specs |
| **Mobile SDKs** | `mobile-sdks-*` | iOS (Swift), Android (Kotlin/Java), Flutter, React Native guides and API reference |
| **Cloud REST & Admin APIs** | `cloud-api-*`, `cloud-admin-api-*` | Geocoding, elevation, weather, static maps, coordinates, tiles, OGC, admin tilesets & keys |
| **Vector Schemas & Style Spec** | `map-resources-*` | Planet v4, Countries, Buildings, Contours, Outdoor, Ocean, Landcover, Cadastre, MapLibre Style Spec |
| **On-Premise Infrastructure** | `on-prem-*` | MapTiler Server setup, hosting, virtual tilesets, styling, MapTiler Engine CLI |

---

## 1. Core Architecture, Guardrails & Pinned Versions
* **[patterns-gotchas.md](patterns-gotchas.md)** — Critical runtime anti-patterns, negative constraints table, framework/mobile/CLI traps, and API key hygiene.
* **[versions.md](versions.md)** — Authoritative pinned releases for all MapTiler SDKs, plugins, third-party engines, and Planet v4 style constants.
* **[platform-guides.md](platform-guides.md)** — Multi-platform starter templates (React/Next.js, iOS SwiftUI, Android Compose, CDN ESM/UMD, Cloud APIs, Ecosystem).
* **[complex-dds-expressions-guide.md](complex-dds-expressions-guide.md)** — Composable MapLibre data-driven styling (`interpolate`, `step`, `match`, `case`) patterns.

---

## 2. Web — MapTiler SDK JS & Framework Integrations
* **Core SDK:** [sdk-js-index.md](sdk-js-index.md) · [sdk-js-map.md](sdk-js-map.md) · [sdk-js-map-styles.md](sdk-js-map-styles.md) · [sdk-js-controls.md](sdk-js-controls.md) · [sdk-js-helpers.md](sdk-js-helpers.md)
* **SDK Subsystems:** [sdk-js-layers.md](sdk-js-layers.md) · [sdk-js-sources.md](sdk-js-sources.md) · [sdk-js-events.md](sdk-js-events.md) · [sdk-js-handlers.md](sdk-js-handlers.md) · [sdk-js-markers-popups.md](sdk-js-markers-popups.md) · [sdk-js-properties.md](sdk-js-properties.md) · [sdk-js-languages.md](sdk-js-languages.md) · [sdk-js-animation.md](sdk-js-animation.md) · [sdk-js-color-ramp.md](sdk-js-color-ramp.md) · [sdk-js-config.md](sdk-js-config.md) · [sdk-js-types.md](sdk-js-types.md)
* **Built-in Modules & Viewers:** [sdk-js-geosplats.md](sdk-js-geosplats.md) · [sdk-js-module-geocoding.md](sdk-js-module-geocoding.md) · [sdk-js-module-3d.md](sdk-js-module-3d.md) · [sdk-js-coordinates.md](sdk-js-coordinates.md) · [sdk-js-api-client.md](sdk-js-api-client.md) · [sdk-js-image-viewer.md](sdk-js-image-viewer.md)
* **Web Frameworks:** [web-libraries-react.md](web-libraries-react.md) · [web-libraries-vue.md](web-libraries-vue.md) · [web-libraries-svelte.md](web-libraries-svelte.md) · [web-libraries-angular.md](web-libraries-angular.md)
* **Web Mapping Engines:** [web-libraries-leaflet.md](web-libraries-leaflet.md) · [web-libraries-openlayers.md](web-libraries-openlayers.md) · [web-libraries-cesium.md](web-libraries-cesium.md) · [web-libraries-deck-gl.md](web-libraries-deck-gl.md)

---

## 3. Cloud REST & Admin APIs
* **Core REST APIs:** [cloud-api-index.md](cloud-api-index.md) · [cloud-api-authentication.md](cloud-api-authentication.md) · [cloud-api-geocoding.md](cloud-api-geocoding.md) · [cloud-api-geolocation.md](cloud-api-geolocation.md) · [cloud-api-elevation.md](cloud-api-elevation.md) · [cloud-api-weather.md](cloud-api-weather.md) · [cloud-api-static-maps.md](cloud-api-static-maps.md) · [cloud-api-coordinates.md](cloud-api-coordinates.md)
* **Maps, Data & Standards:** [cloud-api-maps.md](cloud-api-maps.md) · [cloud-api-tiles.md](cloud-api-tiles.md) · [cloud-api-data.md](cloud-api-data.md) · [cloud-api-fonts.md](cloud-api-fonts.md) · [cloud-api-images.md](cloud-api-images.md) · [cloud-api-ogc.md](cloud-api-ogc.md)
* **Cloud Admin API:** [cloud-admin-api-index.md](cloud-admin-api-index.md) · [cloud-admin-api-tilesets.md](cloud-admin-api-tilesets.md) · [cloud-admin-api-api-keys.md](cloud-admin-api-api-keys.md) · [cloud-admin-api-analytics.md](cloud-admin-api-analytics.md)

---

## 4. Native Mobile SDKs
* **iOS (Swift):** [mobile-sdks-ios.md](mobile-sdks-ios.md) · [mobile-sdks-ios-api-classes.md](mobile-sdks-ios-api-classes.md)
* **Android (Kotlin):** [mobile-sdks-android.md](mobile-sdks-android.md) · [mobile-sdks-android-api-com-maptiler-maptilersdk-map.md](mobile-sdks-android-api-com-maptiler-maptilersdk-map.md)
* **Cross-Platform:** [mobile-sdks-flutter.md](mobile-sdks-flutter.md) · [mobile-sdks-react-native.md](mobile-sdks-react-native.md)

---

## 5. Vector Tile Schemas & Style Specifications
* **Tile Schemas:** [map-resources-schemas-planet-v4.md](map-resources-schemas-planet-v4.md) · [map-resources-schemas-countries.md](map-resources-schemas-countries.md) · [map-resources-schemas-buildings.md](map-resources-schemas-buildings.md) · [map-resources-schemas-contours.md](map-resources-schemas-contours.md) · [map-resources-schemas-outdoor.md](map-resources-schemas-outdoor.md) · [map-resources-schemas-ocean.md](map-resources-schemas-ocean.md) · [map-resources-schemas-landcover.md](map-resources-schemas-landcover.md) · [map-resources-schemas-landform.md](map-resources-schemas-landform.md) · [map-resources-schemas-cadastre.md](map-resources-schemas-cadastre.md) · [map-resources-schemas-omt-planet.md](map-resources-schemas-omt-planet.md) · [map-resources-schemas-planet-lite.md](map-resources-schemas-planet-lite.md)
* **GL Style Spec:** [map-resources-specifications-root.md](map-resources-specifications-root.md) · [map-resources-specifications-sources.md](map-resources-specifications-sources.md) · [map-resources-specifications-layers.md](map-resources-specifications-layers.md) · [map-resources-specifications-expressions.md](map-resources-specifications-expressions.md)

---

## 6. On-Premise Server & Engine CLI
* **MapTiler Server:** [on-prem-server-getting-started.md](on-prem-server-getting-started.md) · [on-prem-server-hosting-data.md](on-prem-server-hosting-data.md) · [on-prem-server-virtual-tilesets.md](on-prem-server-virtual-tilesets.md) · [on-prem-server-map-styling.md](on-prem-server-map-styling.md) · [on-prem-server-geocoding.md](on-prem-server-geocoding.md)
* **MapTiler Engine CLI:** [on-prem-engine-getting-started-cli.md](on-prem-engine-getting-started-cli.md) · [on-prem-engine-input-options.md](on-prem-engine-input-options.md) · [on-prem-engine-output-options.md](on-prem-engine-output-options.md)

---

> For copy-pasteable HTML/JS/framework implementations, see **[../examples/INDEX.md](../examples/INDEX.md)**.
