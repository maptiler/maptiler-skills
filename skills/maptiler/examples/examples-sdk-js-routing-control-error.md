# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-error/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing error message and notification component | Routing control | JavaScript maps SDK"
description: "Display map routing API error notifications and fallback alerts."
---

# Routing error message and notification component

Render accessible error notifications using `<maptiler-routing-error>` from the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) over a MapTiler map.

This component maps MapTiler Routing API error codes (such as `MT_PATH_NOT_FOUND` or `MT_CANNOT_FIND_LOCATION`) into user-friendly localized messages when a route cannot be found between locations.

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/routing-control
```

#### main.js

```js
import { Map, MapStyle, config, Marker } from "@maptiler/sdk";
import "@maptiler/sdk/dist/maptiler-sdk.css";
import "@maptiler/routing-control";
import "@maptiler/routing-control/style.css";

config.apiKey = "YOUR_MAPTILER_API_KEY";
const map = new Map({
  container: "map",
  style: MapStyle.OCEAN,
  center: [24.52, 37.71],
  zoom: 8,
});

const athens = [23.7275, 37.9838];
const mykonos = [25.3289, 37.4467];

new Marker({ color: "#3170fe" }).setLngLat(athens).addTo(map);
new Marker({ color: "#ef4444" }).setLngLat(mykonos).addTo(map);
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing error message and notification component</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Athens → Mykonos</h4>
      <p>Attempted driving route between Greek mainland and Aegean island:</p>
      <maptiler-routing-error code="MT_PATH_NOT_FOUND"></maptiler-routing-error>
    </div>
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
.panel {
  position: absolute;
  top: 15px;
  left: 15px;
  z-index: 1;
  background: rgba(255, 255, 255, 0.95);
  padding: 16px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-width: 360px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
.panel h4 {
  margin: 0;
  font-size: 14px;
  color: #334155;
}
.panel p {
  margin: 0;
  font-size: 13px;
  color: #64748b;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Routing error message and notification component</title>
    <script type="importmap">
      {
        "imports": {
          "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs",
          "@maptiler/routing-control": "https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/shared.cdn.mjs"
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
      .panel {
        position: absolute;
        top: 15px;
        left: 15px;
        z-index: 1;
        background: rgba(255, 255, 255, 0.95);
        padding: 16px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        display: flex;
        flex-direction: column;
        gap: 12px;
        max-width: 360px;
        font-family:
          -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      }
      .panel h4 {
        margin: 0;
        font-size: 14px;
        color: #334155;
      }
      .panel p {
        margin: 0;
        font-size: 13px;
        color: #64748b;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Athens → Mykonos</h4>
      <p>Attempted driving route between Greek mainland and Aegean island:</p>
      <maptiler-routing-error code="MT_PATH_NOT_FOUND"></maptiler-routing-error>
    </div>

    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import "@maptiler/routing-control";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.OCEAN,
        center: [24.52, 37.71],
        zoom: 8,
      });

      const athens = [23.7275, 37.9838];
      const mykonos = [25.3289, 37.4467];

      new maptilersdk.Marker({ color: "#3170fe" }).setLngLat(athens).addTo(map);
      new maptilersdk.Marker({ color: "#ef4444" }).setLngLat(mykonos).addTo(map);
    </script>
  </body>
</html>
```

## Learn more

Check out the [Routing control JS module reference](https://docs.maptiler.com/sdk-js/modules/routing/)

## Related examples

### [Add routing control](https://docs.maptiler.com/sdk-js/examples/routing-control-simple/)

Examples

Add interactive route planning to your MapTiler map.

### [Routing skeleton loading](https://docs.maptiler.com/sdk-js/examples/routing-control-skeleton/)

Examples

Display animated skeleton loading placeholders while calculating routes.

### [Routing buttons](https://docs.maptiler.com/sdk-js/examples/routing-control-button/)

Examples

Style interactive routing buttons and button sets for map navigation.
