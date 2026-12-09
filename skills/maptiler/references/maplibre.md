# Source: https://docs.maptiler.com/maplibre/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "MapLibre GL JS with MapTiler maps | Maplibre gl js"
description: "Learn to display MapTiler maps using MapLibre GL JS."
---

# MapLibre GL JS with MapTiler maps

[MapLibre GL JS](https://maplibre.org/maplibre-gl-js/docs/) is a open-source TypeScript library that uses WebGL to render interactive maps from vector tiles in a browser. Great performance due to GPU-accelerated vector tile rendering.

For a better developer experience and easier integration with MapTiler [maps](https://www.maptiler.com/maps/) and [API services](https://docs.maptiler.com/cloud/api/reference/), it is best to use the [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/). MapTiler SDK JS uses MapLibre as its main engine but extends it with more features.

## Get started

This is the way to use your MapTiler maps in MapLibre GL JS. The following code block demonstrates how to display a MapTiler map in MapLibre GL JS.

### NPM module setup

```bash
npm install --save maplibre-gl
```

#### main.js

```js
import { Map, setWorkerUrl } from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";
import workerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url";

setWorkerUrl(workerUrl);

const key = "YOUR_MAPTILER_API_KEY";

const map = new Map({
  container: "map", // container id
  style: `https://api.maptiler.com/maps/streets-v4/style.json?key=${key}`, // style URL
  center: [0, 0], // starting position [lng, lat]
  zoom: 1, // starting zoom
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>How to use MapLibre GL JS | NPM example</title>
    <link rel="stylesheet" href="./style.css" />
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
  margin: 0;
  padding: 0;
}

#map {
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100%;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Display a map</title>
    <link
      href="https://unpkg.com/maplibre-gl@v6.11.2/dist/maplibre-gl.css"
      rel="stylesheet"
    />
    <style>
      body {
        margin: 0;
        padding: 0;
      }

      #map {
        position: absolute;
        top: 0;
        bottom: 0;
        width: 100%;
      }
    </style>
  </head>

  <body>
    <div id="map"></div>
    <script type="module">
      import * as maplibregl from "https://unpkg.com/maplibre-gl@v6.11.2/dist/maplibre-gl.mjs";

      const key = "YOUR_MAPTILER_API_KEY";

      const map = new maplibregl.Map({
        container: "map", // container id
        style: `https://api.maptiler.com/maps/streets-v4/style.json?key=${key}`, // style URL
        center: [0, 0], // starting position [lng, lat]
        zoom: 1, // starting zoom
      });
    </script>
  </body>
</html>
```

## Learn more

Check out the [How to migrate/switch from MapLibre to MapTiler](https://docs.maptiler.com/sdk-js/examples/switch-from-maplibre/) tutorial.

Unlock your MapLibre mapping potential now! Look at the [MapLibre GL JS examples](https://docs.maptiler.com/maplibre/examples/) we have prepared.

Check out the more than 250 [MapTiler SDK examples](https://docs.maptiler.com/sdk-js/examples/)
