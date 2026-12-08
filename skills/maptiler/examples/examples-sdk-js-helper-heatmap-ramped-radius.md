# Source: https://docs.maptiler.com/sdk-js/examples/helper-heatmap-ramped-radius/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Heatmap layer custom radius (heatmap helper) | JavaScript maps SDK"
description: "Implement custom zoom-ramping radius in heatmap layers."
---

# Heatmap layer custom radius (heatmap helper)

This example shows how to add a heatmap layer to the map by utilizing the heatmap layer helper, along with a customized zoom-ramping radius. You can access the sample data by downloading the [US schools example data](https://docs.maptiler.com/sdk-js/assets/schools.geojson).

The radius, which can be adjusted based on custom properties, is also internally adjusted in conjunction with zoom values.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { Map, MapStyle, config, helpers } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
    container: 'map',
    zoom: 8.06,
    center: [-89.755, 35.073],
    style: MapStyle.DATAVIZ.LIGHT
});

map.on('load', async function () {
  await helpers.addHeatmap(map, {
    data: 'https://docs.maptiler.com/sdk-js/assets/schools.geojson',
    radius: [
      {zoom: 2, value: 5 },
      {zoom: 5, value: 10 },
      {zoom: 10, value: 15 },
      {zoom: 15, value: 40 },
      {zoom: 20, value: 100 },
    ],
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
  <title>Heatmap layer custom radius (heatmap helper) | NPM example</title>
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
<title>Heatmap helper</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
<style>
  body {margin: 0; padding: 0;}
  #map {position: absolute; top: 0; bottom: 0; width: 100%;}
</style>
</head>
<body>
<div id="map"></div>

<script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
        container: 'map',
        zoom: 8.06,
        center: [-89.755, 35.073],
        style: maptilersdk.MapStyle.DATAVIZ.LIGHT
    });

    map.on('load', async function () {
      await maptilersdk.helpers.addHeatmap(map, {
        data: 'https://docs.maptiler.com/sdk-js/assets/schools.geojson',
        radius: [
          {zoom: 2, value: 5 },
          {zoom: 5, value: 10 },
          {zoom: 10, value: 15 },
          {zoom: 15, value: 40 },
          {zoom: 20, value: 100 },
        ],
      });
    });

</script>
</body>
</html>
```

## Related examples

### [Heatmap layer (heatmap helper)](https://docs.maptiler.com/sdk-js/examples/helper-heatmap-minimal/)

Examples

Quickly add a heatmap layer using the heatmap helper.

### [Create a heatmap layer](https://docs.maptiler.com/sdk-js/examples/heatmap-layer/)

Examples

Visualize point data frequency using a custom heatmap layer.

### [Heatmap layer radius and weight by property (heatmap helper)](https://docs.maptiler.com/sdk-js/examples/helper-heatmap-radius-weight-property/)

Examples

Control heatmap radius and weight using data properties.

### [Point layer cluster (point helper)](https://docs.maptiler.com/sdk-js/examples/helper-point-cluster/)

Examples

Add clustered point layer using MapTiler point helper.
