# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-in-map-corner/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing control in map corner | Routing control | JavaScript maps SDK"
description: "Display route planning and navigation control inside a map corner."
---

# Routing control in map corner

Integrate the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) directly into a map corner without using an external sidebar. Setting `placement: "control"` embeds the directions panel inside the map’s native UI control corners.

This placement is ideal for full-screen web maps and compact GIS applications that need route planning without altering the page layout.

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
  style: MapStyle.STREETS.DARK,
  center: [7.82, 50.52],
  zoom: 8.5,
});

const routing = new DirectionsControl({
  placement: "control",
});
map.addControl(routing, "top-left");

const origin = [8.6821, 50.1109];
const destination = [6.9583, 50.9375];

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

map.on("load", () => {
  setInitialRoute(origin, destination, "Frankfurt am Main", "Köln");
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing control in map corner</title>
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
    <title>Routing control in map corner</title>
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
      import * as maptilersdk from "@maptiler/sdk";
      import { DirectionsControl } from "@maptiler/routing-control/directions";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS.DARK,
        center: [7.82, 50.52],
        zoom: 8.5,
      });

      const routing = new DirectionsControl({
        placement: "control",
      });
      map.addControl(routing, "top-left");

      const origin = [8.6821, 50.1109];
      const destination = [6.9583, 50.9375];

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

      map.on("load", () => {
        setInitialRoute(origin, destination, "Frankfurt am Main", "Köln");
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

### [Left sidebar routing](https://docs.maptiler.com/sdk-js/examples/routing-control-sidebar-left/)

Examples

Dock route planning sidebar on left map edge.

### [Routing in external element](https://docs.maptiler.com/sdk-js/examples/routing-control-in-element/)

Examples

Embed route planning and directions panel into custom external element.
