# Source: https://docs.maptiler.com/sdk-js/examples/fitbounds/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Fit a map to a bounding box | JavaScript maps SDK"
description: "Fit map to a specific area using fitBounds method."
---

# Fit a map to a bounding box

Use [`fitBounds`](https://docs.maptiler.com/sdk-js/api/map/#map#fitbounds) to show a specific area of the map in view, regardless of the pixel size of the map.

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
    style: MapStyle.STREETS, 
    center: [-74.5, 40],
    zoom: 9
});

document.getElementById('fit').addEventListener('click', function () {
    map.fitBounds([
        [32.958984, -5.353521],
        [43.50585, 5.615985]
    ]);
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Fit a map to a bounding box | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <style>
  #fit {
      display: block;
      position: relative;
      margin: 0px auto;
      width: 50%;
      height: 40px;
      padding: 10px;
      border: none;
      border-radius: 3px;
      font-size: 12px;
      text-align: center;
      color: #fff;
      background: #ee8a65;
  }
  </style>
  <div id="map"></div>
  <br />
  <button id="fit">Fit to Kenya</button>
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
  <title>Fit a map to a bounding box</title>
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

    #fit {
      display: block;
      position: relative;
      margin: 0px auto;
      width: 50%;
      height: 40px;
      padding: 10px;
      border: none;
      border-radius: 3px;
      font-size: 12px;
      text-align: center;
      color: #fff;
      background: #ee8a65;
    }
  </style>
</head>

<body>
  <div id="map"></div>
  <br />
  <button id="fit">Fit to Kenya</button>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [-74.5, 40],
      zoom: 9
    });

    document.getElementById('fit').addEventListener('click', function () {
      map.fitBounds([
        [32.958984, -5.353521],
        [43.50585, 5.615985]
      ]);
    });
  </script>
</body>

</html>
```

## Related examples

### [Fit to the bounds of a lineString](https://docs.maptiler.com/sdk-js/examples/zoomto-linestring/)

Examples

Get the bounds of a lineString.

### [Restrict map panning to an area](https://docs.maptiler.com/sdk-js/examples/restrict-bounds/)

Examples

Prevent map panning by setting maximum bounds.

### [Fly to a location](https://docs.maptiler.com/sdk-js/examples/flyto/)

Examples

Smoothly interpolate between locations using the flyTo animation.

### [Center map by visitor’s country IP](https://docs.maptiler.com/sdk-js/examples/ip-country-map/)

Tutorials

This tutorial shows how to center map based on the visitor’s country bounds using the MapTiler Geolocation API.
