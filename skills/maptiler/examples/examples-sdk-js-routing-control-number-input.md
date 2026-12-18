# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-number-input/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing numerical input and vehicle dimension component | Routing control | JavaScript maps SDK"
description: "Set vehicle dimensions and speed limits with unit inputs."
---

# Routing numerical input and vehicle dimension component

Capture truck dimensions, vehicle limits, and speeds using `<maptiler-routing-number-input>` Web Components from the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) over a MapTiler map.

This example illustrates a truck corridor across Prague between Smíchov and Karlín. Adjusting clearance height or gross weight dynamically reroutes vehicles around historic bridge weight limits and low railway underpasses.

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
  style: MapStyle.STREETS,
  center: [14.428, 50.08],
  zoom: 12.5,
});

const smichov = [14.405, 50.07];
const karlin = [14.45, 50.088];

new Marker({ color: "#3170fe" }).setLngLat(smichov).addTo(map);
new Marker({ color: "#ef4444" }).setLngLat(karlin).addTo(map);

const speedInput = document.getElementById("max-speed");
const heightInput = document.getElementById("height");
const weightInput = document.getElementById("weight");
const routeInfo = document.getElementById("route-info");
let currentLayerIds = null;
let currentAbortController = null;

function getInputValue(el, fallback) {
  const inner = el.shadowRoot?.querySelector("input");
  if (inner && inner.value !== "") {
    const val = parseFloat(inner.value);
    if (!isNaN(val)) return val;
  }
  if (el.value !== undefined && el.value !== null && el.value !== "") {
    const val = parseFloat(el.value);
    if (!isNaN(val)) return val;
  }
  return fallback;
}

