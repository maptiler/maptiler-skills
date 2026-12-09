# Source: https://docs.maptiler.com/sdk-js/examples/map-tiles/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a raster tile source | JavaScript maps SDK"
description: "Add a third-party raster source to the map."
---

# Add a raster tile source

To enhance your map, you have the option to incorporate a third-party raster source into the map. This could involve integrating satellite maps or drone images, as well as other raster layers like historical maps, for example. By doing so, you can enrich the visual representation and expand the range of information provided on your map.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
    container: 'map',
    // An inline style object instead of a style URL: useful when the map only needs your own tiles.
    style: {
        'version': 8,
        'sources': {
            'raster-tiles': {
                'type': 'raster',
                'tiles': [
                    `https://api.maptiler.com/tiles/satellite-v2/{z}/{x}/{y}.jpg`
                ],
                'tileSize': 256, // must match the size of the tile images, or they are drawn at the wrong scale
                // Attribution is required by the data providers; the SDK shows it in the attribution control.
                'attribution':
                    '<a href="https://www.maptiler.com/copyright/" target="_blank">&copy; MapTiler</a> <a href="https://www.openstreetmap.org/copyright" target="_blank">&copy; OpenStreetMap contributors</a>'
            }
        },
        'layers': [
            {
                'id': 'simple-tiles',
                'type': 'raster',
                'source': 'raster-tiles',
                'minzoom': 0,
                'maxzoom': 22
            }
        ]
    },
    center: [-74.5, 40], // [longitude, latitude]: longitude goes first
    zoom: 2
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add a raster tile source | NPM example</title>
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
<title>Add a raster tile source</title>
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
        // An inline style object instead of a style URL: useful when the map only needs your own tiles.
        style: {
            'version': 8,
            'sources': {
                'raster-tiles': {
                    'type': 'raster',
                    'tiles': [
                        `https://api.maptiler.com/tiles/satellite-v2/{z}/{x}/{y}.jpg`
                    ],
                    'tileSize': 256, // must match the size of the tile images, or they are drawn at the wrong scale
                    // Attribution is required by the data providers; the SDK shows it in the attribution control.
                    'attribution':
                        '<a href="https://www.maptiler.com/copyright/" target="_blank">&copy; MapTiler</a> <a href="https://www.openstreetmap.org/copyright" target="_blank">&copy; OpenStreetMap contributors</a>'
                }
            },
            'layers': [
                {
                    'id': 'simple-tiles',
                    'type': 'raster',
                    'source': 'raster-tiles',
                    'minzoom': 0,
                    'maxzoom': 22
                }
            ]
        },
        center: [-74.5, 40], // [longitude, latitude]: longitude goes first
        zoom: 2
    });
</script>
</body>
</html>
```

## Related examples

### [Add a WMS source](https://docs.maptiler.com/sdk-js/examples/wms/)

Examples

Add an external Web Map Service raster layer.

### [Raster layer](https://docs.maptiler.com/sdk-js/examples/raster-layer/)

Tutorials

Add a raster image overlay to the map.

### [Display a satellite map](https://docs.maptiler.com/sdk-js/examples/satellite-map/)

Examples

Display a satellite raster map baselayer.

### [Add hillshading](https://docs.maptiler.com/sdk-js/examples/hillshade/)

Examples

Add raster hillshading effect to a MapTiler map.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Raster](https://docs.maptiler.com/sdk-js/api/layers/#raster)
-   [Raster tile](https://docs.maptiler.com/sdk-js/api/sources/#raster)
