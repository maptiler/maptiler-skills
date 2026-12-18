# Source: https://docs.maptiler.com/sdk-js/examples/drag-a-marker/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Create a draggable marker | JavaScript maps SDK"
description: "Create a draggable marker and display its map coordinates."
---

# Create a draggable marker

Drag the [`Marker`](https://docs.maptiler.com/sdk-js/api/markers/#marker) to a new location on a map and populate its coordinates in a display.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, Marker } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = "YOUR_MAPTILER_API_KEY";
const coordinates = document.getElementById("coordinates");
const map = new Map({
  container: "map",
  style: MapStyle.STREETS,
  center: [0, 0],
  zoom: 2,
});

const marker = new Marker({
  draggable: true,
}).setLngLat([0, 0]);

// Add markers with map.addMarker(); marker.addTo(map) is deprecated in SDK v5.
map.addMarker(marker);

function onDragEnd() {
  const lngLat = marker.getLngLat();
  coordinates.style.display = "block";
  coordinates.innerHTML = "Longitude: " + lngLat.lng + "<br />Latitude: " + lngLat.lat;
}

// Listen to dragend, not drag: drag fires on every mouse move, and the position
// is only needed once the marker is dropped.
marker.on("dragend", onDragEnd);
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Create a draggable Marker | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
  <pre id="coordinates" class="coordinates"></pre>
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

.coordinates {
  background: rgba(0, 0, 0, 0.5);
  color: #fff;
  position: absolute;
  bottom: 40px;
  left: 10px;
  padding: 5px 10px;
  margin: 0;
  font-size: 11px;
  line-height: 18px;
  border-radius: 3px;
  display: none;
}
```

### Basic JavaScript setup

```html
<html lang="en">

<head>
  <meta charset="UTF-8" />
  <meta http-equiv="X-UA-Compatible" content="IE=edge" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Create a draggable Marker</title>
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

    .coordinates {
      background: rgba(0, 0, 0, 0.5);
      color: #fff;
      position: absolute;
      bottom: 40px;
      left: 10px;
      padding: 5px 10px;
      margin: 0;
      font-size: 11px;
      line-height: 18px;
      border-radius: 3px;
      display: none;
    }
  </style>
</head>

<body>
  <div id="map"></div>
  <pre id="coordinates" class="coordinates"></pre>

  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
    const coordinates = document.getElementById("coordinates");
    const map = new maptilersdk.Map({
      container: "map",
      style: maptilersdk.MapStyle.STREETS,
      center: [0, 0],
      zoom: 2,
    });

    const marker = new maptilersdk.Marker({
      draggable: true,
    }).setLngLat([0, 0]);

    // Add markers with map.addMarker(); marker.addTo(map) is deprecated in SDK v5.
    map.addMarker(marker);

    function onDragEnd() {
      const lngLat = marker.getLngLat();
      coordinates.style.display = "block";
      coordinates.innerHTML = "Longitude: " + lngLat.lng + "<br />Latitude: " + lngLat.lat;
    }

    // Listen to dragend, not drag: drag fires on every mouse move, and the position
    // is only needed once the marker is dropped.
    marker.on("dragend", onDragEnd);
  </script>
</body>

</html>
```

## Related examples

### [Create a draggable point](https://docs.maptiler.com/sdk-js/examples/drag-a-point/)

Examples

Create a draggable point and display its map coordinates.

### [Animate a point along a route](https://docs.maptiler.com/sdk-js/examples/animate-point-along-route/)

Examples

Smoothly animate a point along a route using Turf.

### [Animate a point](https://docs.maptiler.com/sdk-js/examples/animate-point-along-line/)

Examples

Animate a point position using GeoJSON frame updates.

### [Display a popup on click](https://docs.maptiler.com/sdk-js/examples/popup-on-click/)

Examples

Display a popup when a user clicks a symbol.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Marker](https://docs.maptiler.com/sdk-js/api/markers/#marker)
