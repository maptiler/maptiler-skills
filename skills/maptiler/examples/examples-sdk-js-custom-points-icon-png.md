# Source: https://docs.maptiler.com/sdk-js/examples/custom-points-icon-png/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to add a custom icon (PNG) to a point layer | JavaScript maps SDK"
description: "Display a point layer using custom PNG icons."
---

# How to add a custom icon (PNG) to a point layer

This example shows how to make a map with pins to display a point layer from a [MapTiler Tileset](https://cloud.maptiler.com/tiles/) using a custom PNG icon.

Download the [underground sample icon](https://docs.maptiler.com/sdk-js/examples/custom-points-icon-png/underground.png), The icon is from the [Maps Icons Collection](https://mapicons.mapsmarker.com).

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { Map, MapStyle, config } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';

const map = new Map({
  container: 'map',
  style: MapStyle.BASE,
  center: [-73.9066, 40.7314], // starting position [lng, lat]
  zoom: 10.21, // starting zoom
});

map.on('load', async function() {
    const image = await map.loadImage('https://docs.maptiler.com/sdk-js/examples/custom-points-icon-png/underground.png');

    map.addImage('pinMetro', image.data);

    map.addSource('points', {
      type: 'vector',
      url: "https://api.maptiler.com/tiles/YOUR_MAPTILER_TILESET_ID_HERE/tiles.json"
    });

    map.addLayer({
      'id': 'points',
      'type': 'symbol',
      'source': 'points',
      'source-layer': 'YOUR_TILESET_LAYER_HERE',
      'layout': {
        'icon-image': 'pinMetro',
        'icon-size': ['*', ['get', 'scalerank'] ,0.01]
      },
      'paint': {}
    });

  });
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add custom icon (PNG) to a point layer</title>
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
body {margin: 0; padding: 0;}
#map {position: absolute; top: 0; bottom: 0; width: 100%;}
```

### Basic JavaScript setup

```html
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Add custom icon (PNG) to a point layer</title>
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
      center: [-73.9066, 40.7314], // starting position [lng, lat]
      zoom: 10.21, // starting zoom
    });

    map.on('load', async function () {
      const image = await map.loadImage('https://docs.maptiler.com/sdk-js/examples/custom-points-icon-png/underground.png');

      map.addImage('pinMetro', image.data);

      map.addSource('points', {
        type: 'vector',
        url: "https://api.maptiler.com/tiles/YOUR_MAPTILER_TILESET_ID_HERE/tiles.json"
      });

      map.addLayer({
        'id': 'points',
        'type': 'symbol',
        'source': 'points',
        'source-layer': 'YOUR_TILESET_LAYER_HERE',
        'layout': {
          'icon-image': 'pinMetro',
          'icon-size': ['*', ['get', 'scalerank'], 0.01]
        },
        'paint': {}
      });

    });

  </script>
</body>

</html>
```

Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.

Replace `YOUR_MAPTILER_TILESET_ID_HERE` with your actual [MapTiler Tileset ID](https://cloud.maptiler.com/tiles/).

Replace `YOUR_TILESET_LAYER_HERE` with the name of the **source layer** in your tileset. You’ll find it on your tileset’s page in [MapTiler Tiles](https://cloud.maptiler.com/tiles/).

## Related examples

### [Add custom icon (SVG) to a point layer](https://docs.maptiler.com/sdk-js/examples/custom-points-icon-svg/)

Examples

Display a point layer using custom SVG icons.

### [Add custom icons with markers](https://docs.maptiler.com/sdk-js/examples/custom-marker-icons/)

Examples

Add custom marker icons to your map.

### [GeoJSON point layer](https://docs.maptiler.com/sdk-js/examples/geojson-point/)

Tutorials

Add a GeoJSON point overlay to your map application.

### [Add an icon to the map](https://docs.maptiler.com/sdk-js/examples/add-image/)

Examples

Add icons from external URLs to symbol map layers.
