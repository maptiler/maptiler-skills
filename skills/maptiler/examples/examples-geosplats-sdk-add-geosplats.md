# Source: https://docs.maptiler.com/geosplats-sdk/examples/add-geosplats/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to add a splat model to your map | Geosplats sdk"
description: "Learn how to load a map using the GeoSplats SDK and add a photorealistic splat model. A splat model offer a modern alternative to 3D meshes, perfect for complex scenes."
---

# How to add a splat model to your map

This example shows how to initialize a map using the MapTiler GeoSplats SDK and add a **splat model** at a specific position. Unlike traditional 3D meshes, splats are based on **Gaussian splatting technology**, using a collection of tiny ellipsoids with varying opacity.

Click the SD/HD button to change the model definition

### NPM module setup

```bash
npm install --save @maptiler/geosplats
```

#### main.js

```js
import '@maptiler/geosplats/dist/maptiler-geosplats.css';

import { SplatModel, Map, config } from "@maptiler/geosplats";

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
  apiKey: config.apiKey,
  container: "map",
  center: [-80.27822, 25.74077],
  zoom: 17.26
});

map.on("load", () => {
  const splatModel = new SplatModel({
    model: "YOUR_MAPTILER_SPLAT_MODEL_ID_HERE",
  });
  map.addSplatModel(splatModel);
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Basic SplatModel Load | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
  <script type="module" src="./main.js"></script>
</body>
</html>
```

#### style.css

```css
body {
  font-family: Inter, sans-serif;
  margin: 0;
  overflow: hidden;
}

#map {
  width: 100%;
  height: 100vh;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">

<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Basic SplatModel Load</title>
  <link rel="stylesheet"
    href="https://cdn.maptiler.com/maptiler-geosplats/v1.2.1/maptiler-geosplats.css">
  <style>
    body {
      font-family: Inter, sans-serif;
      margin: 0;
      overflow: hidden;
    }

    #map {
      width: 100%;
      height: 100vh;
    }
  </style>
</head>

<body>
  <div id="map"></div>
  <script type="module">
    import { SplatModel, Map, config } from "https://cdn.maptiler.com/maptiler-geosplats/v1.2.1/maptiler-geosplats.mjs";

    config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new Map({
      apiKey: config.apiKey,
      container: "map",
      center: [-80.27822, 25.74077],
      zoom: 17.26
    });

    map.on("load", () => {
      const splatModel = new SplatModel({
        model: "YOUR_MAPTILER_SPLAT_MODEL_ID_HERE",
      });
      map.addSplatModel(splatModel);
    });

  </script>
</body>

</html>
```

## High-performance rendering

By using the GeoSplats SDK, you can efficiently render millions of **splats**. Splats are ideal for representing complex scenes that are traditionally difficult to model, such as:

-   Dense vegetation and trees
-   Thin wires and structures
-   Semi-transparent surfaces

The WebGPU API enables efficient rendering of massive 3D datasets. Modern devices (typically 2020 or newer) with hardware acceleration enabled will provide the best high-fidelity experience for your users.

## What are GeoSplats?

GeoSplats are the result of an optimized pipeline that converts raw standard splats (`.ply` files) into a location-aware format. This format supports precise geographic coordinates, fast loading via specialized spatial chunks, and smooth terrain blending.

## Learn more

Check out the [MapTiler GeoSplats SDK JS reference](https://docs.maptiler.com/geosplats-sdk/api)

## Related examples

### [Edit model in custom editor](https://docs.maptiler.com/geosplats-sdk/examples/custom-editor/)

Examples

Build a custom 3D editor to adjust the position, rotation, and scale of splat models and save their properties to a database.

### [Capture events](https://docs.maptiler.com/geosplats-sdk/examples/events/)

Examples

Learn how to capture both global map events and specific splats events like load, update, mouseover, and click.

### [Change basemap](https://docs.maptiler.com/geosplats-sdk/examples/change-basemap/)

Examples

Learn how to dynamically switch between different MapTiler basemaps while maintaining photorealistic 3D splat models in your scene.

### [Opacity and visibility](https://docs.maptiler.com/geosplats-sdk/examples/opacity-visibility/)

Examples

Learn how to dynamically control the transparency and visibility of photorealistic splats objects using the MapTiler GeoSplats SDK.
