# Source: https://docs.maptiler.com/sdk-js/examples/ar-control-geojson-line/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add GeoJSON to AR maps | Augmented reality | JavaScript maps SDK"
description: "Display GeoJSON biking or hiking routes in AR maps."
---

# Add GeoJSON to AR maps

To create a three-dimensional (3D) representation of a cycling or hiking route on an augmented reality (AR) map, you have the option to add a GeoJSON, GPX, or KML line. Compatible with **WebXR** or **Apple Quick Look**.

In addition to lines, you can also incorporate various types of data, such as points and polygons, into your maps. These data can be viewed within the AR model.

If you’re using iOS (Quick Look), the activateAR option in the control allows for automatic activation of the AR model as soon as the data becomes available.

Create GeoJSON source. Check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial. Publish the dataset and copy the geojson dataset ID. Download the sample data [here](https://docs.maptiler.com/sdk-js/examples/geojson-line/Line_GeoJSON_example.geojson).

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/ar-control
```

#### main.js

```js
import { config, Map, MapStyle, data } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';
import { MaptilerARControl } from '@maptiler/ar-control';

window.maptilersdk = maptilersdk;
config.apiKey = 'YOUR_MAPTILER_API_KEY';
  
  // Creating a map
  const map = new Map({
    container: 'map',
    style: MapStyle.OUTDOOR,
    center: [-110.75954, 43.72874], // starting position [lng, lat]
    zoom: 13.5, // starting zoom
    bearing: -7.2,
    pitch: 45
  });

  // Waiting for the map to be ready
  map.on("load", async (e) => {
    const arControl = new MaptilerARControl({
      activateAR: true //When the platform allows automatically activates the AR mode as soon as the data is ready
    });

    arControl.on("computeStart", (e) => {
      overlay.style.display = "inherit";
    })

    arControl.on("computeEnd", (e) => {
      overlay.style.display = "none";
    })

    map.addControl(arControl, "top-left");

    const geojson = await data.get('YOUR_MAPTILER_DATASET_ID_HERE');
    map.addSource('gps_tracks', {
      'type': 'geojson',
      'data': geojson
    });
    map.addLayer({
      'id': 'grand_teton',
      'type': 'line',
      'source': 'gps_tracks',
      'layout': {},
      'paint': {
        'line-color': '#e11',
        'line-width': 4
      }
    });
  })
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>MapTiler AR Control | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="overlay">
    <div class="blink_me">computing model</div>
  </div>

  <div id="map"></div>
  <script type="module" src="./main.js"></script>
</body>
</html>
```

#### style.css

```css
html, body {
  margin: 0;
}

#map {
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100%;
}

#overlay {
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100vw;
  height: 100vh;
  background-color: #ffffff;
  z-index: 3;
  display: none;
}

#overlay div {
  color: rgb(71, 76, 87);
  position: absolute;
  width: fit-content;
  height: fit-content;
  right: 0;
  left: 0;
  bottom: 0;
  top: 0;
  margin: auto;
  padding: 30px;
  font: 12px/20px Helvetica Neue,Arial,Helvetica,sans-serif;
}

.blink_me {
  animation: blinker 1s linear infinite;
}

@keyframes blinker {
  50% {
    opacity: 0.2;
  }
}
```

### Basic JavaScript setup

```html
<html>
  <head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>MapTiler AR Control</title>
    <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    window.maptilersdk = maptilersdk;
  </script>
    <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
    <script defer src="https://cdn.maptiler.com/maptiler-ar-control/v3.0.4/maptiler-ar-control.umd.min.js"></script>

    <style>
      html, body {
        margin: 0;
      }

      #map {
        position: absolute;
        top: 0;
        bottom: 0;
        width: 100%;
      }

      #overlay {
        position: absolute;
        top: 0;
        bottom: 0;
        width: 100vw;
        height: 100vh;
        background-color: #ffffff;
        z-index: 3;
        display: none;
      }

      #overlay div {
        color: rgb(71, 76, 87);
        position: absolute;
        width: fit-content;
        height: fit-content;
        right: 0;
        left: 0;
        bottom: 0;
        top: 0;
        margin: auto;
        padding: 30px;
        font: 12px/20px Helvetica Neue,Arial,Helvetica,sans-serif;
      }

      .blink_me {
        animation: blinker 1s linear infinite;
      }

      @keyframes blinker {
        50% {
          opacity: 0.2;
        }
      }
    </style>
  </head>
  <body>
    <div id="overlay">
      <div class="blink_me">computing model</div>
    </div>

    <div id="map"></div>
    <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
      maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
      
      // Creating a map
      const map = new maptilersdk.Map({
        container: 'map',
        style: maptilersdk.MapStyle.OUTDOOR,
        center: [-110.75954, 43.72874], // starting position [lng, lat]
        zoom: 13.5, // starting zoom
        bearing: -7.2,
        pitch: 45
      });

      // Waiting for the map to be ready
      map.on("load", async (e) => {
        const arControl = new maptilerarcontrol.MaptilerARControl({
          activateAR: true //When the platform allows automatically activates the AR mode as soon as the data is ready
        });

        arControl.on("computeStart", (e) => {
          overlay.style.display = "inherit";
        })

        arControl.on("computeEnd", (e) => {
          overlay.style.display = "none";
        })

        map.addControl(arControl, "top-left");

        const geojson = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
        map.addSource('gps_tracks', {
          'type': 'geojson',
          'data': geojson
        });
        map.addLayer({
          'id': 'grand_teton',
          'type': 'line',
          'source': 'gps_tracks',
          'layout': {},
          'paint': {
            'line-color': '#e11',
            'line-width': 4
          }
        });
      })

    </script>
  </body>
</html>
```

## Related examples

### [Custom AR experience](https://docs.maptiler.com/sdk-js/examples/ar-control-custom/)

Examples

Customize the appearance of the augmented reality map control.

### [Start with AR maps](https://docs.maptiler.com/sdk-js/examples/ar-control/)

Examples

Add an AR control button to map 3D viewports.

### [Trigger AR control actions](https://docs.maptiler.com/sdk-js/examples/ar-control-no-button/)

Examples

Trigger AR map control actions using keyboard input.

### [QR code to access AR maps](https://docs.maptiler.com/sdk-js/examples/ar-control-qr/)

Examples

Provide a QR code to access mobile AR maps.
