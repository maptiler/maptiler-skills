# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-skeleton/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing skeleton placeholder animated component | Routing control | JavaScript maps SDK"
description: "Display animated skeleton loading placeholders while calculating routes."
---

# Routing skeleton placeholder animated component

Show users that a route is loading with the `<maptiler-routing-skeleton>` web component from the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/).

The component shows animated placeholders while the [Directions API](https://docs.maptiler.com/cloud/api/routing/) calculates the route.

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
  style: MapStyle.WINTER,
  center: [77.6, 27.9],
  zoom: 8,
});

const delhi = [77.209, 28.6139];
const agra = [78.0081, 27.1767];

new Marker({ color: "#3170fe" }).setLngLat(delhi).addTo(map);
new Marker({ color: "#ef4444" }).setLngLat(agra).addTo(map);

const loadingBox = document.getElementById("loading-box");
const resultBox = document.getElementById("result-box");
const refreshBtn = document.getElementById("refresh-btn");
let currentLayerIds = null;

async function loadRoute() {
  loadingBox.style.display = "flex";
  resultBox.style.display = "none";

  try {
    const res = await routing.directionsGet({
      locations: [
        { lon: delhi[0], lat: delhi[1] },
        { lon: agra[0], lat: agra[1] },
      ],
      profile: "car",
    });

    // Keep skeleton visible briefly to simulate network processing
    await new Promise((r) => setTimeout(r, 1200));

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
    resultBox.innerHTML = `<strong>Fastest route found:</strong><br>Distance: ${km} km<br>Travel time: ${hours} h ${mins} min`;

    loadingBox.style.display = "none";
    resultBox.style.display = "block";
  } catch (err) {
    loadingBox.style.display = "none";
    resultBox.textContent = "Calculation failed.";
    resultBox.style.display = "block";
  }
}

map.on("load", () => {
  loadRoute();
  refreshBtn.addEventListener("click", loadRoute);
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing skeleton placeholder animated component</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Delhi → Agra</h4>
      <div id="loading-box" class="skeleton-box">
        <div class="skeleton-header">
          <maptiler-routing-skeleton
            style="width: 28px; height: 28px; --mt-routing-skeleton-border-radius: 999px"
          ></maptiler-routing-skeleton>
          <maptiler-routing-skeleton style="width: 140px; height: 16px"></maptiler-routing-skeleton>
        </div>
        <maptiler-routing-skeleton style="width: 100%; height: 36px"></maptiler-routing-skeleton>
        <maptiler-routing-skeleton
          style="width: 180px; height: 14px; --mt-routing-skeleton-animation-duration: 1.5s"
        ></maptiler-routing-skeleton>
      </div>

      <div id="result-box"></div>

      <button id="refresh-btn" class="refresh-btn" type="button">Recalculate route</button>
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
  width: 280px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
.panel h4 {
  margin: 0;
  font-size: 14px;
  color: #334155;
}
.skeleton-box {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.skeleton-header {
  display: flex;
  align-items: center;
  gap: 10px;
}
#result-box {
  display: none;
  padding: 10px;
  background: #f1f5f9;
  border-radius: 6px;
  font-size: 13px;
  color: #334155;
}
button.refresh-btn {
  background: #3170fe;
  color: #ffffff;
  border: none;
  border-radius: 6px;
  padding: 8px 12px;
  font-size: 13px;
  cursor: pointer;
}
button.refresh-btn:hover {
  background: #2563eb;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Routing skeleton placeholder animated component</title>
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
        width: 280px;
        font-family:
          -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      }
      .panel h4 {
        margin: 0;
        font-size: 14px;
        color: #334155;
      }
      .skeleton-box {
        display: flex;
        flex-direction: column;
        gap: 10px;
      }
      .skeleton-header {
        display: flex;
        align-items: center;
        gap: 10px;
      }
      #result-box {
        display: none;
        padding: 10px;
        background: #f1f5f9;
        border-radius: 6px;
        font-size: 13px;
        color: #334155;
      }
      button.refresh-btn {
        background: #3170fe;
        color: #ffffff;
        border: none;
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 13px;
        cursor: pointer;
      }
      button.refresh-btn:hover {
        background: #2563eb;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>

    <div class="panel">
      <h4>Delhi → Agra</h4>
      <div id="loading-box" class="skeleton-box">
        <div class="skeleton-header">
          <maptiler-routing-skeleton
            style="width: 28px; height: 28px; --mt-routing-skeleton-border-radius: 999px"
          ></maptiler-routing-skeleton>
          <maptiler-routing-skeleton style="width: 140px; height: 16px"></maptiler-routing-skeleton>
        </div>
        <maptiler-routing-skeleton style="width: 100%; height: 36px"></maptiler-routing-skeleton>
        <maptiler-routing-skeleton
          style="width: 180px; height: 14px; --mt-routing-skeleton-animation-duration: 1.5s"
        ></maptiler-routing-skeleton>
      </div>

      <div id="result-box"></div>

      <button id="refresh-btn" class="refresh-btn" type="button">Recalculate route</button>
    </div>

    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import "@maptiler/routing-control";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.WINTER,
        center: [77.6, 27.9],
        zoom: 8,
      });

      const delhi = [77.209, 28.6139];
      const agra = [78.0081, 27.1767];

      new maptilersdk.Marker({ color: "#3170fe" }).setLngLat(delhi).addTo(map);
      new maptilersdk.Marker({ color: "#ef4444" }).setLngLat(agra).addTo(map);

      const loadingBox = document.getElementById("loading-box");
      const resultBox = document.getElementById("result-box");
      const refreshBtn = document.getElementById("refresh-btn");
      let currentLayerIds = null;

      async function loadRoute() {
        loadingBox.style.display = "flex";
        resultBox.style.display = "none";

        try {
          const res = await maptilersdk.routing.directionsGet({
            locations: [
              { lon: delhi[0], lat: delhi[1] },
              { lon: agra[0], lat: agra[1] },
            ],
            profile: "car",
          });

          // Keep skeleton visible briefly to simulate network processing
          await new Promise((r) => setTimeout(r, 1200));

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
          resultBox.innerHTML = `<strong>Fastest route found:</strong><br>Distance: ${km} km<br>Travel time: ${hours} h ${mins} min`;

          loadingBox.style.display = "none";
          resultBox.style.display = "block";
        } catch (err) {
          loadingBox.style.display = "none";
          resultBox.textContent = "Calculation failed.";
          resultBox.style.display = "block";
        }
      }

      map.on("load", () => {
        loadRoute();
        refreshBtn.addEventListener("click", loadRoute);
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

### [Routing error display](https://docs.maptiler.com/sdk-js/examples/routing-control-error/)

Examples

Display map routing API error notifications and fallback alerts.

### [Add routing control](https://docs.maptiler.com/sdk-js/examples/routing-control-simple/)

Examples

Add interactive route planning to your MapTiler map.
