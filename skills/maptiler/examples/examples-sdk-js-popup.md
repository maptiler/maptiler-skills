# Source: https://docs.maptiler.com/sdk-js/examples/popup/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Display a popup | JavaScript maps SDK"
description: "Add an information popup to the map."
---

# Display a popup

Add a [`Popup`](https://docs.maptiler.com/sdk-js/api/markers/#popup) to the map.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, Popup } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
    container: 'map',
    style: MapStyle.STREETS, 
    center: [-96, 37.8],
    zoom: 3
});

// closeOnClick: false keeps the popup open when the user clicks elsewhere on the map.
// A popup that isn't attached to a marker is shown with addTo(map).
const popup = new Popup({ closeOnClick: false })
    .setLngLat([-96, 37.8])
    .setHTML('<h1>Hello World!</h1>')
    .addTo(map);
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Display a popup | NPM example</title>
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
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Display a popup</title>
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
        style: maptilersdk.MapStyle.STREETS, 
        center: [-96, 37.8],
        zoom: 3
    });

    // closeOnClick: false keeps the popup open when the user clicks elsewhere on the map.
    // A popup that isn't attached to a marker is shown with addTo(map).
    const popup = new maptilersdk.Popup({ closeOnClick: false })
        .setLngLat([-96, 37.8])
        .setHTML('<h1>Hello World!</h1>')
        .addTo(map);
</script>
</body>
</html>
```

## Related examples

### [Display a popup on hover](https://docs.maptiler.com/sdk-js/examples/popup-on-hover/)

Examples

Show a popup when hovering over a custom marker.

### [Show polygon information on click](https://docs.maptiler.com/sdk-js/examples/polygon-popup-on-click/)

Examples

Display a popup when a user clicks a polygon.

### [Weather custom popup](https://docs.maptiler.com/sdk-js/examples/weather-custom-popup/)

Examples

Create highly customizable popups for weather maps using MarkerLayout.

### [Attach a popup to a marker instance](https://docs.maptiler.com/sdk-js/examples/set-popup/)

Examples

Attach and display a popup to a map marker.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [LngLat](https://docs.maptiler.com/sdk-js/api/geography/#lnglat)
-   [Popup](https://docs.maptiler.com/sdk-js/api/markers/#popup)
