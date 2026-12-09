# Source: https://docs.maptiler.com/sdk-js/examples/3d-buildings/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Display buildings in 3D | JavaScript maps SDK"
description: "Use extrusions to display height of buildings in 3D."
---

# Display buildings in 3D

Display the height of buildings in 3D using [extrusions](https://docs.maptiler.com/gl-style-specification/layers/#fill-extrusion).

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
  container: 'map',
  style: MapStyle.BASE,
  center: [-74.0066, 40.7135],
  zoom: 15.5,
  pitch: 45,
  bearing: -17.6,
});

// The 'building' layer in the MapTiler Planet vector source contains building-height data.
// MapTiler Planet: https://www.maptiler.com/planet/.
map.on('load', function () {
  // Find the first label layer, so the buildings can be inserted below it and labels stay readable.
  // Learn how to find specific layer id https://docs.maptiler.com/sdk-js/examples/geojson-layer-in-stack/#learn-more
  const layers = map.getStyle().layers;

  let labelLayerId;
  for (let i = 0; i < layers.length; i++) {
    if (layers[i].type === 'symbol' && layers[i].layout['text-field']) {
      labelLayerId = layers[i].id;
      break;
    }
  }

  map.addLayer(
    {
      "id": "Building 3D",
      "source": "maptiler_planet", // read more about MapTiler Planet: https://docs.maptiler.com/schema/planet/
      "type": "fill-extrusion",
      "source-layer": "building",
      "filter": [
        "!has",
        "hide_3d"
      ], // filter out buildings that should not be displayed in 3D
      "minzoom": 15, // buildings are only drawn at street level, where they're big enough to see
      "paint": {
        "fill-extrusion-color": "hsl(44,14%,79%)",
        "fill-extrusion-height": {
          "property": "height",
          "type": "identity"
        },
        "fill-extrusion-opacity": 0.6
      },

    }, labelLayerId
  );
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Display buildings in 3D | NPM example</title>
  <link rel="stylesheet" href="./style.css">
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
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Display buildings in 3D</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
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
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.BASE,
      center: [-74.0066, 40.7135],
      zoom: 15.5,
      pitch: 45,
      bearing: -17.6,
    });

    // The 'building' layer in the MapTiler Planet vector source contains building-height data.
    // MapTiler Planet: https://www.maptiler.com/planet/.
    map.on('load', function () {
      // Find the first label layer, so the buildings can be inserted below it and labels stay readable.
      // Learn how to find specific layer id https://docs.maptiler.com/sdk-js/examples/geojson-layer-in-stack/#learn-more
      const layers = map.getStyle().layers;

      let labelLayerId;
      for (let i = 0; i < layers.length; i++) {
        if (layers[i].type === 'symbol' && layers[i].layout['text-field']) {
          labelLayerId = layers[i].id;
          break;
        }
      }

      map.addLayer(
        {
          "id": "Building 3D",
          "source": "maptiler_planet", // read more about MapTiler Planet: https://docs.maptiler.com/schema/planet/
          "type": "fill-extrusion",
          "source-layer": "building",
          "filter": [
            "!has",
            "hide_3d"
          ], // filter out buildings that should not be displayed in 3D
          "minzoom": 15, // buildings are only drawn at street level, where they're big enough to see
          "paint": {
            "fill-extrusion-color": "hsl(44,14%,79%)",
            "fill-extrusion-height": {
              "property": "height",
              "type": "identity"
            },
            "fill-extrusion-opacity": 0.6
          },

        }, labelLayerId
      );
    });
  </script>
</body>

</html>
```

## Related examples

### [Extrude polygons for 3D indoor mapping](https://docs.maptiler.com/sdk-js/examples/3d-extrusion-floorplan/)

Examples

Create a 3D indoor map with fill extrude height.

### [Add a 3D model with three.js](https://docs.maptiler.com/sdk-js/examples/add-3d-model/)

Examples

Add 3D models using custom layers and three.js.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Fill-extrusion](https://docs.maptiler.com/sdk-js/api/layers/#fill-extrusion)
