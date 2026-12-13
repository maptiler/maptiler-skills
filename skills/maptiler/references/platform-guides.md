# MapTiler Multi-Platform Implementation Reference

> Preserved architectural patterns, minimal templates, pinned CDN snippets, Cloud REST API dispatchers, mobile SDK quickstarts, and on-premise server/engine entry points. Always consult [versions.md](versions.md) for current release numbers and [patterns-gotchas.md](patterns-gotchas.md) for negative constraints.

---

## 1. Web Frameworks (React, Next.js, Vue, Svelte, Angular)

### React / Next.js App Router
```jsx
'use client'; // Required for Next.js App Router

import { useEffect, useRef } from 'react';
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

// Env vars: Vite -> VITE_MAPTILER_API_KEY | Next -> NEXT_PUBLIC_MAPTILER_API_KEY | CRA -> REACT_APP_MAPTILER_API_KEY
maptilersdk.config.apiKey = import.meta.env.VITE_MAPTILER_API_KEY;

export default function MapComponent() {
  const containerRef = useRef(null);
  const mapRef = useRef(null);

  useEffect(() => {
    if (mapRef.current || !containerRef.current) return; // Strict-Mode guard
    mapRef.current = new maptilersdk.Map({
      container: containerRef.current,
      style: maptilersdk.MapStyle.STREETS,
      center: [14.4178, 50.1167], // [lng, lat]
      zoom: 12,
    });
    return () => {
      mapRef.current?.remove();
      mapRef.current = null;
    };
  }, []);

  return <div ref={containerRef} style={{ width: '100%', height: '400px' }} />;
}
```
- **Next.js SSR Pages:** Load via `dynamic(() => import('./MapComponent'), { ssr: false })`.
- **Framework Lifecycle Rules:**
  1. Call `map.remove()` on unmount and null the ref (prevents exceeding 16-context WebGL limits).
  2. Never put reactive state in the initialization hook dependency array.
  3. Perform dynamic updates (`map.setStyle`, `map.flyTo`, `map.setLayoutProperty`) inside isolated hooks.
  4. Avoid stale closures by mirroring state in a `useRef` (`stateRef.current = state`) for event listeners.
- **Full Guides:** [web-libraries-react.md](web-libraries-react.md) · [web-libraries-vue.md](web-libraries-vue.md) · [web-libraries-svelte.md](web-libraries-svelte.md) · [web-libraries-angular.md](web-libraries-angular.md)

---

## 2. Web Mapping Engines & 3D Viewers

| Engine | Reference Guide | Notes |
| :--- | :--- | :--- |
| **Leaflet** (`1.9.4`) | [web-libraries-leaflet.md](web-libraries-leaflet.md) | Coordinates are `[lat, lng]`. Prefer `@maptiler/leaflet-maptilersdk` (`v4.1.0`) for vector styles; raster layers MUST set `tileSize: 512, zoomOffset: -1`. |
| **OpenLayers** (`v10.1.0`) | [web-libraries-openlayers.md](web-libraries-openlayers.md) | Views default to `EPSG:3857` (`ol/proj.fromLonLat([lng, lat])`). Supports 512px `@2x` raster tiles + `ol-mapbox-style` (`12.6.1`). |
| **CesiumJS** (`1.116`) | [web-libraries-cesium.md](web-libraries-cesium.md) | 3D globe terrain and imagery tiles. |
| **deck.gl** | [web-libraries-deck-gl.md](web-libraries-deck-gl.md) | Large-scale WebGL data overlays synced with MapTiler basemaps. |

---

## 3. CDN & Browser ESM Snippets (Pinned Versions)

Check [versions.md](versions.md) before emitting script tags. Never use `latest`.

### UMD `<script>` Bundle (Global `maptilersdk`)
```html
<script src="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.umd.min.js"></script>
<link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
```

### Browser Native ESM (`<script type="module">`)
When using `<script type="module">` or import maps, ALWAYS load the `.mjs` bundle (never `.umd.min.js`):
```html
<link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
<script type="module">
  import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';
  maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
  // ...
</script>
```

### Companion CDN Pins
- **Leaflet Plugin (`v4.1.0`):** `https://cdn.maptiler.com/leaflet-maptilersdk/v4.1.0/leaflet-maptilersdk.umd.min.js`
- **Geocoding Control (`v4.1.0` ESM):** `https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.cdn.mjs` (or UMD: `maptilersdk.umd.js`)
- **Weather JS (`v4.0.1`):** `https://cdn.maptiler.com/maptiler-weather/v4.0.1/maptiler-weather.umd.min.js`

