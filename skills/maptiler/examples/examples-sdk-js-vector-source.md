# Source: https://docs.maptiler.com/sdk-js/examples/vector-source/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a vector tile source | JavaScript maps SDK"
description: "Add and display custom vector tile sources on maps."
---

# Add a vector tile source

Enhance your map by incorporating a [vector source](https://docs.maptiler.com/gl-style-specification/sources/#vector).

With the help of the [MapTiler Engine](https://www.maptiler.com/engine/), you can convert your data into vector tiles effortlessly. These tiles can then be [uploaded to the MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) with just a simple click, allowing you to seamlessly integrate your data into all of your web mapping applications.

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
    zoom: 13,
    center: [-122.447303, 37.753574]
});

map.on('load', function () {
    // A TileJSON URL lets the SDK read the tile URLs, zoom range, and attribution from the tileset.
    map.addSource('contours', {
        type: 'vector',
        url:
            `https://api.maptiler.com/tiles/contours/tiles.json`
    });
    map.addLayer({
        'id': 'terrain-data',
        'type': 'line',
        'source': 'contours',
        'source-layer': 'contour', // the layer to draw from the tileset: a vector tileset can hold several layers
        'layout': {
            'line-join': 'round',
            'line-cap': 'round'
        },
        'paint': {
            'line-color': '#ff69b4',
            'line-width': 1
        }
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
  <title>Add a vector tile source | NPM example</title>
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
<title>Add a vector tile source</title>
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
        zoom: 13,
        center: [-122.447303, 37.753574]
    });

    map.on('load', function () {
        // A TileJSON URL lets the SDK read the tile URLs, zoom range, and attribution from the tileset.
        map.addSource('contours', {
            type: 'vector',
            url:
                `https://api.maptiler.com/tiles/contours/tiles.json`
        });
        map.addLayer({
            'id': 'terrain-data',
            'type': 'line',
            'source': 'contours',
            'source-layer': 'contour', // the layer to draw from the tileset: a vector tileset can hold several layers
            'layout': {
                'line-join': 'round',
                'line-cap': 'round'
            },
            'paint': {
                'line-color': '#ff69b4',
                'line-width': 1
            }
        });
    });
</script>
</body>
</html>
```

## Related examples

### [Add a third party vector tile source](https://docs.maptiler.com/sdk-js/examples/third-party/)

Examples

Add and render third-party vector data sources on maps.

### [Custom map](https://docs.maptiler.com/sdk-js/examples/custom-map/)

Tutorials

Display your customized MapTiler map on any web page.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Line](https://docs.maptiler.com/sdk-js/api/layers/#line)
-   [Vector tile](https://docs.maptiler.com/sdk-js/api/sources/#vector)
