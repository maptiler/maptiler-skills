<!-- Source URI: maptiler://skills/core-rules -->
<!-- Synced from maptiler-docs MCP (resource) -->

# MapTiler Core Rules & Standards

Authoritative core guidelines, style modernization requirements, coordinate conventions, and security rules for all MapTiler integrations across web, mobile, and server platforms.

---

## 1. Zero Variable Leak Policy

When generating or referencing documentation, examples, or code:
- **Never emit raw template placeholders** such as Jekyll Liquid tags (e.g. SDK version tags, site URL, or API key placeholders).
- Substitute all placeholders with literal strings:
  - API Key: `YOUR_MAPTILER_API_KEY`
  - Library versions: use the versions in [Pinned Dependency Versions](#5-pinned-dependency-versions)
- Ensure output is strictly clean, valid code ready to run without Jekyll compilation.

---

## 2. Style Modernization (v2/v3 → v4 Enforcement)

Always upgrade legacy map styles to modern v4 styles. Never emit URLs, constants, or tile paths from the deprecated `*-v2` families (`streets-v2`, `basic-v2`, `outdoor-v2`, `satellite-v2`, `hybrid-v2`, `topo-v2`) or from legacy unversioned styles (`satellite`, `hybrid`, `dataviz-dark`).

### Modern Style Mappings

| Legacy Style | Modern Replacement | SDK Enum Constant |
| :--- | :--- | :--- |
| `streets-v2` | `streets-v4` | `maptilersdk.MapStyle.STREETS` |
| `streets-v2-dark` | `streets-v4-dark` | `maptilersdk.MapStyle.STREETS.DARK` |
| `streets-v2-pastel` | `streets-v4-pastel` | `maptilersdk.MapStyle.STREETS.PASTEL` |
| `basic-v2` / `streets-v2-light` | `base-v4` | `maptilersdk.MapStyle.BASE` |
| `basic-v2-dark` | `base-v4-dark` | `maptilersdk.MapStyle.BASE.DARK` |
| `outdoor-v2` | `outdoor-v4` | `maptilersdk.MapStyle.OUTDOOR` |
| `outdoor-v2-dark` | `outdoor-v4-dark` | `maptilersdk.MapStyle.OUTDOOR.DARK` |
| `winter-v2` | `winter-v4` | `maptilersdk.MapStyle.WINTER` |
| `satellite` / `satellite-v2` | `satellite-v4` | `maptilersdk.MapStyle.SATELLITE` |
| `hybrid` / `hybrid-v2` | `hybrid-v4` | `maptilersdk.MapStyle.HYBRID` |
| `dataviz-dark` | `dataviz-v4-dark` | `maptilersdk.MapStyle.DATAVIZ.DARK` |
| `topo-v2` | `topo-v4` | `maptilersdk.MapStyle.TOPO` |

This rule applies universally to:
- Web SDK options: `style: maptilersdk.MapStyle.STREETS`
- Mobile endpoints: `https://api.maptiler.com/maps/streets-v4/style.json?key=YOUR_MAPTILER_API_KEY`
- Raster tile XYZ URLs: `https://api.maptiler.com/maps/streets-v4/{z}/{x}/{y}.png?key=YOUR_MAPTILER_API_KEY`
- Self-hosted fallback tiles and service worker caches.

> [!NOTE]
> **Maps vs. Tilesets distinction:** Style modernization applies strictly to **Map Styles** (`/maps/<style-id>/style.json` and static tiles rendered from styles `/maps/<style-id>/{z}/{x}/{y}.png`).
> Raw raster tileset datasets under `/tiles/` retain their dedicated dataset identifiers. For example, MapTiler Satellite raster tiles are hosted under `/tiles/satellite-v2/` (dataset ID `satellite-v2`), and Terrain RGB is hosted under `/tiles/terrain-rgb-v2/`. Do NOT change `/tiles/satellite-v2/` to `satellite-v4`, as `/tiles/satellite-v4/` does not exist.

---

## 3. Coordinate Conventions Across Platforms

Every API in the MapTiler and MapLibre family uses **`[lng, lat]`** (Longitude first, then Latitude). Downstream platforms and older mapping libraries differ. Translate at the boundary:

| Platform / Context | Coordinate Convention | Notes & Code Example |
| :--- | :--- | :--- |
| **MapTiler SDK JS / MapLibre** | `[lng, lat]` array | `center: [14.4178, 50.1167]`, `marker.setLngLat([lng, lat])` |
| **GeoJSON Specification** | `[lng, lat]` (or `[lng, lat, ele]`) | Standard `geometry.coordinates` order |
| **MapTiler REST URLs** | `{lng},{lat}` in path | `/geocoding/{lng},{lat}.json`, static maps `/static/{lng},{lat},{zoom}/...` |
| **Leaflet** | `[lat, lng]` — **REVERSED** | `L.map().setView([lat, lng], zoom)`, `L.marker([lat, lng])` |
| **iOS `CLLocationCoordinate2D`** | `(latitude:, longitude:)` — **REVERSED at struct level** | Apple CoreLocation: when calling MapTiler APIs, pass `coord.longitude, coord.latitude` |
| **Android `LatLng` / `LngLat`** | `LngLat(lng, lat)` | MapTiler Android SDK uses `LngLat(lng, lat)`. Android system `Location` exposes flat properties |
| **Geolocation API response** | Flat fields `latitude`, `longitude` | Construct `[loc.longitude, loc.latitude]` before passing to SDK methods |

---

## 4. API Key Hygiene & Security

- **Placeholder Usage**: In all generated code and examples, use the standard canonical placeholder `YOUR_MAPTILER_API_KEY`. If encountering the historical placeholder `YOUR_MAPTILER_API_KEY_HERE` in documentation pages or legacy snippets, treat it as identical and normalize to `YOUR_MAPTILER_API_KEY`.
- **Live Key Protection**: If a real-looking key appears in chat or code, advise the user to rotate it immediately at `https://cloud.maptiler.com/account/keys/`.
- **Service Tokens**: Admin and service tokens (`service.maptiler.com/v1/...`) must remain strictly server-side (`process.env.MAPTILER_SERVICE_TOKEN`). Never expose service tokens in client-side bundles.
- **Allowed Origins**: In production deployments, configure allowed HTTP referrers/origins (e.g. `origins: ["*.example.com"]`) on the API key in the Cloud Console.

---

## 5. Pinned Dependency Versions

| Package / Library | Pinned Version | Ecosystem Role |
| :--- | :--- | :--- |
| `@maptiler/sdk` | `^5.0.0` | Core Web Mapping SDK (MapLibre GL JS extension) |
| `@maptiler/client` | `^3.4.0` | Headless API client (Node.js / browser, no map) |
| `@maptiler/geocoding-control` | `^4.1.0` | Address search and geocoding UI bar |
| `@maptiler/weather` | `^4.0.1` | Radar, wind, temperature animated layers |
| `@maptiler/weather-plus` | `^4.0.0` | Extended weather layers (Weather Plus) |
| `@maptiler/3d` | `^4.0.1` | glTF / GLB 3D model placement plugin |
| `@maptiler/geosplats` | `^1.2.1` | 3D Gaussian Splatting Web SDK (WebGPU-powered) |
| `@maptiler/elevation-profile-control` | `^3.0.2` | Elevation chart and track profile control |
| `@maptiler/marker-layout` | `^2.0.1` | Non-colliding DOM marker collision manager |
| `@maptiler/routing-control` | `^1.0.0` | Route planning and directions UI control |
| `@maptiler/ar-control` | `^3.0.4` | Augmented-reality 3D terrain control |
| `@maptiler/leaflet-maptilersdk` | `^4.1.0` | MapTiler vector layer integration for Leaflet |
| `leaflet` | `^1.9.4` | Leaflet mapping engine |
| `ol` (OpenLayers) | `^10.1.0` | OpenLayers web mapping library |
| `ol-mapbox-style` | `^12.6.1` | MapLibre/Mapbox style renderer for OpenLayers |
| `deck.gl` | `^9.2.5` | WebGL data visualization layers |
| `maplibre-gl` | `^6.11.2` | Base WebGL map renderer |
| `cesium` | `^1.148` | 3D globes and geospatial visualizer |
| `com.maptiler:maptiler-sdk-kotlin` | `2.7.0` | Android Native SDK (Jetpack Compose / XML) |
| `MapTilerSDK` (Swift Package) | `3.0.0` | iOS Native SDK (SwiftUI / UIKit) |

---

## 6. Platform File Prefix Conventions

When searching the reference documentation catalog, use these filename prefix filters to avoid cross-platform contamination:

| Target Platform | File Name Prefix | Description |
| :--- | :--- | :--- |
| **Web** (Core JS SDK) | `sdk-js-*`, `examples-sdk-js-*` | Core JS SDK methods, map setup, and interactions |
| **Web Frameworks** | `web-libraries-*`, `examples-react-*`, `examples-svelte-*`, `examples-vuejs-*`, `examples-angular-*` | React, Next.js, Vue, Svelte, Angular wrappers |
| **Web Mapping Engines** | `examples-leaflet-*`, `examples-openlayers-*`, `examples-cesium-*`, `web-libraries-deck-gl*` | Leaflet, OpenLayers, Cesium, and deck.gl integrations |
| **Android** (Kotlin/Java) | `mobile-sdks-android-*`, `examples-android-*` | Jetpack Compose and XML Views native Android SDK |
| **iOS** (Swift) | `mobile-sdks-ios-*`, `examples-ios-*` | SwiftUI and UIKit native iOS SDK |
| **Cross-Platform Mobile** | `mobile-sdks-flutter-*`, `mobile-sdks-react-native-*` | Flutter and React Native plugins |
| **Cloud REST APIs** | `cloud-api-*`, `cloud-admin-api-*` | Geocoding, weather, static maps, elevation, data, tiles |
| **On-Premise Infrastructure** | `on-prem-*` | MapTiler Server and MapTiler Engine CLI |
| **Vector Tile Schemas** | `map-resources-schemas-*` | Planet v4, Buildings, Contours, Outdoor, Ocean, Cadastre |
| **MapLibre Style Spec** | `map-resources-specifications-*` | Layer definitions, source types, and DDS expressions |
