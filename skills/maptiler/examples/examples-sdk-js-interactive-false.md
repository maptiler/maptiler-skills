# Source: https://docs.maptiler.com/sdk-js/examples/interactive-false/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Create a non-interactive map | JavaScript maps SDK"
description: "Disable interactivity to create a static map."
---

# Create a non-interactive map

The [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/) is a mapping library designed for creating _interactive maps_, but you can also disable the interactivity and simulate a _static map_.

To get a simple non-interactive map, it’s typically much easier and more lightweight to [generate a static map image](https://docs.maptiler.com/guides/maps-apis/static-maps/static-maps-for-your-web/) via our [Static maps API](https://docs.maptiler.com/cloud/api/static-maps/). However, you may prefer to use the SDK JS in these cases:

-   You already have a complex interactive map implemented and just want a simple way to switch it to non-interactive.
-   You need to add special features and custom data to your map, so the [markers](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-markers/) and [lines](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-lines/) that a static map allows aren’t sufficient.

To make your map non-interactive with MapTiler SDK JS, build your map as usual and then add the parameter `interactive: false`. The following map and code block show the result and the complete code.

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
    container: 'map',
    style: MapStyle.STREETS, 
    center: [-74.5, 40],
    zoom: 9,
    // causes pan & zoom handlers not to be applied, similar to
    // .dragging.disable() and other handler .disable() funtions in Leaflet.
    interactive: false,
    navigationControl: false,
    geolocateControl: false
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Display a non-interactive map | NPM example</title>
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
<title>Display a non-interactive map</title>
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
        center: [-74.5, 40],
        zoom: 9,
        // causes pan & zoom handlers not to be applied, similar to
        // .dragging.disable() and other handler .disable() funtions in Leaflet.
        interactive: false,
        navigationControl: false,
        geolocateControl: false
    });
</script>
</body>
</html>
```

## Related examples

### [Disable map rotation](https://docs.maptiler.com/sdk-js/examples/disable-rotation/)

Examples

Prevent users from rotating your interactive map.

### [Fly to a location](https://docs.maptiler.com/sdk-js/examples/flyto/)

Examples

Smoothly interpolate between locations using the flyTo animation.

### [Hide map navigation controls](https://docs.maptiler.com/sdk-js/examples/navigation/)

Tutorials

Hide the map navigation and zoom controls.

### [Disable scroll zoom](https://docs.maptiler.com/sdk-js/examples/disable-scroll-zoom/)

Examples

Prevent scroll actions from zooming your interactive map.
