# Source: https://docs.maptiler.com/sdk-js/examples/fullscreen/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "View a fullscreen map | JavaScript maps SDK"
description: "Toggle between the current map view and fullscreen mode."
---

# View a fullscreen map

Toggle between the current display and fullscreen mode.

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
    container: 'map', // container id
    style: MapStyle.STREETS,
    center: [11.255, 43.77], // starting position
    zoom: 13, // starting zoom
    fullscreenControl: true
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>View a fullscreen map | NPM example</title>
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
<title>View a fullscreen map</title>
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
        container: 'map', // container id
        style: maptilersdk.MapStyle.STREETS,
        center: [11.255, 43.77], // starting position
        zoom: 13, // starting zoom
        fullscreenControl: true
    });

</script>
</body>
</html>
```

## Related examples

### [Hide map navigation controls](https://docs.maptiler.com/sdk-js/examples/navigation/)

Tutorials

Hide the map navigation and zoom controls.

### [Geolocate control (GPS)](https://docs.maptiler.com/sdk-js/examples/geolocate-control/)

Tutorials

Enable GPS location tracking using the geolocate map control.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [FullscreenControl](https://docs.maptiler.com/sdk-js/api/controls/#fullscreencontrol)
