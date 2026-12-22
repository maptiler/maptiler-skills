# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-custom-style/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Customize the colors, font, and markers of the routing control | Routing control | JavaScript maps SDK"
description: "Match the route planning panel and markers to your brand."
---

# Customize the colors, font, and markers of the routing control

Change the look of the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) to match your app.

-   **Colors and font:** the panel takes its colors and font from CSS custom properties. Override the `--mt-routing-color-*` properties and `--mt-routing-font-family` on `:root`, in a style sheet loaded after the routing control’s own. The alternate routes on the map and their labels use `--mt-routing-color-background-accent-muted`.
-   **Markers:** the `startMarkerStyle`, `endMarkerStyle`, and `waypointMarkerStyle` options take the [options of a MapTiler SDK marker](https://docs.maptiler.com/sdk-js/api/markers/), such as its shape, size, icon, and colors. Each one replaces the default style of that marker.

The selected route takes its color from the map style.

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
  center: [6.0, 45.55],
  zoom: 8.5,
});

// Markers for the start, the destination and the stops
const routing = new DirectionsControl({
  collapsible: false,
  startMarkerStyle: {
    shape: "circle",
    size: "s",
    innerColor: "#ffffff",
    outerColor: "#0b7a4b",
  },
  endMarkerStyle: { shape: "maptiler", size: "l", icon: "flag", outerColor: "#0b7a4b" },
  waypointMarkerStyle: { shape: "circle", size: "xs", outerColor: "#0b7a4b" },
});
map.addControl(routing, "top-right");

const origin = [5.7245, 45.1885];
const destination = [6.1294, 45.8992];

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
  setInitialRoute(origin, destination, "Grenoble", "Annecy");
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing control with custom colors and markers</title>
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
/* Colors and font of the route panel */
:root {
  --mt-routing-color-primary-dark: #1f3b2d;
  --mt-routing-color-primary-gray: #5f7a6b;
  --mt-routing-color-border-emphasis: #b9d8c6;
  --mt-routing-color-border-focus: #0b7a4b;
  --mt-routing-color-border-separator: #dcefe3;
  --mt-routing-color-background-surface1: #fbfdf9;
  --mt-routing-color-background-surface2: #eef7f0;
  --mt-routing-color-background-surface1-hover: #eef7f0;
  --mt-routing-color-background-surface2-hover: #dcefe3;
  --mt-routing-color-background-accent: #0b7a4b;
  --mt-routing-color-background-accent-muted: #8fcfaa;
  --mt-routing-color-background-neutral: #b9d8c6;
  --mt-routing-color-icon-emphasis: #8fcfaa;
  --mt-routing-color-icon-emphasis-focus: #0b7a4b;
  --mt-routing-font-family: "Trebuchet MS", Helvetica, Arial, sans-serif;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Routing control with custom colors and markers</title>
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
      /* Colors and font of the route panel */
      :root {
        --mt-routing-color-primary-dark: #1f3b2d;
        --mt-routing-color-primary-gray: #5f7a6b;
        --mt-routing-color-border-emphasis: #b9d8c6;
        --mt-routing-color-border-focus: #0b7a4b;
        --mt-routing-color-border-separator: #dcefe3;
        --mt-routing-color-background-surface1: #fbfdf9;
        --mt-routing-color-background-surface2: #eef7f0;
        --mt-routing-color-background-surface1-hover: #eef7f0;
        --mt-routing-color-background-surface2-hover: #dcefe3;
        --mt-routing-color-background-accent: #0b7a4b;
        --mt-routing-color-background-accent-muted: #8fcfaa;
        --mt-routing-color-background-neutral: #b9d8c6;
        --mt-routing-color-icon-emphasis: #8fcfaa;
        --mt-routing-color-icon-emphasis-focus: #0b7a4b;
        --mt-routing-font-family: "Trebuchet MS", Helvetica, Arial, sans-serif;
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
        center: [6.0, 45.55],
        zoom: 8.5,
      });

      // Markers for the start, the destination and the stops
      const routing = new DirectionsControl({
        collapsible: false,
        startMarkerStyle: {
          shape: "circle",
          size: "s",
          innerColor: "#ffffff",
          outerColor: "#0b7a4b",
        },
        endMarkerStyle: { shape: "maptiler", size: "l", icon: "flag", outerColor: "#0b7a4b" },
        waypointMarkerStyle: { shape: "circle", size: "xs", outerColor: "#0b7a4b" },
      });
      map.addControl(routing, "top-right");

      const origin = [5.7245, 45.1885];
      const destination = [6.1294, 45.8992];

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
        setInitialRoute(origin, destination, "Grenoble", "Annecy");
      });
    </script>
  </body>
</html>
```

## Learn more

Check out the [Routing control JS module reference](https://docs.maptiler.com/sdk-js/modules/routing/) and the [markers reference](https://docs.maptiler.com/sdk-js/api/markers/).

## Related examples

### [Persistent routing sidebar](https://docs.maptiler.com/sdk-js/examples/routing-control-sidebar-always-visible/)

Examples

Keep route planning and directions panel permanently open beside map.

### [Routing control languages](https://docs.maptiler.com/sdk-js/examples/routing-control-language/)

Examples

Show route planning and directions in your users' language.

### [Marker shapes and customization](https://docs.maptiler.com/sdk-js/examples/marker-custom-shapes/)

Examples

Create draggable markers with custom shapes, content, and colors.

### [Custom routing profiles](https://docs.maptiler.com/sdk-js/examples/routing-control-custom-profiles/)

Examples

Configure bicycle and pedestrian routing options with custom transport profiles.