async function updateRoute() {
  const height = getInputValue(heightInput, 3.5);
  const weight = getInputValue(weightInput, 10);
  const topSpeed = getInputValue(speedInput, 70);

  routeInfo.textContent = `Calculating route (h: ${height}m, w: ${weight}t)...`;

  if (currentAbortController) {
    currentAbortController.abort();
  }
  currentAbortController = new AbortController();
  const signal = currentAbortController.signal;

  try {
    const res = await routing.directionsPost(
      {
        locations: [
          { lon: smichov[0], lat: smichov[1] },
          { lon: karlin[0], lat: karlin[1] },
        ],
        profile: "truck",
        profileOptions: {
          height,
          weight,
          topSpeed,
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
      lineColor: "#059669",
      lineWidth: 5,
      outline: true,
      outlineColor: "#ffffff",
      outlineWidth: 2,
    });

    const km = route.summary.totalLength.toFixed(1);
    const mins = Math.round(route.summary.totalTime / 60);
    routeInfo.textContent = `Distance: ${km} km | Time: ${mins} min (h: ${height}m, w: ${weight}t)`;
  } catch (err) {
    if (err.name === "AbortError") return;
    routeInfo.textContent = "No passage for given vehicle limits.";
  }
}

function bindInputEvents(el) {
  el.addEventListener("change", (e) => {
    if (e.detail && e.detail.value !== undefined) {
      el.value = e.detail.value;
    }
    updateRoute();
  });

  const attachInner = () => {
    const inner = el.shadowRoot?.querySelector("input");
    if (inner) {
      inner.addEventListener("input", () => {
        el.value = inner.valueAsNumber;
        updateRoute();
      });
      inner.addEventListener("change", () => {
        el.value = inner.valueAsNumber;
        updateRoute();
      });
    }
  };

  if (el.updateComplete) {
    el.updateComplete.then(attachInner);
  } else {
    setTimeout(attachInner, 100);
  }
}

[speedInput, heightInput, weightInput].forEach(bindInputEvents);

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
    <title>Routing numerical input and vehicle dimension component</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Truck route limits: Prague</h4>
      <div class="input-row">
        <label for="height">Height clearance:</label>
        <maptiler-routing-number-input
          id="height"
          value="3.5"
          unit="m"
          min="2.0"
          max="4.8"
          step="0.1"
        ></maptiler-routing-number-input>
      </div>
      <div class="input-row">
        <label for="weight">Gross weight:</label>
        <maptiler-routing-number-input
          id="weight"
          value="10"
          unit="t"
          min="3.0"
          max="40"
          step="1"
        ></maptiler-routing-number-input>
      </div>
      <div class="input-row">
        <label for="max-speed">Max speed:</label>
        <maptiler-routing-number-input
          id="max-speed"
          value="70"
          unit="km/h"
          min="30"
          max="90"
          step="5"
        ></maptiler-routing-number-input>
      </div>
      <p id="route-info">Calculating truck route...</p>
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
  width: 280px;
}
.panel h4 {
  margin: 0;
  font-size: 14px;
  color: #1e293b;
}
.input-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-size: 13px;
  color: #475569;
}
maptiler-routing-number-input {
  width: 130px;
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
    <title>Routing numerical input and vehicle dimension component</title>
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
        width: 280px;
      }
      .panel h4 {
        margin: 0;
        font-size: 14px;
        color: #1e293b;
      }
      .input-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        font-size: 13px;
        color: #475569;
      }
      maptiler-routing-number-input {
        width: 130px;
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
      <h4>Truck route limits: Prague</h4>
      <div class="input-row">
        <label for="height">Height clearance:</label>
        <maptiler-routing-number-input
          id="height"
          value="3.5"
          unit="m"
          min="2.0"
          max="4.8"
          step="0.1"
        ></maptiler-routing-number-input>
      </div>
      <div class="input-row">
        <label for="weight">Gross weight:</label>
        <maptiler-routing-number-input
          id="weight"
          value="10"
          unit="t"
          min="3.0"
          max="40"
          step="1"
        ></maptiler-routing-number-input>
      </div>
      <div class="input-row">
        <label for="max-speed">Max speed:</label>
        <maptiler-routing-number-input
          id="max-speed"
          value="70"
          unit="km/h"
          min="30"
          max="90"
          step="5"
        ></maptiler-routing-number-input>
      </div>
      <p id="route-info">Calculating truck route...</p>
    </div>

    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import "@maptiler/routing-control";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS,
        center: [14.428, 50.08],
        zoom: 12.5,
      });

      const smichov = [14.405, 50.07];
      const karlin = [14.45, 50.088];

      new maptilersdk.Marker({ color: "#3170fe" }).setLngLat(smichov).addTo(map);
      new maptilersdk.Marker({ color: "#ef4444" }).setLngLat(karlin).addTo(map);

      const speedInput = document.getElementById("max-speed");
      const heightInput = document.getElementById("height");
      const weightInput = document.getElementById("weight");
      const routeInfo = document.getElementById("route-info");
      let currentLayerIds = null;
      let currentAbortController = null;

      function getInputValue(el, fallback) {
        const inner = el.shadowRoot?.querySelector("input");
        if (inner && inner.value !== "") {
          const val = parseFloat(inner.value);
          if (!isNaN(val)) return val;
        }
        if (el.value !== undefined && el.value !== null && el.value !== "") {
          const val = parseFloat(el.value);
          if (!isNaN(val)) return val;
        }
        return fallback;
      }

      async function updateRoute() {
        const height = getInputValue(heightInput, 3.5);
        const weight = getInputValue(weightInput, 10);
        const topSpeed = getInputValue(speedInput, 70);

        routeInfo.textContent = `Calculating route (h: ${height}m, w: ${weight}t)...`;

        if (currentAbortController) {
          currentAbortController.abort();
        }
        currentAbortController = new AbortController();
        const signal = currentAbortController.signal;

        try {
          const res = await maptilersdk.routing.directionsPost(
            {
              locations: [
                { lon: smichov[0], lat: smichov[1] },
                { lon: karlin[0], lat: karlin[1] },
              ],
              profile: "truck",
              profileOptions: {
                height,
                weight,
                topSpeed,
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
            lineColor: "#059669",
            lineWidth: 5,
            outline: true,
            outlineColor: "#ffffff",
            outlineWidth: 2,
          });

          const km = route.summary.totalLength.toFixed(1);
          const mins = Math.round(route.summary.totalTime / 60);
          routeInfo.textContent = `Distance: ${km} km | Time: ${mins} min (h: ${height}m, w: ${weight}t)`;
        } catch (err) {
          if (err.name === "AbortError") return;
          routeInfo.textContent = "No passage for given vehicle limits.";
        }
      }

      function bindInputEvents(el) {
        el.addEventListener("change", (e) => {
          if (e.detail && e.detail.value !== undefined) {
            el.value = e.detail.value;
          }
          updateRoute();
        });

        const attachInner = () => {
          const inner = el.shadowRoot?.querySelector("input");
          if (inner) {
            inner.addEventListener("input", () => {
              el.value = inner.valueAsNumber;
              updateRoute();
            });
            inner.addEventListener("change", () => {
              el.value = inner.valueAsNumber;
              updateRoute();
            });
          }
        };

        if (el.updateComplete) {
          el.updateComplete.then(attachInner);
        } else {
          setTimeout(attachInner, 100);
        }
      }

      [speedInput, heightInput, weightInput].forEach(bindInputEvents);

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

### [Routing configuration](https://docs.maptiler.com/sdk-js/examples/routing-control-configuration/)

Examples

Configure navigation preferences, vehicle parameters, and avoidance settings.

### [Routing toggle](https://docs.maptiler.com/sdk-js/examples/routing-control-toggle/)

Examples

Toggle navigation preferences and map layer options with switches.

### [Routing buttons](https://docs.maptiler.com/sdk-js/examples/routing-control-button/)

Examples

Style interactive routing buttons and button sets for map navigation.
