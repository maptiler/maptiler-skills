# Source: https://docs.maptiler.com/sdk-js/examples/disable-scroll-zoom/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Disable scroll zoom | JavaScript maps SDK"
description: "Prevent scroll actions from zooming your interactive map."
---

# Disable scroll zoom

Disable scroll zoom to prevent scroll from zooming a map.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { Map, MapStyle, config } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
    container: 'map', // container id
    style: MapStyle.STREETS,
    center: [151.21395, -33.86828], // starting position
    zoom: 12.18 // starting zoom
});

// disable map zoom when using scroll
map.scrollZoom.disable();
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Disable scroll zoom | NPM example</title>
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
<title>Disable scroll zoom</title>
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
        center: [151.21395, -33.86828], // starting position
        zoom: 12.18 // starting zoom
    });

    // disable map zoom when using scroll
    map.scrollZoom.disable();
</script>
</body>
</html>
```

## Related examples

### [Disable map rotation](https://docs.maptiler.com/sdk-js/examples/disable-rotation/)

Examples

Prevent users from rotating your interactive map.

### [Toggle interactions](https://docs.maptiler.com/sdk-js/examples/toggle-interaction-handlers/)

Examples

Enable or disable specific user interaction handlers on maps.

### [Hide map navigation controls](https://docs.maptiler.com/sdk-js/examples/navigation/)

Tutorials

Hide the map navigation and zoom controls.

### [Create a non-interactive map](https://docs.maptiler.com/sdk-js/examples/interactive-false/)

Examples

Disable interactivity to create a static map.
