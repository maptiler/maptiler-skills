# Source: https://docs.maptiler.com/sdk-js/examples/animate-marker/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Animate a marker | JavaScript maps SDK"
description: "Animate map marker positions by updating locations each frame."
---

# Animate a marker

Update the location of a [`Marker`](https://docs.maptiler.com/sdk-js/api/markers/#marker) on each frame to animate its position. The marker moves along a circular path.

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
  center: [0, 0],
  zoom: 2,
});

const marker = new Marker();
// Add markers with map.addMarker(); marker.addTo(map) is deprecated in SDK v5.
map.addMarker(marker);

function animateMarker(timestamp) {
  const radius = 20;

  // Move the same marker instead of creating a new one on every frame.
  // Dividing the timestamp (in milliseconds) by 1000 sets the speed to one radian per second.
  marker.setLngLat([
    Math.cos(timestamp / 1000) * radius,
    Math.sin(timestamp / 1000) * radius,
  ]);

  // requestAnimationFrame runs once per screen repaint and pauses in background tabs, unlike setInterval.
  requestAnimationFrame(animateMarker);
}

// Start the animation.
requestAnimationFrame(animateMarker);
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Animate a marker | NPM example</title>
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
<html lang="en">

<head>
  <meta charset="UTF-8" />
  <meta http-equiv="X-UA-Compatible" content="IE=edge" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Animate a marker</title>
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
      center: [0, 0],
      zoom: 2,
    });

    const marker = new maptilersdk.Marker();
    // Add markers with map.addMarker(); marker.addTo(map) is deprecated in SDK v5.
    map.addMarker(marker);

    function animateMarker(timestamp) {
      const radius = 20;

      // Move the same marker instead of creating a new one on every frame.
      // Dividing the timestamp (in milliseconds) by 1000 sets the speed to one radian per second.
      marker.setLngLat([
        Math.cos(timestamp / 1000) * radius,
        Math.sin(timestamp / 1000) * radius,
      ]);

      // requestAnimationFrame runs once per screen repaint and pauses in background tabs, unlike setInterval.
      requestAnimationFrame(animateMarker);
    }

    // Start the animation.
    requestAnimationFrame(animateMarker);
  </script>
</body>

</html>
```

## Related examples

### [Animate a line](https://docs.maptiler.com/sdk-js/examples/animate-a-line/)

Examples

Animate lines by updating GeoJSON sources on every frame.

### [Add an animated icon to the map](https://docs.maptiler.com/sdk-js/examples/add-image-animated/)

Examples

Add animated icons generated at runtime using Canvas API.

### [Animate a point along a route](https://docs.maptiler.com/sdk-js/examples/animate-point-along-route/)

Examples

Smoothly animate a point along a route using Turf.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Marker](https://docs.maptiler.com/sdk-js/api/markers/#marker)
