# Source: https://docs.maptiler.com/sdk-js/examples/wms/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a WMS source | JavaScript maps SDK"
description: "Add an external Web Map Service raster layer."
---

# Add a WMS source

Add an external [Web Map Service raster layer](https://www.ogc.org/standards/wms) to the map using the [`addSource`](https://docs.maptiler.com/sdk-js/api/map/#map#addsource) function’s [`tiles`](https://docs.maptiler.com/gl-style-specification/sources/#raster-tiles) option. This will allow you to seamlessly integrate external content from the specified WMS URL into your map.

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
    zoom: 8,
    center: [-74.5447, 40.6892]
});

map.on('load', function () {
    map.addSource('wms-test-source', {
        'type': 'raster',
        // A WMS server can act as a raster tile source: the SDK replaces {bbox-epsg-3857} with
        // each tile's bounds. Request EPSG:3857 so the images match the map's projection.
        'tiles': [
            'https://img.nj.gov/imagerywms/Natural2020?bbox={bbox-epsg-3857}&format=image/png&service=WMS&version=1.1.1&request=GetMap&srs=EPSG:3857&transparent=true&width=256&height=256&layers=Natural2020'
        ],
        'tileSize': 256
    });
    map.addLayer(
        {
            'id': 'wms-test-layer',
            'type': 'raster',
            'source': 'wms-test-source',
            'paint': {}
        },
        'Aeroway' // insert the layer below the style's Aeroway layer, so labels and roads stay on top
    );
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add a WMS source | NPM example</title>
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
<title>Add a WMS source</title>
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
        zoom: 8,
        center: [-74.5447, 40.6892]
    });

    map.on('load', function () {
        map.addSource('wms-test-source', {
            'type': 'raster',
            // A WMS server can act as a raster tile source: the SDK replaces {bbox-epsg-3857} with
            // each tile's bounds. Request EPSG:3857 so the images match the map's projection.
            'tiles': [
                'https://img.nj.gov/imagerywms/Natural2020?bbox={bbox-epsg-3857}&format=image/png&service=WMS&version=1.1.1&request=GetMap&srs=EPSG:3857&transparent=true&width=256&height=256&layers=Natural2020'
            ],
            'tileSize': 256
        });
        map.addLayer(
            {
                'id': 'wms-test-layer',
                'type': 'raster',
                'source': 'wms-test-source',
                'paint': {}
            },
            'Aeroway' // insert the layer below the style's Aeroway layer, so labels and roads stay on top
        );
    });
</script>
</body>
</html>
```

## Related examples

### [Raster layer](https://docs.maptiler.com/sdk-js/examples/raster-layer/)

Tutorials

Add a raster image overlay to the map.

### [Add a raster tile source](https://docs.maptiler.com/sdk-js/examples/map-tiles/)

Examples

Add a third-party raster source to the map.

### [Custom map](https://docs.maptiler.com/sdk-js/examples/custom-map/)

Tutorials

Display your customized MapTiler map on any web page.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Raster](https://docs.maptiler.com/sdk-js/api/layers/#raster)
-   [Raster tile](https://docs.maptiler.com/sdk-js/api/sources/#raster)
