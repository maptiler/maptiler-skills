# Source: https://docs.maptiler.com/sdk-js/examples/helper-heatmap-radius-weight-property/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Heatmap layer radius and weight by property (heatmap helper) | JavaScript maps SDK"
description: "Control heatmap radius and weight using data properties."
---

# Heatmap layer radius and weight by property (heatmap helper)

This example shows how to add a heatmap layer to the map, simultaneously controlling the radius and weight based on a property using the heatmap layer helper. Download the sample data [here](https://docs.maptiler.com/sdk-js/assets/schools.geojson).

Since zoomCompensation is disabled in this example, it is recommended to view the map specifically on z12.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { Map, MapStyle, config, ColorRampCollection, helpers } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
    container: 'map',
    zoom: 12,
    center: [-77.01162, 38.94189],
    style: MapStyle.DATAVIZ.DARK
});

map.on('load', async function () {
  await helpers.addHeatmap(map, {
    data: 'https://docs.maptiler.com/sdk-js/assets/schools.geojson',
    property: "students",
    radius: [
      {propertyValue: 100, value: 15},
      {propertyValue: 800, value: 50},
    ],
    weight: [
      {propertyValue: 100, value: 0.1},
      {propertyValue: 800, value: 1},
    ],
    colorRamp: ColorRampCollection.MAGMA,
    zoomCompensation: false,
    opacity: 0.7,
    intensity: 1.2,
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
  <title>Heatmap layer radius and weight by property (heatmap helper) | NPM example</title>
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
        zoom: 12,
        center: [-77.01162, 38.94189],
        style: maptilersdk.MapStyle.DATAVIZ.DARK
    });

    map.on('load', async function () {
      await maptilersdk.helpers.addHeatmap(map, {
        data: 'https://docs.maptiler.com/sdk-js/assets/schools.geojson',
        property: "students",
        radius: [
          {propertyValue: 100, value: 15},
          {propertyValue: 800, value: 50},
        ],
        weight: [
          {propertyValue: 100, value: 0.1},
          {propertyValue: 800, value: 1},
        ],
        colorRamp: maptilersdk.ColorRampCollection.MAGMA,
        zoomCompensation: false,
        opacity: 0.7,
        intensity: 1.2,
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

### [Heatmap layer no zoom compensation (heatmap helper)](https://docs.maptiler.com/sdk-js/examples/helper-heatmap-no-zoom-compensation/)

Examples

Create heatmap layers without zoom-based radius compensation.

### [Point layer cluster (point helper)](https://docs.maptiler.com/sdk-js/examples/helper-point-cluster/)

Examples

Add clustered point layer using MapTiler point helper.
