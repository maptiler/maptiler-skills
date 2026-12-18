# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-simple/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add interactive route planning to your map | Routing control | JavaScript maps SDK"
description: "Add interactive route planning to your MapTiler map."
---

# Add interactive route planning to your map

The [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) for MapTiler SDK JS provides an interactive route search and planning panel. It calculates routes between points, visualizes alternative paths on the map, and displays step-by-step navigation instructions.

By default, the routing control docks as a collapsible sidebar on the right side of the map.

## NPM module setup

1.  Install the npm package.
    
    ```bash
    npm install --save @maptiler/sdk
    ```
    
2.  Include the CSS file.
    
    If you have a bundler that can handle CSS, you can `import` the CSS
    
    ```js
    import "@maptiler/sdk/dist/maptiler-sdk.css";
    ```
    
    or include it with a `<link />` in the head of the document via the CDN
    
    ```html
    <link href='https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css' rel='stylesheet' />
    ```
    
3.  Include the following code in your JavaScript file (Example: app.js).
    
    ```js
    import * as maptilersdk from '@maptiler/sdk';
    
     maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
     const map = new maptilersdk.Map({
       container: 'map', // container's id or the HTML element to render the map
       style: maptilersdk.MapStyle.STREETS.PASTEL,
          
       center: [-74.58, 40.33], // starting position [lng, lat]
       zoom: 8.5, // starting zoom
          
     });
    ```
    
4.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
5.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
6.  Install the Routing control npm package, together with the Geocoding control it uses to search for places.
    
    ```bash
    npm install --save @maptiler/routing-control @maptiler/geocoding-control
    ```
    
7.  Import the Routing control and its styles.
    
    ```js
    import * as maptilersdk from '@maptiler/sdk';
     import '@maptiler/sdk/dist/maptiler-sdk.css';
     import { DirectionsControl } from "@maptiler/routing-control/directions";
     import "@maptiler/routing-control/style.css";
    ```
    
8.  Instantiate the control and add it to your `Map` instance.
    
    ```js
    const routing = new DirectionsControl();
     map.addControl(routing, 'top-right');
    ```
    
9.  Lay out the page so that the map and the sidebar sit side by side.
    
    ```css
    html, body { margin: 0; padding: 0; height: 100%; }
     body { display: flex; }
     #map { flex: 1; min-width: 0; height: 100%; }
    ```
    

### Complete source code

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
  style: MapStyle.STREETS.PASTEL,
  center: [-74.58, 40.33],
  zoom: 8.5,
});

const routing = new DirectionsControl();
map.addControl(routing, "top-right");

const origin = [-75.1652, 39.9526];
const destination = [-74.006, 40.7128];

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
  setInitialRoute(origin, destination, "Philadelphia, PA", "New York, NY");
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing control</title>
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

## Basic JavaScript setup

1.  Copy the following code, paste it into your favorite text editor, and save it as a `.html` file.
    
    ```html
    <!DOCTYPE html>
     <html lang="en">
     <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Routing control</title>
       <script type="importmap">
         {
           "imports": {
             "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs"
           }
         }
       </script>
       <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
       <style>
         body { margin: 0; padding: 0; }
         #map { position: absolute; top: 0; bottom: 0; width: 100%; }
       </style>
     </head>
     <body>
       <div id="map"></div>
       <script type="module">
           import * as maptilersdk from "@maptiler/sdk";
           maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
           const map = new maptilersdk.Map({
             container: 'map', // container's id or the HTML element to render the map
             style: maptilersdk.MapStyle.STREETS.PASTEL,
                
             center: [-74.58, 40.33], // starting position [lng, lat]
             zoom: 8.5, // starting zoom
                
           });
       </script>
     </body>
     </html>
    ```
    
2.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
3.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
4.  Add the Geocoding control and the Routing control to the import map, and include the Routing control styles.
    
    ```html
    <script type="importmap">
         {
           "imports": {
             "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs",
             "@maptiler/geocoding-control/maptilersdk": "https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.cdn.mjs",
             "@maptiler/routing-control/directions": "https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/directions.cdn.mjs"
           }
         }
       </script>
       <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
       <link href="https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/style.css" rel="stylesheet" />
    ```
    
5.  Replace the styles so that the map and the sidebar sit side by side.
    
    ```html
    <style>
         html, body { margin: 0; padding: 0; height: 100%; }
         body { display: flex; }
         #map { flex: 1; min-width: 0; height: 100%; }
       </style>
    ```
    
6.  Import the Routing control, then instantiate it and add it to your `Map` instance.
    
    ```js
    import * as maptilersdk from "@maptiler/sdk";
         import { DirectionsControl } from "@maptiler/routing-control/directions";
    
         maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
         const map = new maptilersdk.Map({
           container: 'map', // container's id or the HTML element to render the map
           style: maptilersdk.MapStyle.STREETS.PASTEL,
           center: [-74.58, 40.33], // starting position [lng, lat]
           zoom: 8.5, // starting zoom
         });
    
         const routing = new DirectionsControl();
         map.addControl(routing, 'top-right');
    ```
    

### Complete source code

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Routing control</title>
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
        style: maptilersdk.MapStyle.STREETS.PASTEL,
        center: [-74.58, 40.33],
        zoom: 8.5,
      });

      const routing = new DirectionsControl();
      map.addControl(routing, "top-right");

      const origin = [-75.1652, 39.9526];
      const destination = [-74.006, 40.7128];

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
        setInitialRoute(origin, destination, "Philadelphia, PA", "New York, NY");
      });
    </script>
  </body>
</html>
```

## Related examples

### [Routing in map corner](https://docs.maptiler.com/sdk-js/examples/routing-control-in-map-corner/)

Examples

Display route planning and navigation control inside a map corner.

### [Left sidebar routing](https://docs.maptiler.com/sdk-js/examples/routing-control-sidebar-left/)

Examples

Dock route planning sidebar on left map edge.

### [Persistent routing sidebar](https://docs.maptiler.com/sdk-js/examples/routing-control-sidebar-always-visible/)

Examples

Keep route planning and directions panel permanently open beside map.

### [Routing in external element](https://docs.maptiler.com/sdk-js/examples/routing-control-in-element/)

Examples

Embed route planning and directions panel into custom external element.

### [Routing with place search](https://docs.maptiler.com/sdk-js/examples/routing-control-with-geocoding/)

Examples

Combine place search and route planning on one map.
