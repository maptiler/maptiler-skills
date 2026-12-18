# Source: https://docs.maptiler.com/sdk-js/examples/mouse-position/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Get coordinates of the mouse pointer | JavaScript maps SDK"
description: "Show mouse position on hover with coordinates."
---

# Get coordinates of the mouse pointer

Show mouse position on hover with pixel and latitude and longitude coordinates.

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
    style: MapStyle.STREETS, 
    center: [-122.42162, 37.78106], // [longitude, latitude]: longitude goes first
    zoom: 12.69
});

map.on('mousemove', function (e) {
    document.getElementById('info').innerHTML =
        // e.point is in screen pixels from the top-left corner of the map: use it for UI,
        // such as placing a tooltip. Use e.lngLat for geographic positions.
        JSON.stringify(e.point) +
        '<br />' +
        // wrap() keeps the longitude between -180 and 180, even after panning across the antimeridian.
        JSON.stringify(e.lngLat.wrap());
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Get coordinates of the mouse pointer | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <style type="text/css">
  #info {
      display: block;
      position: relative;
      margin: 0px auto;
      width: 50%;
      padding: 10px;
      border: none;
      border-radius: 3px;
      font-size: 12px;
      text-align: center;
      color: #222;
      background: #fff;
  }
  </style>
  <div id="map"></div>
  <pre id="info"></pre>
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
<title>Get coordinates of the mouse pointer</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
<style>
  body {margin: 0; padding: 0;}
  #map {position: absolute; top: 0; bottom: 0; width: 100%;}
</style>
</head>
<body>
<style type="text/css">
    #info {
        display: block;
        position: relative;
        margin: 0px auto;
        width: 50%;
        padding: 10px;
        border: none;
        border-radius: 3px;
        font-size: 12px;
        text-align: center;
        color: #222;
        background: #fff;
    }
</style>
<div id="map"></div>
<pre id="info"></pre>
<script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
        container: 'map',
        style: maptilersdk.MapStyle.STREETS, 
        center: [-122.42162, 37.78106], // [longitude, latitude]: longitude goes first
        zoom: 12.69
    });

    map.on('mousemove', function (e) {
        document.getElementById('info').innerHTML =
            // e.point is in screen pixels from the top-left corner of the map: use it for UI,
            // such as placing a tooltip. Use e.lngLat for geographic positions.
            JSON.stringify(e.point) +
            '<br />' +
            // wrap() keeps the longitude between -180 and 180, even after panning across the antimeridian.
            JSON.stringify(e.lngLat.wrap());
    });
</script>
</body>
</html>
```

## Related examples

### [Show drawn polygon area](https://docs.maptiler.com/sdk-js/examples/mapbox-gl-draw/)

Examples

Use mapbox-gl-draw to draw a polygon and Turf.js to calculate its area in square meters.

### [Measure distances](https://docs.maptiler.com/sdk-js/examples/measure/)

Examples

To calculate distances on the map, simply click on different points to create lines that will measure the distances using turf.length.

### [Get features under the mouse pointer](https://docs.maptiler.com/sdk-js/examples/queryrenderedfeatures/)

Examples

Show properties of hovered map elements with queryRenderedFeatures.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [LngLat](https://docs.maptiler.com/sdk-js/api/geography/#lnglat)
