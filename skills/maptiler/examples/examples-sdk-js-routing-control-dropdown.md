# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-dropdown/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing dropdown and select menu components | Routing control | JavaScript maps SDK"
description: "Create custom route options dropdown menus and select controls."
---

# Routing dropdown and select menu components

Build interactive navigation controls using `<maptiler-routing-dropdown>` and `<maptiler-routing-select>` Web Components from the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) over a MapTiler map.

This example demonstrates how changing route modes (`fastest`, `shortest`, `balanced`) or toggling avoidances dynamically recalculates and redraws the path on the map.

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
  style: MapStyle.STREETS.DARK,
  center: [11.33, 48.79],
  zoom: 8,
});

const munich = [11.582, 48.1351];
const nuremberg = [11.0767, 49.4521];

new Marker({ color: "#3170fe" }).setLngLat(munich).addTo(map);
new Marker({ color: "#ef4444" }).setLngLat(nuremberg).addTo(map);

const select = document.getElementById("routing-select");
const avoidHighways = document.getElementById("avoid-highways");
const avoidTolls = document.getElementById("avoid-tolls");
const routeInfo = document.getElementById("route-info");

select.options = [
  { label: "Fastest route", value: "fastest" },
  { label: "Shortest distance", value: "shortest" },
  { label: "Balanced route", value: "balanced" },
];
select.value = "fastest";

let currentLayerIds = null;

async function updateRoute() {
  const mode = select.value || "fastest";
  const avoidances = [];
  if (avoidHighways.checked) avoidances.push("highway");
  if (avoidTolls.checked) avoidances.push("toll");

  routeInfo.textContent = "Calculating " + mode + " route...";

  try {
    const req = {
      locations: [
        { lon: munich[0], lat: munich[1] },
        { lon: nuremberg[0], lat: nuremberg[1] },
      ],
      profile: "car",
      mode: mode,
    };
    if (avoidances.length > 0) req.avoidances = avoidances;

    const res = await routing.directionsGet(req);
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
    routeInfo.textContent = "Route calculation failed.";
  }
}

map.on("load", () => {
  updateRoute();
  select.addEventListener("change", updateRoute);
  avoidHighways.addEventListener("change", updateRoute);
  avoidTolls.addEventListener("change", updateRoute);
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing dropdown and select menu components</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Route preferences: Munich → Nuremberg</h4>
      <div class="controls-row">
        <maptiler-routing-select id="routing-select" style="width: 11em"></maptiler-routing-select>
        <maptiler-routing-dropdown label="Avoid" leftAligned>
          <div class="menu-content">
            <label class="menu-item">
              <input type="checkbox" id="avoid-highways" />
              Avoid motorways
            </label>
            <label class="menu-item">
              <input type="checkbox" id="avoid-tolls" />
              Avoid toll roads
            </label>
          </div>
        </maptiler-routing-dropdown>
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
  top: 15px;
  left: 15px;
  z-index: 1;
  background: rgba(255, 255, 255, 0.95);
  padding: 14px 18px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-width: 320px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
.panel h4 {
  margin: 0;
  font-size: 14px;
  color: #334155;
}
.controls-row {
  display: flex;
  align-items: center;
  gap: 10px;
}
.menu-content {
  padding: 8px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  min-width: 160px;
}
.menu-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: #334155;
  cursor: pointer;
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
    <title>Routing dropdown and select menu components</title>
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
        padding: 14px 18px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        display: flex;
        flex-direction: column;
        gap: 12px;
        max-width: 320px;
        font-family:
          -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      }
      .panel h4 {
        margin: 0;
        font-size: 14px;
        color: #334155;
      }
      .controls-row {
        display: flex;
        align-items: center;
        gap: 10px;
      }
      .menu-content {
        padding: 8px;
        display: flex;
        flex-direction: column;
        gap: 6px;
        min-width: 160px;
      }
      .menu-item {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 13px;
        color: #334155;
        cursor: pointer;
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
      <h4>Route preferences: Munich → Nuremberg</h4>
      <div class="controls-row">
        <maptiler-routing-select id="routing-select" style="width: 11em"></maptiler-routing-select>
        <maptiler-routing-dropdown label="Avoid" leftAligned>
          <div class="menu-content">
            <label class="menu-item">
              <input type="checkbox" id="avoid-highways" />
              Avoid motorways
            </label>
            <label class="menu-item">
              <input type="checkbox" id="avoid-tolls" />
              Avoid toll roads
            </label>
          </div>
        </maptiler-routing-dropdown>
      </div>
      <p id="route-info">Calculating route...</p>
    </div>

    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import "@maptiler/routing-control";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS.DARK,
        center: [11.33, 48.79],
        zoom: 8,
      });

      const munich = [11.582, 48.1351];
      const nuremberg = [11.0767, 49.4521];

      new maptilersdk.Marker({ color: "#3170fe" }).setLngLat(munich).addTo(map);
      new maptilersdk.Marker({ color: "#ef4444" }).setLngLat(nuremberg).addTo(map);

      const select = document.getElementById("routing-select");
      const avoidHighways = document.getElementById("avoid-highways");
      const avoidTolls = document.getElementById("avoid-tolls");
      const routeInfo = document.getElementById("route-info");

      select.options = [
        { label: "Fastest route", value: "fastest" },
        { label: "Shortest distance", value: "shortest" },
        { label: "Balanced route", value: "balanced" },
      ];
      select.value = "fastest";

      let currentLayerIds = null;

      async function updateRoute() {
        const mode = select.value || "fastest";
        const avoidances = [];
        if (avoidHighways.checked) avoidances.push("highway");
        if (avoidTolls.checked) avoidances.push("toll");

        routeInfo.textContent = "Calculating " + mode + " route...";

        try {
          const req = {
            locations: [
              { lon: munich[0], lat: munich[1] },
              { lon: nuremberg[0], lat: nuremberg[1] },
            ],
            profile: "car",
            mode: mode,
          };
          if (avoidances.length > 0) req.avoidances = avoidances;

          const res = await maptilersdk.routing.directionsGet(req);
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
          routeInfo.textContent = "Route calculation failed.";
        }
      }

      map.on("load", () => {
        updateRoute();
        select.addEventListener("change", updateRoute);
        avoidHighways.addEventListener("change", updateRoute);
        avoidTolls.addEventListener("change", updateRoute);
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

### [Routing toggle](https://docs.maptiler.com/sdk-js/examples/routing-control-toggle/)

Examples

Toggle navigation preferences and map layer options with switches.

### [Routing configuration](https://docs.maptiler.com/sdk-js/examples/routing-control-configuration/)

Examples

Configure navigation preferences, vehicle parameters, and avoidance settings.
