# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-button/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing control navigation button components | Routing control | JavaScript maps SDK"
description: "Style interactive routing buttons and button sets for map navigation."
---

# Routing control navigation button components

Use `<maptiler-routing-button>` and `<maptiler-routing-button-set>` Web Components from the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) to build modular trip planning and navigation interfaces over a MapTiler map.

This example displays an interactive travel mode selector. Clicking each button triggers a route calculation using `routing.directionsGet` and renders the path with `helpers.addPolyline`.

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/routing-control
```

#### main.js

```js
import { Map, MapStyle, config, helpers, routing, Marker } from "@maptiler/sdk";
import "@maptiler/sdk/dist/maptiler-sdk.css";
import "@maptiler/routing-control";
import "@maptiler/routing-control/style.css";

config.apiKey = "YOUR_MAPTILER_API_KEY";
const map = new Map({
  container: "map",
  style: MapStyle.STREETS.PASTEL,
  center: [3.19, 49.05],
  zoom: 8,
});

const paris = [2.3522, 48.8566];
const reims = [4.0317, 49.2583];

new Marker({ color: "#3170fe" }).setLngLat(paris).addTo(map);
new Marker({ color: "#ef4444" }).setLngLat(reims).addTo(map);

let currentLayerIds = null;
const routeInfo = document.getElementById("route-info");

async function updateRoute(profile) {
  routeInfo.textContent = "Calculating " + profile + " route...";
  try {
    const res = await routing.directionsGet({
      locations: [
        { lon: paris[0], lat: paris[1] },
        { lon: reims[0], lat: reims[1] },
      ],
      profile: profile,
    });

    const route = res.route;
    const coordinates = route.legs.flatMap((leg) => leg.geometry);

    if (currentLayerIds) {
      map.removeLayer(currentLayerIds.polylineLayerId);
      if (currentLayerIds.polylineOutlineLayerId) {
        map.removeLayer(currentLayerIds.polylineOutlineLayerId);
      }
      map.removeSource(currentLayerIds.polylineSourceId);
    }

    currentLayerIds = await helpers.addPolyline(map, {
      data: {
        type: "Feature",
        properties: {},
        geometry: { type: "LineString", coordinates },
      },
      lineColor: "#3170fe",
      lineWidth: 5,
      outline: true,
      outlineColor: "#ffffff",
      outlineWidth: 2,
    });

    const km = route.summary.totalLength.toFixed(1);
    const hours = Math.floor(route.summary.totalTime / 3600);
    const mins = Math.round((route.summary.totalTime % 3600) / 60);
    const timeStr = hours > 0 ? `${hours} h ${mins} min` : `${mins} min`;
    routeInfo.textContent = `Distance: ${km} km | Time: ${timeStr}`;
  } catch (err) {
    routeInfo.textContent = "Route unavailable for this mode.";
  }
}

map.on("load", () => {
  updateRoute("car");

  const buttons = document.querySelectorAll("#mode-buttons maptiler-routing-button");
  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      buttons.forEach((b) => b.removeAttribute("selected"));
      btn.setAttribute("selected", "");
      updateRoute(btn.getAttribute("data-profile"));
    });
  });
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing control navigation button components</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Travel mode: Paris → Reims</h4>
      <maptiler-routing-button-set id="mode-buttons">
        <maptiler-routing-button data-profile="car" selected>Car</maptiler-routing-button>
        <maptiler-routing-button data-profile="bicycle">Bicycle</maptiler-routing-button>
        <maptiler-routing-button data-profile="pedestrian">Walk</maptiler-routing-button>
      </maptiler-routing-button-set>
      <p id="route-info">Calculating route...</p>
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
  padding: 12px 16px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  display: flex;
  flex-direction: column;
  gap: 10px;
  max-width: 340px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
.panel h4 {
  margin: 0;
  font-size: 14px;
  color: #334155;
}
#route-info {
  font-size: 13px;
  color: #475569;
  margin: 0;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Routing control navigation button components</title>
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
        padding: 12px 16px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        display: flex;
        flex-direction: column;
        gap: 10px;
        max-width: 340px;
        font-family:
          -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      }
      .panel h4 {
        margin: 0;
        font-size: 14px;
        color: #334155;
      }
      #route-info {
        font-size: 13px;
        color: #475569;
        margin: 0;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Travel mode: Paris → Reims</h4>
      <maptiler-routing-button-set id="mode-buttons">
        <maptiler-routing-button data-profile="car" selected>Car</maptiler-routing-button>
        <maptiler-routing-button data-profile="bicycle">Bicycle</maptiler-routing-button>
        <maptiler-routing-button data-profile="pedestrian">Walk</maptiler-routing-button>
      </maptiler-routing-button-set>
      <p id="route-info">Calculating route...</p>
    </div>

    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import "@maptiler/routing-control";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS.PASTEL,
        center: [3.19, 49.05],
        zoom: 8,
      });

      const paris = [2.3522, 48.8566];
      const reims = [4.0317, 49.2583];

      new maptilersdk.Marker({ color: "#3170fe" }).setLngLat(paris).addTo(map);
      new maptilersdk.Marker({ color: "#ef4444" }).setLngLat(reims).addTo(map);

      let currentLayerIds = null;
      const routeInfo = document.getElementById("route-info");

      async function updateRoute(profile) {
        routeInfo.textContent = "Calculating " + profile + " route...";
        try {
          const res = await maptilersdk.routing.directionsGet({
            locations: [
              { lon: paris[0], lat: paris[1] },
              { lon: reims[0], lat: reims[1] },
            ],
            profile: profile,
          });

          const route = res.route;
          const coordinates = route.legs.flatMap((leg) => leg.geometry);

          if (currentLayerIds) {
            map.removeLayer(currentLayerIds.polylineLayerId);
            if (currentLayerIds.polylineOutlineLayerId) {
              map.removeLayer(currentLayerIds.polylineOutlineLayerId);
            }
            map.removeSource(currentLayerIds.polylineSourceId);
          }

          currentLayerIds = await maptilersdk.helpers.addPolyline(map, {
            data: {
              type: "Feature",
              properties: {},
              geometry: { type: "LineString", coordinates },
            },
            lineColor: "#3170fe",
            lineWidth: 5,
            outline: true,
            outlineColor: "#ffffff",
            outlineWidth: 2,
          });

          const km = route.summary.totalLength.toFixed(1);
          const hours = Math.floor(route.summary.totalTime / 3600);
          const mins = Math.round((route.summary.totalTime % 3600) / 60);
          const timeStr = hours > 0 ? `${hours} h ${mins} min` : `${mins} min`;
          routeInfo.textContent = `Distance: ${km} km | Time: ${timeStr}`;
        } catch (err) {
          routeInfo.textContent = "Route unavailable for this mode.";
        }
      }

      map.on("load", () => {
        updateRoute("car");

        const buttons = document.querySelectorAll("#mode-buttons maptiler-routing-button");
        buttons.forEach((btn) => {
          btn.addEventListener("click", () => {
            buttons.forEach((b) => b.removeAttribute("selected"));
            btn.setAttribute("selected", "");
            updateRoute(btn.getAttribute("data-profile"));
          });
        });
      });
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

### [Routing dropdowns](https://docs.maptiler.com/sdk-js/examples/routing-control-dropdown/)

Examples

Create custom route options dropdown menus and select controls.

### [Routing toggle](https://docs.maptiler.com/sdk-js/examples/routing-control-toggle/)

Examples

Toggle navigation preferences and map layer options with switches.
