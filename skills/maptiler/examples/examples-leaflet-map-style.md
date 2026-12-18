# Source: https://docs.maptiler.com/leaflet/examples/map-style/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Leaflet built-in basemap styles | Leaflet"
description: "Change MapTiler basemap styles easily using Leaflet JS maps."
---

# Leaflet built-in basemap styles

This tutorial shows how to change the basemap (background map) style. Our built-in styles are designed to make it easier for you to create beautiful maps, without the need for extra coding or worrying about outdated versions. Check out the [list of built-in styles](https://github.com/maptiler/maptiler-sdk-js#many-styles-to-choose-from).

### NPM module setup

```bash
npm install --save @maptiler/leaflet-maptilersdk leaflet
```

#### main.js

```js
import { MaptilerLayer, MapStyle } from '@maptiler/leaflet-maptilersdk';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

const key = 'YOUR_MAPTILER_API_KEY';

const map = L.map('map').setView([50, 20], 4);
const mtLayer = new MaptilerLayer({
  apiKey: key,
  style: MapStyle.STREETS, // optional
}).addTo(map);

document.getElementById('buttons').addEventListener('click', function (event) {
  let style = MapStyle.STREETS;
  // Retrieve basemap style based on button id
  switch (event.target.id) {
    case "streets":
      style = MapStyle.STREETS;
      break;
    case "outdoor":
      style = MapStyle.OUTDOOR;
      break;
    case "dark":
      style = MapStyle.DATAVIZ.DARK;
      break;
    case "light":
      style = MapStyle.DATAVIZ.LIGHT;
      break;
  }
  mtLayer.setStyle(style);
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Leaflet built-in basemap styles | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
  <ul id="buttons">
    <li id="streets" class="button">Streets</li>
    <li id="outdoor" class="button">Outdoor</li>
    <li id="dark" class="button">Dark</li>
    <li id="light" class="button">Light</li> 
  </ul>
  <script type="module" src="./main.js"></script>
</body>
</html>
```

#### style.css

```css
#map {position: absolute; top: 0; right: 0; bottom: 0; left: 0;}
#buttons {
  width: 90%;
  margin: 0 auto;
  z-index:1000;
  position:absolute;
  left: 40px;
}
.button {
  display: inline-block;
  position: relative;
  cursor: pointer;
  width: 20%;
  padding: 8px;
  border-radius: 3px;
  margin-top: 10px;
  font-size: 12px;
  text-align: center;
  color: #fff;
  background: #3174ff;
  font-family: sans-serif;
  font-weight: bold;
}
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
      #buttons {
        width: 90%;
        margin: 0 auto;
        z-index:1000;
        position:absolute;
        left: 40px;
      }
      .button {
        display: inline-block;
        position: relative;
        cursor: pointer;
        width: 20%;
        padding: 8px;
        border-radius: 3px;
        margin-top: 10px;
        font-size: 12px;
        text-align: center;
        color: #fff;
        background: #3174ff;
        font-family: sans-serif;
        font-weight: bold;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>
    <ul id="buttons">
      <li id="streets" class="button">Streets</li>
      <li id="outdoor" class="button">Outdoor</li>
      <li id="dark" class="button">Dark</li>
      <li id="light" class="button">Light</li> 
    </ul>
    <script>
      const key = 'YOUR_MAPTILER_API_KEY';

      const map = L.map('map').setView([50, 20], 4);
      const mtLayer = L.maptiler.maptilerLayer({
        apiKey: key,
        style: L.maptiler.MapStyle.STREETS, // optional
      }).addTo(map);

      document.getElementById('buttons').addEventListener('click', function (event) {
        let style = L.maptiler.MapStyle.STREETS;
        // Retrieve basemap style based on button id
        switch (event.target.id) {
          case "streets":
            style = L.maptiler.MapStyle.STREETS;
            break;
          case "outdoor":
            style = L.maptiler.MapStyle.OUTDOOR;
            break;
          case "dark":
            style = L.maptiler.MapStyle.DATAVIZ.DARK;
            break;
          case "light":
            style = L.maptiler.MapStyle.DATAVIZ.LIGHT;
            break;
        }
        mtLayer.setStyle(style);
      });
    </script>
  </body>
</html>
```

Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.

## Related examples

### [Custom Map](https://docs.maptiler.com/leaflet/examples/custom-map/)

Tutorials

Display custom MapTiler maps on web pages with Leaflet JS.

### [Multi-lingual map](https://docs.maptiler.com/leaflet/examples/map-language/)

Examples

Change the default map label language in Leaflet JS.
