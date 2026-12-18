# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-events/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Listen to routing control events | Routing control | JavaScript maps SDK"
description: "Handle route change and selection events in MapTiler maps."
---

# Listen to routing control events

Listen to lifecycle and route selection events emitted by the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) to synchronize navigation details with your web app.

The box on the map lists the latest events, the newest first. Change the start, the destination, or the way to travel, or select another route, to see them:

-   `locationschange`: the places change. A place that the user hasn’t picked yet is `undefined`.
-   `routesrequest`: the control requests routes from the [Routing API](https://docs.maptiler.com/cloud/api/routing/). The event carries the request: the places, the way to travel, and its settings.
-   `routeschange`: the control finds new routes, the main one first.
-   `routeselect`: a route becomes the selected one. It’s the main route when the control finds new routes, then any route the user selects.
-   `routeserror`: the control finds no routes. The `code` property is the error code of the API, or `MT_NETWORK_ERROR` when the request gets no response.
-   `routesclear`: the control removes the routes, together with the selection.

The control also fires `mappickstart` and `mappickend` when a field waits for a click in the map, and `routedetailopen` and `routedetailclose` when the turn-by-turn directions of a route open and close. To stop listening, call `routing.off(type, listener)`.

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

config.apiKey = "YOUR_MAPTILER_API_KEY";
const map = new Map({
  container: "map",
  style: MapStyle.STREETS,
  center: [13.9, 49.91],
  zoom: 9,
});

const routing = new DirectionsControl();
map.addControl(routing, "top-right");

const info = document.getElementById("info");
const origin = [14.4378, 50.0755];
const destination = [13.3736, 49.7475];

// The control has no method to set its locations, so fill in the start
// and the destination through the fields of its panel
function setInitialRoute(origin, destination, originName, destinationName) {
  async function apply() {
    const directions = document.querySelector("maptiler-directions");
    if (!directions) return false;
    await directions.updateComplete;

    const config = directions.shadowRoot?.querySelector("maptiler-directions-configuration");
    if (!config || !config.updateLocation) return false;
    await config.updateComplete;

    const geocoders = config.shadowRoot?.querySelectorAll("maptiler-geocoder");
    if (!geocoders || geocoders.length < 2) return false;

    // Write the place names in the search fields without searching for them
    const setText = (geocoder, text) => {
      const showResults = geocoder.showResultsWhileTyping;
      geocoder.showResultsWhileTyping = false;
      geocoder.setQuery(text);
      geocoder.showResultsWhileTyping = showResults;
    };
    setText(geocoders[0], originName);
    setText(geocoders[geocoders.length - 1], destinationName);
    await config.updateComplete;

    const start = config.locations[0];
    const end = config.locations[config.locations.length - 1];
    config.updateLocation(start.id, { center: origin, text: originName });
    config.updateLocation(end.id, { center: destination, text: destinationName });
    // setQuery() also focuses the field, right after it returns
    await new Promise((resolve) => setTimeout(resolve));
    geocoders.forEach((geocoder) => geocoder.blur());

    return true;
  }

  apply().then((ok) => {
    if (!ok) {
      const timer = setInterval(async () => {
        if (await apply()) clearInterval(timer);
      }, 100);
      setTimeout(() => clearInterval(timer), 3000);
    }
  });
}

// Show the latest events of the control, the newest first
const log = [];
function logEvent(text) {
  log.unshift(text);
  log.length = Math.min(log.length, 6);
  info.textContent = log.join("\n");
}

// The start, the destination or a stop changes
routing.on("locationschange", (event) => {
  const picked = event.locations.filter(Boolean).length;
  logEvent(`locationschange: ${picked} of ${event.locations.length} places`);
});

// Routes are requested from the Routing API
routing.on("routesrequest", (event) => {
  logEvent(`routesrequest: ${event.request.profile}`);
});

// New routes are found, the main one first
routing.on("routeschange", (event) => {
  const count = event.routes.length;
  logEvent(`routeschange: ${count} ${count === 1 ? "route" : "routes"}`);
});

// A route becomes the selected one
routing.on("routeselect", (event) => {
  const route = event.route;
  if (route) {
    const lengthKm = (
      route.summary?.totalLength ?? (route.distance ? route.distance / 1000 : 0)
    ).toFixed(1);
    const totalSec = Math.round(route.summary?.totalTime ?? route.duration ?? 0);
    const hours = Math.floor(totalSec / 3600);
    const mins = Math.round((totalSec % 3600) / 60);
    const timeStr = hours > 0 ? `${hours} h ${mins} min` : `${mins} min`;
    logEvent(`routeselect: ${lengthKm} km, ${timeStr}`);
  }
});

// No routes could be found
routing.on("routeserror", (event) => {
  logEvent(`routeserror: ${event.code}`);
});

// The routes are removed
routing.on("routesclear", () => {
  logEvent("routesclear");
});

map.on("load", () => {
  setInitialRoute(origin, destination, "Praha", "Plzeň");
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Listen to routing control events</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div id="map"></div>
    <pre id="info">Waiting for events...</pre>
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
#info {
  position: absolute;
  bottom: 20px;
  left: 20px;
  z-index: 1;
  background: rgba(255, 255, 255, 0.95);
  padding: 10px 14px;
  border-radius: 6px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
  font-family: monospace;
  font-size: 13px;
  margin: 0;
  max-width: 320px;
  pointer-events: none;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Listen to routing control events</title>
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
      #info {
        position: absolute;
        bottom: 20px;
        left: 20px;
        z-index: 1;
        background: rgba(255, 255, 255, 0.95);
        padding: 10px 14px;
        border-radius: 6px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
        font-family: monospace;
        font-size: 13px;
        margin: 0;
        max-width: 320px;
        pointer-events: none;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>
    <pre id="info">Waiting for events...</pre>
    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import { DirectionsControl } from "@maptiler/routing-control/directions";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS,
        center: [13.9, 49.91],
        zoom: 9,
      });

      const routing = new DirectionsControl();
      map.addControl(routing, "top-right");

      const info = document.getElementById("info");
      const origin = [14.4378, 50.0755];
      const destination = [13.3736, 49.7475];

      // The control has no method to set its locations, so fill in the start
      // and the destination through the fields of its panel
      function setInitialRoute(origin, destination, originName, destinationName) {
        async function apply() {
          const directions = document.querySelector("maptiler-directions");
          if (!directions) return false;
          await directions.updateComplete;

          const config = directions.shadowRoot?.querySelector("maptiler-directions-configuration");
          if (!config || !config.updateLocation) return false;
          await config.updateComplete;

          const geocoders = config.shadowRoot?.querySelectorAll("maptiler-geocoder");
          if (!geocoders || geocoders.length < 2) return false;

          // Write the place names in the search fields without searching for them
          const setText = (geocoder, text) => {
            const showResults = geocoder.showResultsWhileTyping;
            geocoder.showResultsWhileTyping = false;
            geocoder.setQuery(text);
            geocoder.showResultsWhileTyping = showResults;
          };
          setText(geocoders[0], originName);
          setText(geocoders[geocoders.length - 1], destinationName);
          await config.updateComplete;

          const start = config.locations[0];
          const end = config.locations[config.locations.length - 1];
          config.updateLocation(start.id, { center: origin, text: originName });
          config.updateLocation(end.id, { center: destination, text: destinationName });
          // setQuery() also focuses the field, right after it returns
          await new Promise((resolve) => setTimeout(resolve));
          geocoders.forEach((geocoder) => geocoder.blur());

          return true;
        }

        apply().then((ok) => {
          if (!ok) {
            const timer = setInterval(async () => {
              if (await apply()) clearInterval(timer);
            }, 100);
            setTimeout(() => clearInterval(timer), 3000);
          }
        });
      }

      // Show the latest events of the control, the newest first
      const log = [];
      function logEvent(text) {
        log.unshift(text);
        log.length = Math.min(log.length, 6);
        info.textContent = log.join("\n");
      }

      // The start, the destination or a stop changes
      routing.on("locationschange", (event) => {
        const picked = event.locations.filter(Boolean).length;
        logEvent(`locationschange: ${picked} of ${event.locations.length} places`);
      });

      // Routes are requested from the Routing API
      routing.on("routesrequest", (event) => {
        logEvent(`routesrequest: ${event.request.profile}`);
      });

      // New routes are found, the main one first
      routing.on("routeschange", (event) => {
        const count = event.routes.length;
        logEvent(`routeschange: ${count} ${count === 1 ? "route" : "routes"}`);
      });

      // A route becomes the selected one
      routing.on("routeselect", (event) => {
        const route = event.route;
        if (route) {
          const lengthKm = (
            route.summary?.totalLength ?? (route.distance ? route.distance / 1000 : 0)
          ).toFixed(1);
          const totalSec = Math.round(route.summary?.totalTime ?? route.duration ?? 0);
          const hours = Math.floor(totalSec / 3600);
          const mins = Math.round((totalSec % 3600) / 60);
          const timeStr = hours > 0 ? `${hours} h ${mins} min` : `${mins} min`;
          logEvent(`routeselect: ${lengthKm} km, ${timeStr}`);
        }
      });

      // No routes could be found
      routing.on("routeserror", (event) => {
        logEvent(`routeserror: ${event.code}`);
      });

      // The routes are removed
      routing.on("routesclear", () => {
        logEvent("routesclear");
      });

      map.on("load", () => {
        setInitialRoute(origin, destination, "Praha", "Plzeň");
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

### [Custom routing profiles](https://docs.maptiler.com/sdk-js/examples/routing-control-custom-profiles/)

Examples

Configure bicycle and pedestrian routing options with custom transport profiles.

### [Routing configuration](https://docs.maptiler.com/sdk-js/examples/routing-control-configuration/)

Examples

Configure navigation preferences, vehicle parameters, and avoidance settings.
