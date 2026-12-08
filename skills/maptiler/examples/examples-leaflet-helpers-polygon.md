# Source: https://docs.maptiler.com/leaflet/examples/helpers-polygon/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Display thousands of polygons in Leaflet | Leaflet"
description: "Display thousands of polygons efficiently in Leaflet using maptilersdk."
---

# Display thousands of polygons in Leaflet

In this Leaflet JS example, you will learn how to handle thousands of polygons using the leaflet-maptilersdk plugin. Load large amounts of data into Leaflet without affecting the performance of your application.

This example shows how to add a polygon layer with a color ramp symbol that changes the fill color based on the map zoom level, with the help of the polygon layer helper. Download the [building’s sample data](https://docs.maptiler.com/sdk-js/assets/guixols.geojson).

### NPM module setup

```bash
npm install --save @maptiler/leaflet-maptilersdk leaflet
```

#### main.js

```js
import { MaptilerLayer, MapStyle } from '@maptiler/leaflet-maptilersdk';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

const map = L.map('map').setView([41.782993,3.030553], 14);
const mtLayer = new MaptilerLayer({
  apiKey: 'YOUR_MAPTILER_API_KEY',
  style: MapStyle.DATAVIZ.LIGHT, // optional
}).addTo(map);

mtLayer.on("ready", () => {     
  
  // Leverage the MapTiler SDK layer helpers to easily add polyline / point / polygon / heatmap layers
  mtLayer.addPolygon({
    data: 'https://docs.maptiler.com/sdk-js/assets/guixols.geojson',
    fillColor: [
      {zoom: 14, value: "#593895"},
      {zoom: 15, value: "#761FE8"},
      {zoom: 16, value: "#F1175D"},
      {zoom: 17, value: "#FB3A1B"},
      {zoom: 18, value: "#FBC935"},
      {zoom: 19, value: "#FFAA01"},
    ],
    outline: true,   
    outlineWidth: [
      {zoom: 14, value: 0},
      {zoom: 15, value: 1},
      {zoom: 16, value: 2},
      {zoom: 17, value: 3},
      {zoom: 18, value: 4},
      {zoom: 19, value: 5},
    ],
    outlineColor: [
      {zoom: 14, value: "#805CC2"},
      {zoom: 16, value: "#E25041"},
      {zoom: 18, value: "#FFD65F"},
    ],
    outlinePosition: "inside",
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
  <title>Display thousands of polygons in Leaflet | NPM example</title>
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
#map {position: absolute; top: 0; right: 0; bottom: 0; left: 0;}
```

### Basic JavaScript setup

```html
<!DOCTYPE html>
<html>
  <head>
    <meta name="viewport" content="initial-scale=1,maximum-scale=1,user-scalable=no" />
    <title>Vector Tiles in Leaflet JS</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script src="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.umd.min.js"></script>
    <link href="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.css" rel="stylesheet" />
    <script src="https://cdn.maptiler.com/leaflet-maptilersdk/v4.1.0/leaflet-maptilersdk.umd.min.js"></script>
    <style>
      #map {position: absolute; top: 0; right: 0; bottom: 0; left: 0;}
    </style>
  </head>
  <body>
    <div id="map"></div>
    <script>
      const map = L.map('map').setView([41.782993,3.030553], 14);
      const mtLayer = L.maptiler.maptilerLayer({
        apiKey: 'YOUR_MAPTILER_API_KEY',
        style: L.maptiler.MapStyle.DATAVIZ.LIGHT, // optional
      }).addTo(map);

      mtLayer.on("ready", () => {     
        
        // Leverage the MapTiler SDK layer helpers to easily add polyline / point / polygon / heatmap layers
        mtLayer.addPolygon({
          data: 'https://docs.maptiler.com/sdk-js/assets/guixols.geojson',
          fillColor: [
            {zoom: 14, value: "#593895"},
            {zoom: 15, value: "#761FE8"},
            {zoom: 16, value: "#F1175D"},
            {zoom: 17, value: "#FB3A1B"},
            {zoom: 18, value: "#FBC935"},
            {zoom: 19, value: "#FFAA01"},
          ],
          outline: true,   
          outlineWidth: [
            {zoom: 14, value: 0},
            {zoom: 15, value: 1},
            {zoom: 16, value: 2},
            {zoom: 17, value: 3},
            {zoom: 18, value: 4},
            {zoom: 19, value: 5},
          ],
          outlineColor: [
            {zoom: 14, value: "#805CC2"},
            {zoom: 16, value: "#E25041"},
            {zoom: 18, value: "#FFD65F"},
          ],
          outlinePosition: "inside",
        });

      });
    </script>
  </body>
</html>
```

Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.

## Learn more

Check out the [Polygon Layer Helper](https://docs.maptiler.com/sdk-js/api/helpers/#polygon) documentation and look at the [Polygon Helper examples](https://docs.maptiler.com/sdk-js/examples/?q=polygon+helper) to see the visualization possibilities.

## Related examples

### [Display thousands of lines in Leaflet](https://docs.maptiler.com/leaflet/examples/helpers-polyline/)

Examples

Display thousands of lines efficiently in Leaflet using maptilersdk.

### [Choropleth GeoJSON](https://docs.maptiler.com/leaflet/examples/choropleth-geojson/)

Tutorials

Create a styled choropleth map using GeoJSON and Leaflet.

### [GeoJSON Layer](https://docs.maptiler.com/leaflet/examples/geojson-polygon/)

Tutorials

Add GeoJSON polygon overlays to Leaflet JS maps.

### [Plotting millions of points in Leaflet](https://docs.maptiler.com/leaflet/examples/helpers-point/)

Examples

Display millions of points efficiently in Leaflet using maptilersdk.