---

## 4. MapTiler SDK JS — Styles, Languages & Helpers

### All 15 Built-in `MapStyle` Constants
| Style | Purpose | Variants |
| :--- | :--- | :--- |
| `MapStyle.STREETS` | Comprehensive street map | `.DARK`, `.PASTEL` |
| `MapStyle.SATELLITE` | Satellite imagery | `.DARK` |
| `MapStyle.HYBRID` | Satellite with labels & roads | `.DARK` |
| `MapStyle.OUTDOOR` | Hiking and topographic trails | `.DARK` |
| `MapStyle.WINTER` | Ski slopes and winter activities | `.DARK` |
| `MapStyle.TOPO` | General topographic map | `.DARK`, `.PASTEL`, `.TOPOGRAPHIQUE` |
| `MapStyle.DATAVIZ` | Minimalist data visualization | `.DARK`, `.LIGHT` |
| `MapStyle.BASE` | Clean general-purpose map | `.DARK`, `.LIGHT`, `.AI` |
| `MapStyle.BRIGHT` | High-contrast navigation map | `.DARK`, `.LIGHT`, `.PASTEL` |
| `MapStyle.BACKDROP` | Monochrome terrain context | `.DARK`, `.LIGHT` |
| `MapStyle.AQUARELLE` | Artistic watercolor styling | `.DARK`, `.VIVID` |
| `MapStyle.LANDSCAPE` | Light hillshade & landcover | `.DARK`, `.VIVID` |
| `MapStyle.OCEAN` | Bathymetry & seabed depth | `.DARK` |
| `MapStyle.OPENSTREETMAP` | Familiar OSM vector styling | `.DARK` |
| `MapStyle.TONER` | Deprecated — migrate to `MapStyle.BASE` or `MapStyle.STREETS.DARK` | — |

### Language Control & One-Line Helpers
```js
maptilersdk.config.primaryLanguage = maptilersdk.Language.ENGLISH;
map.setLanguage(maptilersdk.Language.AUTO); // AUTO, LOCAL, VISITOR, or ISO code

// Layer helpers accept GeoJSON, URL (GeoJSON/GPX/KML), or MapTiler dataset UUID:
maptilersdk.helpers.addPoint(map, {
  data: pointsGeoJSON, pointColor: '#0084FF', pointRadius: 8,
  cluster: true, showLabel: true, beforeId: 'waterway-label',
});
```
Full SDK references: [sdk-js-map.md](sdk-js-map.md) · [sdk-js-map-styles.md](sdk-js-map-styles.md) · [sdk-js-helpers.md](sdk-js-helpers.md) · [sdk-js-controls.md](sdk-js-controls.md) · [sdk-js-languages.md](sdk-js-languages.md).

---

## 5. Native Mobile SDKs

| Platform | Overview | API Reference |
| :--- | :--- | :--- |
| **iOS (Swift `3.0.0`)** | [mobile-sdks-ios.md](mobile-sdks-ios.md), [weather module](mobile-sdk-ios-modules-weather.md) | [mobile-sdks-ios-api-classes.md](mobile-sdks-ios-api-classes.md) |
| **Android (Kotlin `2.7.0`)** | [mobile-sdks-android.md](mobile-sdks-android.md), [weather module](mobile-sdk-android-modules-weather.md) | [mobile-sdks-android-api-com-maptiler-maptilersdk-map.md](mobile-sdks-android-api-com-maptiler-maptilersdk-map.md) |
| **Flutter** | [mobile-sdks-flutter.md](mobile-sdks-flutter.md) | Search `mobile-sdks-flutter-*.md` |
| **React Native** | [mobile-sdks-react-native.md](mobile-sdks-react-native.md) | Search `mobile-sdks-react-native-*.md` |

### iOS Minimal Map (SwiftUI)
```swift
import SwiftUI
import MapTilerSDK

struct ContentView: View {
    @State private var map = MTMapView(options: MTMapOptions(zoom: 2.0))

    var body: some View {
        MTMapViewContainer(map: map) {}
            .referenceStyle(.streets)
            .styleVariant(.defaultVariant)
            .task { await MTConfig.shared.setAPIKey("YOUR_MAPTILER_API_KEY") }
    }
}
```
> `MTConfig.shared.setAPIKey(_:)` is `async` and MUST be awaited before map tile requests run. For UIKit use `MTMapView(frame:options:referenceStyle:)` inside `viewDidLoad` and `pinToSuperviewEdges()`
> **iOS 3.0:** location tracking moved to the separate `MapTilerSDKLocation` package product. Add it to the app target, `import MapTilerSDKLocation`, then `map.locationManager?.startLocationUpdates()`; map-only apps no longer link `CLLocationManager`..

