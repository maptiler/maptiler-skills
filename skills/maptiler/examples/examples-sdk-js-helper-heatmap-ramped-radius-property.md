# Source: https://docs.maptiler.com/sdk-js/examples/helper-heatmap-ramped-radius-property/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Heatmap layer custom radius by property (heatmap helper) | JavaScript maps SDK"
description: "Apply property-ramping radius configurations to heatmap layers."
---

# Heatmap layer custom radius by property (heatmap helper)

This example demonstrates the process of incorporating a heatmap layer onto the map by utilizing the heatmap layer helper. It involves adding a custom property-ramping radius to the heatmap layer. To replicate this example, download the [US schools sample data](https://docs.maptiler.com/sdk-js/assets/schools.geojson).

Additionally, the heatmap layer is internally ramped with zoom values to enhance its functionality.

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
    zoom: 11.51,
    center: [-81.4158, 28.5213],
    style: MapStyle.DATAVIZ.LIGHT
});

map.on('load', async function () {
  await helpers.addHeatmap(map, {
    data: 'https://docs.maptiler.com/sdk-js/assets/schools.geojson',
    property: "students",
    radius: [
      {propertyValue: 500, value: 20},
      {propertyValue: 6000, value: 200},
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
  <title>Heatmap layer custom radius by property (heatmap helper) | NPM example</title>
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
        zoom: 11.51,
        center: [-81.4158, 28.5213],
        style: maptilersdk.MapStyle.DATAVIZ.LIGHT
    });

    map.on('load', async function () {
      await maptilersdk.helpers.addHeatmap(map, {
        data: 'https://docs.maptiler.com/sdk-js/assets/schools.geojson',
        property: "students",
        radius: [
          {propertyValue: 500, value: 20},
          {propertyValue: 6000, value: 200},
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

### [Heatmap layer weight (heatmap helper)](https://docs.maptiler.com/sdk-js/examples/helper-heatmap-weight/)

Examples

Use data properties as weight values for heatmap layers.

### [Point layer cluster (point helper)](https://docs.maptiler.com/sdk-js/examples/helper-point-cluster/)

Examples

Add clustered point layer using MapTiler point helper.
