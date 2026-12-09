# Source: https://docs.maptiler.com/sdk-js/examples/third-party/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a third party vector tile source | JavaScript maps SDK"
description: "Add and render third-party vector data sources on maps."
---

# Add a third party vector tile source

To enrich your map, you have the option to incorporate a third-party vector data source into the map.

In this particular example, we are rendering vector data provided by [Mapillary](https://www.mapillary.com/developer/tiles-documentation/#sequence-layer).

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, NavigationControl } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
    container: 'map',
    style: MapStyle.STREETS, 
    zoom: 12,
    center: [-87.622088, 41.878781]
});

map.on('load', function () {
    // Add Mapillary sequence layer.
    // https://www.mapillary.com/developer/tiles-documentation/#sequence-layer
    map.addSource('mapillary', {
        'type': 'vector',
        'tiles': [
            'https://tiles.mapillary.com/maps/vtp/mly1_public/2/{z}/{x}/{y}?access_token=YOUR_MAPILLARY_TOKEN'
        ],
        'minzoom': 6,
        'maxzoom': 14
    });
    map.addLayer(
        {
            'id': 'mapillary',
            'type': 'line',
            'source': 'mapillary',
            'source-layer': 'sequence',
            'layout': {
                'line-cap': 'round',
                'line-join': 'round'
            },
            'paint': {
                'line-opacity': 0.6,
                'line-color': 'rgb(53, 175, 109)',
                'line-width': 2
            }
        },
        'River labels'
    );
});

map.addControl(new NavigationControl());
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add a third party vector tile source | NPM example</title>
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
<title>Add a third party vector tile source</title>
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
        zoom: 12,
        center: [-87.622088, 41.878781]
    });

    map.on('load', function () {
        // Add Mapillary sequence layer.
        // https://www.mapillary.com/developer/tiles-documentation/#sequence-layer
        map.addSource('mapillary', {
            'type': 'vector',
            'tiles': [
                'https://tiles.mapillary.com/maps/vtp/mly1_public/2/{z}/{x}/{y}?access_token=YOUR_MAPILLARY_TOKEN'
            ],
            'minzoom': 6,
            'maxzoom': 14
        });
        map.addLayer(
            {
                'id': 'mapillary',
                'type': 'line',
                'source': 'mapillary',
                'source-layer': 'sequence',
                'layout': {
                    'line-cap': 'round',
                    'line-join': 'round'
                },
                'paint': {
                    'line-opacity': 0.6,
                    'line-color': 'rgb(53, 175, 109)',
                    'line-width': 2
                }
            },
            'River labels'
        );
    });

    map.addControl(new maptilersdk.NavigationControl());
</script>
</body>
</html>
```

## Related examples

### [Add a vector tile source](https://docs.maptiler.com/sdk-js/examples/vector-source/)

Examples

Add and display custom vector tile sources on maps.

### [Custom map](https://docs.maptiler.com/sdk-js/examples/custom-map/)

Tutorials

Display your customized MapTiler map on any web page.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [MaptilerNavigationControl](https://docs.maptiler.com/sdk-js/api/controls/#maptilernavigationcontrol)
-   [Vector tile](https://docs.maptiler.com/sdk-js/api/sources/#vector)
