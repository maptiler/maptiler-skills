# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-configuration/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing configuration settings panel component | Routing control | JavaScript maps SDK"
description: "Configure navigation preferences, vehicle parameters, and avoidance settings."
---

# Routing configuration settings panel component

Integrate the standalone `<maptiler-directions-configuration>` Web Component from the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) alongside a MapTiler map to customize route preferences and vehicle constraints.

Once the panel has both a start and a destination, the component fires a `configvalid` event every time a setting changes. Its `detail` is a ready-made request for the [Routing API](https://docs.maptiler.com/cloud/api/routing/), so this example passes it to `maptilersdk.routing.directionsPost()` and draws the route it gets back. Change the places, the way to travel, or what to avoid, and the example recalculates the route.

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/geocoding-control @maptiler/routing-control
```

#### main.js

```js
import { Map, MapStyle, config, helpers, routing, Marker } from "@maptiler/sdk";
import "@maptiler/sdk/dist/maptiler-sdk.css";
import "@maptiler/routing-control/directions";
import "@maptiler/routing-control/style.css";

config.apiKey = "YOUR_MAPTILER_API_KEY";
const map = new Map({
  container: "map",
  style: MapStyle.STREETS,
  center: [-121.95, 38.18],
  zoom: 8.5,
});

const sf = [-122.4194, 37.7749];
const sacramento = [-121.4944, 38.5816];

const configEl = document.getElementById("routing-config");
configEl.apiKey = config.apiKey;

const summaryEl = document.getElementById("route-summary");
let currentLayerIds = null;
let markers = [];

// Fill in the start and the destination through the fields of the panel
async function setLocations(origin, destination, originName, destinationName) {
  await configEl.updateComplete;
  const geocoders = configEl.shadowRoot.querySelectorAll("maptiler-geocoder");

  // Write the place names in the search fields without searching for them
  const setText = (geocoder, text) => {
    const showResults = geocoder.showResultsWhileTyping;
    geocoder.showResultsWhileTyping = false;
    geocoder.setQuery(text);
    geocoder.showResultsWhileTyping = showResults;
  };
  setText(geocoders[0], originName);
  setText(geocoders[geocoders.length - 1], destinationName);
  await configEl.updateComplete;

  const start = configEl.locations[0];
  const end = configEl.locations[configEl.locations.length - 1];
  configEl.updateLocation(start.id, { center: origin, text: originName });
  configEl.updateLocation(end.id, { center: destination, text: destinationName });
  // setQuery() also focuses the field, right after it returns
  await new Promise((resolve) => setTimeout(resolve));
  geocoders.forEach((geocoder) => geocoder.blur());
}

// The configuration is the request for the Routing API: places, profile and its options
async function calculateRoute(config) {
  summaryEl.textContent = "Calculating route...";
  try {
    const res = await routing.directionsPost(config);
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

    markers.forEach((marker) => marker.remove());
    const locations = config.locations;
    markers = locations.map((location, index) =>
      new Marker({
        color: index === locations.length - 1 ? "#ef4444" : "#3170fe",
      })
        .setLngLat([location.lon, location.lat])
        .addTo(map),
    );

    const km = route.summary.totalLength.toFixed(1);
    const hours = Math.floor(route.summary.totalTime / 3600);
    const mins = Math.round((route.summary.totalTime % 3600) / 60);
    const timeStr = hours > 0 ? `${hours} h ${mins} min` : `${mins} min`;
    summaryEl.textContent = `Distance: ${km} km | Time: ${timeStr}`;
  } catch (err) {
    summaryEl.textContent = "Route calculation failed.";
  }
}

map.on("load", () => {
  // Fired whenever all the places are set and the settings change
  configEl.addEventListener("configvalid", (e) => {
    calculateRoute(e.detail);
  });
  setLocations(sf, sacramento, "San Francisco, CA", "Sacramento, CA");
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing configuration settings panel component</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div class="sidebar">
      <h4>Route settings</h4>
      <p id="route-summary">Calculating route...</p>
      <maptiler-directions-configuration id="routing-config"></maptiler-directions-configuration>
    </div>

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
  display: flex;
  height: 100vh;
  overflow: hidden;
}
#map {
  flex: 1 1 auto;
  min-width: 0;
  height: 100%;
}
.sidebar {
  width: 360px;
  max-width: 100%;
  height: 100%;
  overflow-y: auto;
  background: #ffffff;
  box-shadow: 2px 0 12px rgba(0, 0, 0, 0.1);
  z-index: 2;
  padding: 16px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  gap: 12px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
.sidebar h4 {
  margin: 0;
  font-size: 15px;
  color: #334155;
}
#route-summary {
  font-size: 13px;
  color: #475569;
  margin: 0;
  padding: 8px 12px;
  background: #f1f5f9;
  border-radius: 6px;
}
maptiler-directions-configuration {
  width: 100%;
  max-width: 100%;
  --size-width: 100%;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Routing configuration settings panel component</title>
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
      body {
        margin: 0;
        padding: 0;
        display: flex;
        height: 100vh;
        overflow: hidden;
      }
      #map {
        flex: 1 1 auto;
        min-width: 0;
        height: 100%;
      }
      .sidebar {
        width: 360px;
        max-width: 100%;
        height: 100%;
        overflow-y: auto;
        background: #ffffff;
        box-shadow: 2px 0 12px rgba(0, 0, 0, 0.1);
        z-index: 2;
        padding: 16px;
        box-sizing: border-box;
        display: flex;
        flex-direction: column;
        gap: 12px;
        font-family:
          -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      }
      .sidebar h4 {
        margin: 0;
        font-size: 15px;
        color: #334155;
      }
      #route-summary {
        font-size: 13px;
        color: #475569;
        margin: 0;
        padding: 8px 12px;
        background: #f1f5f9;
        border-radius: 6px;
      }
      maptiler-directions-configuration {
        width: 100%;
        max-width: 100%;
        --size-width: 100%;
      }
    </style>
  </head>
  <body>
    <div class="sidebar">
      <h4>Route settings</h4>
      <p id="route-summary">Calculating route...</p>
      <maptiler-directions-configuration id="routing-config"></maptiler-directions-configuration>
    </div>

    <div id="map"></div>

    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import "@maptiler/routing-control/directions";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS,
        center: [-121.95, 38.18],
        zoom: 8.5,
      });

      const sf = [-122.4194, 37.7749];
      const sacramento = [-121.4944, 38.5816];

      const configEl = document.getElementById("routing-config");
      configEl.apiKey = maptilersdk.config.apiKey;

      const summaryEl = document.getElementById("route-summary");
      let currentLayerIds = null;
      let markers = [];

      // Fill in the start and the destination through the fields of the panel
      async function setLocations(origin, destination, originName, destinationName) {
        await configEl.updateComplete;
        const geocoders = configEl.shadowRoot.querySelectorAll("maptiler-geocoder");

        // Write the place names in the search fields without searching for them
        const setText = (geocoder, text) => {
          const showResults = geocoder.showResultsWhileTyping;
          geocoder.showResultsWhileTyping = false;
          geocoder.setQuery(text);
          geocoder.showResultsWhileTyping = showResults;
        };
        setText(geocoders[0], originName);
        setText(geocoders[geocoders.length - 1], destinationName);
        await configEl.updateComplete;

        const start = configEl.locations[0];
        const end = configEl.locations[configEl.locations.length - 1];
        configEl.updateLocation(start.id, { center: origin, text: originName });
        configEl.updateLocation(end.id, { center: destination, text: destinationName });
        // setQuery() also focuses the field, right after it returns
        await new Promise((resolve) => setTimeout(resolve));
        geocoders.forEach((geocoder) => geocoder.blur());
      }

      // The configuration is the request for the Routing API: places, profile and its options
      async function calculateRoute(config) {
        summaryEl.textContent = "Calculating route...";
        try {
          const res = await maptilersdk.routing.directionsPost(config);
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

          markers.forEach((marker) => marker.remove());
          const locations = config.locations;
          markers = locations.map((location, index) =>
            new maptilersdk.Marker({
              color: index === locations.length - 1 ? "#ef4444" : "#3170fe",
            })
              .setLngLat([location.lon, location.lat])
              .addTo(map),
          );

          const km = route.summary.totalLength.toFixed(1);
          const hours = Math.floor(route.summary.totalTime / 3600);
          const mins = Math.round((route.summary.totalTime % 3600) / 60);
          const timeStr = hours > 0 ? `${hours} h ${mins} min` : `${mins} min`;
          summaryEl.textContent = `Distance: ${km} km | Time: ${timeStr}`;
        } catch (err) {
          summaryEl.textContent = "Route calculation failed.";
        }
      }

      map.on("load", () => {
        // Fired whenever all the places are set and the settings change
        configEl.addEventListener("configvalid", (e) => {
          calculateRoute(e.detail);
        });
        setLocations(sf, sacramento, "San Francisco, CA", "Sacramento, CA");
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

### [Standalone routing router](https://docs.maptiler.com/sdk-js/examples/routing-control-standalone-router/)

Examples

Plan multi-modal routes with localized languages and distance units.

### [Routing dropdowns](https://docs.maptiler.com/sdk-js/examples/routing-control-dropdown/)

Examples

Create custom route options dropdown menus and select controls.
