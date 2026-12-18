# Source: https://docs.maptiler.com/sdk-js/examples/move-marker/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Moving marker on click | JavaScript maps SDK"
description: "Move a map marker by clicking on it."
---

# Moving marker on click

This example demonstrates how to reposition a marker by clicking on the map. By utilizing the map’s `click` event, we can dynamically update the marker’s location to match the exact coordinates where the user has clicked. This interactive functionality allows for seamless marker placement and movement across the map.

Click on the map to move the marker.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, Marker } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = "YOUR_MAPTILER_API_KEY";
const map = new Map({
  container: "map",
  style: MapStyle.STREETS,
  center: [12.550343, 55.665957], // [longitude, latitude]: longitude goes first
  zoom: 9,
});
const marker = new Marker().setLngLat([12.550343, 55.665957]);
// Add markers with map.addMarker(); marker.addTo(map) is deprecated in SDK v5.
map.addMarker(marker);

map.on("click", (evt) => {
  // Move the existing marker instead of adding a new one on every click.
  marker.setLngLat(evt.lngLat);
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Move a marker | NPM example</title>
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
<!doctype html>
<html>

<head>
  <meta charset="utf-8" />
  <title>Move a marker</title>
  <meta name="viewport" content="initial-scale=1,maximum-scale=1,user-scalable=no" />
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
    maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
    const map = new maptilersdk.Map({
      container: "map",
      style: maptilersdk.MapStyle.STREETS,
      center: [12.550343, 55.665957], // [longitude, latitude]: longitude goes first
      zoom: 9,
    });
    const marker = new maptilersdk.Marker().setLngLat([12.550343, 55.665957]);
    // Add markers with map.addMarker(); marker.addTo(map) is deprecated in SDK v5.
    map.addMarker(marker);

    map.on("click", (evt) => {
      // Move the existing marker instead of adding a new one on every click.
      marker.setLngLat(evt.lngLat);
    });
  </script>
</body>

</html>
```

## Related examples

### [Display marker](https://docs.maptiler.com/sdk-js/examples/default-marker/)

Tutorials

Learn how to add a default marker to your map.

### [Add an icon to the map](https://docs.maptiler.com/sdk-js/examples/add-image/)

Examples

Add icons from external URLs to symbol map layers.

### [Attach a popup to a marker instance](https://docs.maptiler.com/sdk-js/examples/set-popup/)

Examples

Attach and display a popup to a map marker.

### [Filtered Marker Layout](https://docs.maptiler.com/sdk-js/examples/marker-layout-basic/)

Examples

Create non-colliding marker overlays to display the information from the city and town label layers.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Marker](https://docs.maptiler.com/sdk-js/api/markers/#marker)
