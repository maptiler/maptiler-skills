# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-toggle/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing control toggle switch component | Routing control | JavaScript maps SDK"
description: "Toggle navigation preferences and map layer options with switches."
---

# Routing control toggle switch component

Control map route parameters and avoidances using `<maptiler-routing-toggle>` switches from the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) over a MapTiler map.

This example demonstrates how flipping switches dynamically updates avoidance constraints (tolls, highways) and recalculates the road path.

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
  center: [10.09, 45.45],
  zoom: 8.5,
});

const milan = [9.19, 45.4642];
const verona = [10.9916, 45.4384];

new Marker({ color: "#3170fe" }).setLngLat(milan).addTo(map);
new Marker({ color: "#ef4444" }).setLngLat(verona).addTo(map);

const tollToggle = document.getElementById("toll-toggle");
const highwayToggle = document.getElementById("highway-toggle");
const tollRow = document.getElementById("toll-row");
const highwayRow = document.getElementById("highway-row");
const routeInfo = document.getElementById("route-info");
let currentLayerIds = null;
let currentAbortController = null;

async function updateRoute() {
  const avoidances = {};
  if (tollToggle.checked) avoidances.tolls = true;
  if (highwayToggle.checked) avoidances.highway = true;

  const activeTags = [];
  if (tollToggle.checked) activeTags.push("no tolls");
  if (highwayToggle.checked) activeTags.push("no motorways");
  const tagStr = activeTags.length > 0 ? ` (${activeTags.join(", ")})` : " (fastest)";

  routeInfo.textContent = `Calculating route${tagStr}...`;

  if (currentAbortController) {
    currentAbortController.abort();
  }
  currentAbortController = new AbortController();
  const signal = currentAbortController.signal;

  try {
    const res = await routing.directionsPost(
      {
        locations: [
          { lon: milan[0], lat: milan[1] },
          { lon: verona[0], lat: verona[1] },
        ],
        profile: "car",
        profileOptions: {
          avoidances,
        },
      },
      { fetchExtras: { signal } },
    );

    if (signal.aborted) return;

    const route = res.route;
    const coordinates = route.legs.flatMap((leg) => leg.geometry);

    if (currentLayerIds) {
      if (map.getLayer(currentLayerIds.polylineLayerId)) {
        map.removeLayer(currentLayerIds.polylineLayerId);
      }
      if (
        currentLayerIds.polylineOutlineLayerId &&
        map.getLayer(currentLayerIds.polylineOutlineLayerId)
      ) {
        map.removeLayer(currentLayerIds.polylineOutlineLayerId);
      }
      if (map.getSource(currentLayerIds.polylineSourceId)) {
        map.removeSource(currentLayerIds.polylineSourceId);
      }
    }

    currentLayerIds = await helpers.addPolyline(map, {
      data: {
        type: "Feature",
        properties: {},
        geometry: { type: "LineString", coordinates },
      },
      lineColor: "#2563eb",
      lineWidth: 5,
      outline: true,
      outlineColor: "#ffffff",
      outlineWidth: 2,
    });

    const km = route.summary.totalLength.toFixed(1);
    const hours = Math.floor(route.summary.totalTime / 3600);
    const mins = Math.round((route.summary.totalTime % 3600) / 60);
    const timeStr = hours > 0 ? `${hours} h ${mins} min` : `${mins} min`;
    routeInfo.textContent = `Distance: ${km} km | Time: ${timeStr}${tagStr}`;
  } catch (err) {
    if (err.name === "AbortError") return;
    routeInfo.textContent = "Route calculation failed.";
  }
}

[tollToggle, highwayToggle].forEach((toggle) => {
  toggle.addEventListener("change", updateRoute);
});

tollRow.addEventListener("click", (e) => {
  if (e.target !== tollToggle) {
    tollToggle.checked = !tollToggle.checked;
    updateRoute();
  }
});

highwayRow.addEventListener("click", (e) => {
  if (e.target !== highwayToggle) {
    highwayToggle.checked = !highwayToggle.checked;
    updateRoute();
  }
});

