# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-custom-profiles/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Routing control with custom transport profiles | Routing control | JavaScript maps SDK"
description: "Configure bicycle and pedestrian routing options with custom transport profiles."
---

# Routing control with custom transport profiles

Customize the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) to target specific modes of transport such as bicycle and pedestrian navigation.

By specifying the `profiles` array, distance measurement units with `distanceUnit`, and button appearance using `profileDisplayMode`, you can tailor the routing experience specifically for outdoor trails, city walks, or bike commutes.

The map moves to the selected route. The `flyTo` option takes the [`fitBounds` options](https://docs.maptiler.com/sdk-js/api/map/#map#fitbounds) of the map, such as `padding` and `maxZoom`, to change how. To keep the map where it is, set `flyTo: false`.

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
  style: MapStyle.OUTDOOR,
  center: [7.87, 47.0],
  zoom: 9,
});

const routing = new DirectionsControl({
  profiles: ["bicycle", "pedestrian"],
  distanceUnit: "km",
  profileDisplayMode: "both",
  // Leave room around the selected route and don't zoom in too close
  flyTo: { padding: 80, maxZoom: 12 },
});
map.addControl(routing, "top-right");

const origin = [7.4474, 46.948];
const destination = [8.3093, 47.0502];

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
  setInitialRoute(origin, destination, "Bern", "Luzern");
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing control with custom transport profiles</title>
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
    <title>Routing control with custom transport profiles</title>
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
      import { DirectionsControl } from "@maptiler/routing-control/directions";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.OUTDOOR,
        center: [7.87, 47.0],
        zoom: 9,
      });

      const routing = new DirectionsControl({
        profiles: ["bicycle", "pedestrian"],
        distanceUnit: "km",
        profileDisplayMode: "both",
        // Leave room around the selected route and don't zoom in too close
        flyTo: { padding: 80, maxZoom: 12 },
      });
      map.addControl(routing, "top-right");

      const origin = [7.4474, 46.948];
      const destination = [8.3093, 47.0502];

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
        setInitialRoute(origin, destination, "Bern", "Luzern");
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

### [Routing in map corner](https://docs.maptiler.com/sdk-js/examples/routing-control-in-map-corner/)

Examples

Display route planning and navigation control inside a map corner.

### [Customize routing control style](https://docs.maptiler.com/sdk-js/examples/routing-control-custom-style/)

Examples

Match the route planning panel and markers to your brand.
