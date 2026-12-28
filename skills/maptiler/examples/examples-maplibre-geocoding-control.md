# Source: https://docs.maptiler.com/maplibre/examples/geocoding-control/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Geocoding with MapLibre GL JS | Geocoding | Maplibre gl js"
description: "Add a geocoding control to search places in MapLibre maps."
---

# Geocoding with MapLibre GL JS

In this tutorial, you will learn how to add a geocoding control to the MapLibre GL JS map. Geocoding control will enable map users to search places on the map.

### NPM module setup

```bash
npm install --save maplibre-gl @maptiler/geocoding-control
```

#### main.js

```js
import * as maplibregl from "maplibre-gl";
import { setWorkerUrl } from "maplibre-gl";
import workerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url";
import { GeocodingControl } from "@maptiler/geocoding-control/maplibregl";
import "maplibre-gl/dist/maplibre-gl.css";

setWorkerUrl(workerUrl);

const key = "YOUR_MAPTILER_API_KEY";

const map = new maplibregl.Map({
  container: "map", // id of HTML container element
  style: `https://api.maptiler.com/maps/streets-v4/style.json?key=${key}`,
});

const gc = new GeocodingControl({ apiKey: key, maplibregl });
map.addControl(gc, "top-left");
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Geocoding with MapLibre GL JS | NPM example</title>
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
    <title>Geocoding in MapLibre GL JS</title>
    <link
      href="https://unpkg.com/maplibre-gl@v6.11.2/dist/maplibre-gl.css"
      rel="stylesheet"
    />
    <script type="importmap">
      {
        "imports": {
          "maplibre-gl": "https://unpkg.com/maplibre-gl@v6.11.2/dist/maplibre-gl.mjs",
          "lit": "https://esm.sh/lit@3.3.3",
          "lit/": "https://esm.sh/lit@3.3.3/",
          "@turf/helpers": "https://esm.sh/@turf/helpers@7.4.0",
          "@turf/union": "https://esm.sh/@turf/union@7.4.0",
          "@turf/clone": "https://esm.sh/@turf/clone@7.4.0",
          "@turf/bbox": "https://esm.sh/@turf/bbox@7.4.0",
          "@turf/difference": "https://esm.sh/@turf/difference@7.4.0",
          "@turf/flatten": "https://esm.sh/@turf/flatten@7.4.0",
          "geo-coordinates-parser": "https://esm.sh/geo-coordinates-parser@1.7.4"
        }
      }
    </script>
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
      import * as maplibregl from "maplibre-gl";
      import { GeocodingControl } from "https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maplibregl.js";

      const key = "YOUR_MAPTILER_API_KEY";

      const map = new maplibregl.Map({
        container: "map", // id of HTML container element
        style: `https://api.maptiler.com/maps/streets-v4/style.json?key=${key}`,
      });

      const gc = new GeocodingControl({ apiKey: key, maplibregl });
      map.addControl(gc, "top-left");
    </script>
  </body>
</html>
```

## Geocoding on-prem with MapTiler Server

You can utilize the geocoding capabilities within your on-prem installation of [MapTiler Server](https://www.maptiler.com/server/). This feature allows you to search for addresses and locations without an internet connection. Please take a look at the [MapTiler Server API documentation](https://docs.maptiler.com/server/api/reference/) for a comprehensive understanding of all the available options the [Geocoding API](https://docs.maptiler.com/server/api/geocoding/) provides.