map.on("load", () => {
  updateRoute();
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing control toggle switch component</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Route options: Milan → Verona</h4>
      <div class="toggle-row" id="toll-row">
        <maptiler-routing-toggle id="toll-toggle"></maptiler-routing-toggle>
        <span>Avoid toll roads</span>
      </div>
      <div class="toggle-row" id="highway-row">
        <maptiler-routing-toggle id="highway-toggle"></maptiler-routing-toggle>
        <span>Avoid motorways</span>
      </div>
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
  top: 10px;
  left: 10px;
  z-index: 1;
  background: #ffffff;
  padding: 14px 16px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.15);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  display: flex;
  flex-direction: column;
  gap: 10px;
  min-width: 250px;
}
.panel h4 {
  margin: 0;
  font-size: 14px;
  color: #1e293b;
}
.toggle-row {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
  color: #334155;
  cursor: pointer;
  user-select: none;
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
    <title>Routing control toggle switch component</title>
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
        top: 10px;
        left: 10px;
        z-index: 1;
        background: #ffffff;
        padding: 14px 16px;
        border-radius: 8px;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.15);
        font-family:
          -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        display: flex;
        flex-direction: column;
        gap: 10px;
        min-width: 250px;
      }
      .panel h4 {
        margin: 0;
        font-size: 14px;
        color: #1e293b;
      }
      .toggle-row {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 13px;
        color: #334155;
        cursor: pointer;
        user-select: none;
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
      <h4>Route options: Milan → Verona</h4>
      <div class="toggle-row" id="toll-row">
        <maptiler-routing-toggle id="toll-toggle"></maptiler-routing-toggle>
        <span>Avoid toll roads</span>
      </div>
      <div class="toggle-row" id="highway-row">
        <maptiler-routing-toggle id="highway-toggle"></maptiler-routing-toggle>
        <span>Avoid motorways</span>
      </div>
      <p id="route-info">Calculating route...</p>
    </div>

    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import "@maptiler/routing-control";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS.PASTEL,
        center: [10.09, 45.45],
        zoom: 8.5,
      });

      const milan = [9.19, 45.4642];
      const verona = [10.9916, 45.4384];

      new maptilersdk.Marker({ color: "#3170fe" }).setLngLat(milan).addTo(map);
      new maptilersdk.Marker({ color: "#ef4444" }).setLngLat(verona).addTo(map);

      const tollToggle = document.getElementById("toll-toggle");
      const highwayToggle = document.getElementById("highway-toggle");
      const tollRow = document.getElementById("toll-row");
      const highwayRow = document.getElementById("highway-row");
      const routeInfo = document.getElementById("route-info");
      let currentLayerIds = null;
      let currentAbortController = null;

      async function updateRoute() {
        const avoidances = {};
        if (tollToggle.checked) avoidances.tolls = true;
        if (highwayToggle.checked) avoidances.highway = true;

        const activeTags = [];
        if (tollToggle.checked) activeTags.push("no tolls");
        if (highwayToggle.checked) activeTags.push("no motorways");
        const tagStr = activeTags.length > 0 ? ` (${activeTags.join(", ")})` : " (fastest)";

        routeInfo.textContent = `Calculating route${tagStr}...`;

        if (currentAbortController) {
          currentAbortController.abort();
        }
        currentAbortController = new AbortController();
        const signal = currentAbortController.signal;

        try {
          const res = await maptilersdk.routing.directionsPost(
            {
              locations: [
                { lon: milan[0], lat: milan[1] },
                { lon: verona[0], lat: verona[1] },
              ],
              profile: "car",
              profileOptions: {
                avoidances,
              },
            },
            { fetchExtras: { signal } },
          );

          if (signal.aborted) return;

          const route = res.route;
          const coordinates = route.legs.flatMap((leg) => leg.geometry);

          if (currentLayerIds) {
            if (map.getLayer(currentLayerIds.polylineLayerId)) {
              map.removeLayer(currentLayerIds.polylineLayerId);
            }
            if (
              currentLayerIds.polylineOutlineLayerId &&
              map.getLayer(currentLayerIds.polylineOutlineLayerId)
            ) {
              map.removeLayer(currentLayerIds.polylineOutlineLayerId);
            }
            if (map.getSource(currentLayerIds.polylineSourceId)) {
              map.removeSource(currentLayerIds.polylineSourceId);
            }
          }

          currentLayerIds = await maptilersdk.helpers.addPolyline(map, {
            data: {
              type: "Feature",
              properties: {},
              geometry: { type: "LineString", coordinates },
            },
            lineColor: "#2563eb",
            lineWidth: 5,
            outline: true,
            outlineColor: "#ffffff",
            outlineWidth: 2,
          });

          const km = route.summary.totalLength.toFixed(1);
          const hours = Math.floor(route.summary.totalTime / 3600);
          const mins = Math.round((route.summary.totalTime % 3600) / 60);
          const timeStr = hours > 0 ? `${hours} h ${mins} min` : `${mins} min`;
          routeInfo.textContent = `Distance: ${km} km | Time: ${timeStr}${tagStr}`;
        } catch (err) {
          if (err.name === "AbortError") return;
          routeInfo.textContent = "Route calculation failed.";
        }
      }

      [tollToggle, highwayToggle].forEach((toggle) => {
        toggle.addEventListener("change", updateRoute);
      });

      tollRow.addEventListener("click", (e) => {
        if (e.target !== tollToggle) {
          tollToggle.checked = !tollToggle.checked;
          updateRoute();
        }
      });

      highwayRow.addEventListener("click", (e) => {
        if (e.target !== highwayToggle) {
          highwayToggle.checked = !highwayToggle.checked;
          updateRoute();
        }
      });

      map.on("load", () => {
        updateRoute();
      });
    </script>
  </body>
</html>
```

## Learn more

Check out the [Routing control JS module reference](https://docs.maptiler.com/sdk-js/modules/routing/)

## Related examples

### [Routing buttons](https://docs.maptiler.com/sdk-js/examples/routing-control-button/)

Examples

Style interactive routing buttons and button sets for map navigation.

### [Routing dropdowns](https://docs.maptiler.com/sdk-js/examples/routing-control-dropdown/)

Examples

Create custom route options dropdown menus and select controls.

### [Routing number input](https://docs.maptiler.com/sdk-js/examples/routing-control-number-input/)

Examples

Set vehicle dimensions and speed limits with unit inputs.
