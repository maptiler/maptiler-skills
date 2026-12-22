# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-with-geocoding/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add place search next to the routing control | Routing control | Geocoding | JavaScript maps SDK"
description: "Combine place search and route planning on one map."
---

# Add place search next to the routing control

Combine the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) with the [Geocoding control](https://docs.maptiler.com/sdk-js/modules/geocoding/), so that users can search for places on the map and plan routes between them.

Add the routing control first, then the geocoding control to the same corner of the map. The search field and the button that opens the route panel then share a row, with the button on the outer side. In a bottom corner, the map stacks its controls the other way round, so add the geocoding control before the routing control.

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/geocoding-control @maptiler/routing-control
```

#### main.js

```js
import { Map, MapStyle, config } from "@maptiler/sdk";
import "@maptiler/sdk/dist/maptiler-sdk.css";
import { DirectionsControl } from "@maptiler/routing-control/directions";
import "@maptiler/routing-control/style.css";
import { GeocodingControl } from "@maptiler/geocoding-control/maptilersdk";

config.apiKey = "YOUR_MAPTILER_API_KEY";
const map = new Map({
  container: "map",
  style: MapStyle.STREETS,
  center: [16.3725, 48.2083],
  zoom: 12,
});

// Add the routing control first, then the geocoding control to the same corner,
// so that the search field and the button that opens the route panel share a row
const routing = new DirectionsControl();
map.addControl(routing, "top-right");

const geocoding = new GeocodingControl();
map.addControl(geocoding, "top-right");
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing control with geocoding control</title>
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
html,
body {
  margin: 0;
  padding: 0;
  height: 100%;
}
body {
  display: flex;
}
#map {
  flex: 1 1 auto;
  min-width: 0;
  height: 100%;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Routing control with geocoding control</title>
    <script type="importmap">
      {
        "imports": {
          "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs",
          "@maptiler/geocoding-control/maptilersdk": "https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.cdn.mjs",
          "@maptiler/routing-control/directions": "https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/directions.cdn.mjs"
        }
      }
    </script>
    <link
      href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css"
      rel="stylesheet"
    />
    <link
      href="https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/style.css"
      rel="stylesheet"
    />
    <style>
      html,
      body {
        margin: 0;
        padding: 0;
        height: 100%;
      }
      body {
        display: flex;
      }
      #map {
        flex: 1 1 auto;
        min-width: 0;
        height: 100%;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>
    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import { GeocodingControl } from "@maptiler/geocoding-control/maptilersdk";
      import { DirectionsControl } from "@maptiler/routing-control/directions";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS,
        center: [16.3725, 48.2083],
        zoom: 12,
      });

      // Add the routing control first, then the geocoding control to the same corner,
      // so that the search field and the button that opens the route panel share a row
      const routing = new DirectionsControl();
      map.addControl(routing, "top-right");

      const geocoding = new GeocodingControl();
      map.addControl(geocoding, "top-right");
    </script>
  </body>
</html>
```

## Learn more

Check out the [Routing control JS module reference](https://docs.maptiler.com/sdk-js/modules/routing/) and the [Geocoding control JS module reference](https://docs.maptiler.com/sdk-js/modules/geocoding/).

## Related examples

### [Add routing control](https://docs.maptiler.com/sdk-js/examples/routing-control-simple/)

Examples

Add interactive route planning to your MapTiler map.

### [Routing in map corner](https://docs.maptiler.com/sdk-js/examples/routing-control-in-map-corner/)

Examples

Display route planning and navigation control inside a map corner.

### [Geocoding control](https://docs.maptiler.com/sdk-js/examples/geocoder-component/)

Tutorials

Search for places using the map geocoding control component.

### [Left sidebar routing](https://docs.maptiler.com/sdk-js/examples/routing-control-sidebar-left/)

Examples

Dock route planning sidebar on left map edge.
