# Source: https://docs.maptiler.com/sdk-js/v4-to-v5-migration-guide/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "MapTiler SDK JS v4 to v5 migration guide | JavaScript maps SDK"
description: "Upgrade your app from MapTiler SDK JS v4 to v5."
---

# MapTiler SDK JS v4 to v5 migration guide

MapTiler SDK JS v5 is built on MapLibre GL JS v6, loads as an ES module, and comes with a new marker. Everyone upgrading needs to update how the SDK loads. The other sections only apply if your app uses the features they describe. For the full list of changes, see the [changelog](https://github.com/maptiler/maptiler-sdk-js/blob/main/CHANGELOG.md).

## Before you upgrade

-   **WebGL2:** The map requires [WebGL2](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API) and doesn’t start in browsers or devices without it.
-   **Content Security Policy:** If your site sets one, the map worker needs to be allowed. Add `worker-src 'self' blob: https://cdn.maptiler.com;`. If you can’t allow `blob:`, bundle the worker with your app or host it yourself.

## Update the SDK

Follow the steps for how your app loads the SDK: from npm or from the CDN.

### npm

Update the package:

```bash
npm install @maptiler/sdk@^5.0.0
```

In v5, the map runs its background worker from separate files. By default, the SDK loads them from the MapTiler CDN, which works with any bundler. To bundle the worker with your app instead (e.g. for offline use or a strict Content Security Policy), import the helper for your bundler once, before you create a map:

-   **Vite:**
    
    ```js
    import "@maptiler/sdk/vite-worker";
    import { Map } from "@maptiler/sdk";
    ```
    
    For the dev server, also exclude the helper from dependency pre-bundling in `vite.config.ts`: `optimizeDeps: { exclude: ["@maptiler/sdk/vite-worker"] }`.
    
-   **webpack 5 or rspack:**
    
    ```js
    import "@maptiler/sdk/webpack-worker";
    import { Map } from "@maptiler/sdk";
    ```
    
-   **Next.js:** Wrap your config in `next.config.mjs`, and import the helper in the client component that creates the map:
    
    ```js
    // next.config.mjs
    import { withMaptilerWorker } from "@maptiler/sdk/next";
    
    export default withMaptilerWorker({
      // your Next.js config
    });
    ```
    
    ```js
    // client component
    "use client";
    import "@maptiler/sdk/next-worker";
    import { Map } from "@maptiler/sdk";
    ```
    

### CDN

Import the SDK from the ES module build in a `<script type="module">`, instead of loading the UMD build in the `<head>`.

Before (v4):

```html
<head>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.css" rel="stylesheet" />
  <script src="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.umd.min.js"></script>
</head>
<body>
  <div id="map"></div>
  <script>
    maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
    const map = new maptilersdk.Map({
      container: "map",
      style: maptilersdk.MapStyle.STREETS,
    });
  </script>
</body>
```

After (v5):

```html
<head>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
</head>
<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";

    maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
    const map = new maptilersdk.Map({
      container: "map",
      style: maptilersdk.MapStyle.STREETS,
    });
  </script>
</body>
```

The UMD build (`maptiler-sdk.umd.min.js`) is still available. If you host either build yourself, serve `maplibre-gl-worker.mjs` and `maplibre-gl-shared.mjs` from the same folder.

## Update your markers

In v5, `Marker` is the new MapTiler marker. It’s built on the MapLibre marker, so most of your marker code keeps working, but a few options changed. You can keep the old marker for now, or switch to the new one.

### Keep the old marker for now

The plain MapLibre marker is still available as `MarkerMLGL`. It accepts the same options and methods as the v4 `Marker`, so renaming the class is enough to upgrade without changing your marker code:

```js
// CDN
const marker = new maptilersdk.MarkerMLGL({ color: "#FF0000" })
  .setLngLat([14.42076, 50.08804])
  .addTo(map);
```

```js
// npm
import { MarkerMLGL } from "@maptiler/sdk";

const marker = new MarkerMLGL({ color: "#FF0000" })
  .setLngLat([14.42076, 50.08804])
  .addTo(map);
```

### Switch to the new marker

**Add and remove markers through the map.** `marker.addTo(map)` still works, but it’s deprecated. Use `map.addMarker()`, so the marker takes part in collision handling and follows the style’s colors. To remove a marker, pass its `id` to `map.removeMarker()`. Popups work as before.

```js
// Before (v4)
const marker = new maptilersdk.Marker()
  .setLngLat([14.42076, 50.08804])
  .setPopup(new maptilersdk.Popup().setText("Hello world!"))
  .addTo(map);

marker.remove();
```

```js
// After (v5)
const marker = new maptilersdk.Marker()
  .setLngLat([14.42076, 50.08804])
  .setPopup(new maptilersdk.Popup().setText("Hello world!"));

map.addMarker(marker);

map.removeMarker(marker.id);
```

**Replace `color`.** The `color` option is replaced by `innerColor`, `outerColor`, `contentColor`, and `outlineColor`. If you leave them out, the marker takes its colors from the map style.

```js
// Before (v4)
new maptilersdk.Marker({ color: "#FF0000" });

// After (v5)
new maptilersdk.Marker({ innerColor: "#FF0000" });
```

**Scale and rotation.** `scale` is now a 2D vector, `[x, y]`. `setRotation()` rotates the marker’s shape, not its whole container.

```js
// Before (v4)
new maptilersdk.Marker({ scale: 1.5 });

// After (v5)
new maptilersdk.Marker({ scale: [1.5, 1.5] });
```

👉 [Explore everything the new marker can do](https://docs.maptiler.com/sdk-js/api/markers/#marker)

## MapLibre GL JS v6 changes

These changes come from MapLibre GL JS v6. Below are the ones you’re most likely to hit. For the full list, see the [MapLibre v5 to v6 migration guide](https://maplibre.org/maplibre-gl-js/docs/guides/v5-to-v6-migration-guide/).

### Missing images

A `styleimagemissing` listener can no longer provide the missing image with `map.addImage()`. Use `map.setMissingStyleImageResolver()` instead. The resolver gets the image `id` directly, and it can be async. The `styleimagemissing` event still fires for images that stay missing.

```js
// Before (v4)
map.on("styleimagemissing", (e) => {
  map.addImage(e.id, generateImage(e.id));
});

// After (v5)
map.setMissingStyleImageResolver(async (id) => {
  const image = await map.loadImage(`/icons/${id}.png`);
  if (!map.hasImage(id)) {
    map.addImage(id, image.data);
  }
});
```

### Nested GeoJSON properties

Nested objects and arrays in GeoJSON feature properties now stay objects in events and `queryRenderedFeatures()` results, instead of becoming JSON strings. Remove any `JSON.parse()` on them, because it now throws an error.

```js
// Before (v4)
map.on("click", "my-layer", (e) => {
  const metadata = JSON.parse(e.features[0].properties.metadata);
});

// After (v5)
map.on("click", "my-layer", (e) => {
  const metadata = e.features[0].properties.metadata;
});
```

### Custom WebGL layers

If you use custom layers (`CustomLayerInterface`), make sure your code works with WebGL2. For example, use the built-in WebGL2 features instead of WebGL1 extensions such as `OES_vertex_array_object`, which aren’t available.

## Other changes

-   **`rtlTextPlugin` option removed:** MapLibre now displays right-to-left text natively, so remove the option from your map settings.
-   **MapLibre classes:** `Popup`, controls, sources, and handlers now come directly from MapLibre instead of SDK wrapper classes. They work with the SDK map as before.
-   **`ml-types` removed:** Import types from `@maptiler/sdk` instead.
-   **Geolocate control:** `MaptilerGeolocateControl` now fires a MapLibre `GeolocateEvent` instead of a DOM `Event` for `trackuserlocationend`.
-   **Typed events:** SDK events (e.g. `ready`, `loadWithTerrain`, `projection.change`) and layer events are now typed in `on()`, `once()`, `off()`, and `fire()`. This doesn’t break existing code, but TypeScript may now flag wrong event names or listener types.

## Get help

-   Browse the updated [SDK JS examples](https://docs.maptiler.com/sdk-js/examples/).
-   Ask questions or report issues in the [SDK repository on GitHub](https://github.com/maptiler/maptiler-sdk-js).
-   [Contact support](https://docs.maptiler.com/support/requests/).