### Android Minimal Map (Jetpack Compose)
```kotlin
// build.gradle.kts (app): implementation("com.maptiler:maptiler-sdk-kotlin:2.7.0")
// AndroidManifest.xml: INTERNET permission + android:hardwareAccelerated="true"

import com.maptiler.maptilersdk.config.MTConfig
import com.maptiler.maptilersdk.map.*

@Composable
fun MapScreen(context: Context) {
    MTConfig.apiKey = "YOUR_MAPTILER_API_KEY"
    val controller = remember { MTMapViewController(context) }
    MTMapView(
        referenceStyle = MTMapReferenceStyle.STREETS,
        options = MTMapOptions(),
        controller = controller,
        modifier = Modifier.fillMaxSize(),
    )
}
```
> For XML layouts use `MTMapViewClassic` and `mapView.initialize(referenceStyle, options, controller, styleVariant = null)` in `onCreate`.

---

## 6. Cloud REST APIs, On-Premise & Ecosystem Packages

### Cloud & Admin APIs
| Module | Purpose | Key SDK Methods / Reference |
| :--- | :--- | :--- |
| **Geocoding** | Forward, reverse, batch lookup | `geocoding.forward()`, `reverse()`, `batch()` — [cloud-api-geocoding.md](cloud-api-geocoding.md) |
| **Geolocation** | Visitor IP coordinates | `geolocation.info()` — [cloud-api-geolocation.md](cloud-api-geolocation.md) |
| **Elevation** | Point & polyline DEM altitude | `elevation.at()`, `batch()`, `fromLineString()` — [cloud-api-elevation.md](cloud-api-elevation.md) |
| **Static Maps** | Raster PNG/JPEG map URLs | `staticMaps.centered()`, `bounded()`, `automatic()` — [cloud-api-static-maps.md](cloud-api-static-maps.md) |
| **Coordinates** | CRS / EPSG transforms | `coordinates.search()`, `transform()` — [cloud-api-coordinates.md](cloud-api-coordinates.md) |
| **Weather / Maps / Tiles** | Weather overlays, styles, tiles, OGC, routing | [weather](cloud-api-weather.md) · [maps](cloud-api-maps.md) · [tiles](cloud-api-tiles.md) · [other/ogc](cloud-api-other.md) · [routing](cloud-api-routing.md) |
| **Admin & Auth** | Service tokens, tilesets, keys, analytics | [authentication](cloud-api-authentication.md) · [tilesets](cloud-admin-api-tilesets.md) · [api-keys](cloud-admin-api-api-keys.md) |

### On-Premise Infrastructure
- **MapTiler Server:** [Getting Started](on-prem-server-getting-started.md) · [Hosting Data](on-prem-server-hosting-data.md) · [Virtual Tilesets](on-prem-server-virtual-tilesets.md) · [Map Styling](on-prem-server-map-styling.md) · [Geocoding](on-prem-server-geocoding.md)
- **MapTiler Engine CLI:** [Getting Started](on-prem-engine-getting-started-cli.md) · [Input Options](on-prem-engine-input-options.md) · [Output Options](on-prem-engine-output-options.md)

### Ecosystem Packages
| Package | Purpose | Latest Pin |
| :--- | :--- | :--- |
| `@maptiler/sdk` | Core MapTiler Web JS SDK | `v5.0.0` |
| `@maptiler/geosplats` | 3D Gaussian Splatting (WebGPU) | `v1.2.1` |
| `@maptiler/geocoding-control` | Address autocomplete UI control | `v4.1.0` |
| `@maptiler/weather` | Wind, temperature, pressure, radar layers | `v4.0.1` |
| `@maptiler/3d` | glTF / GLB 3D model placement | `v4.0.1` |
| `@maptiler/elevation-profile-control` | Route elevation chart | `v3.0.1` |
| `@maptiler/marker-layout` | Non-colliding DOM marker layout | `v2.0.1` |
| `@maptiler/ar-control` | Web AR 3D terrain | `v3.0.3` |
| `@maptiler/client` | Headless Node.js / browser API client | `v3.4.0` |
| `@maptiler/routing-control` | Route planner UI (`DirectionsControl`), not in the docs version list yet | `v1.0.0` |
| `@maptiler/upload-js` | Browser uploads to MapTiler Cloud (server-side service token) | `1.0.1` |
