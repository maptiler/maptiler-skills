# Source: https://docs.maptiler.com/deck-gl/examples/mvt-extrude/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to display a MVT layer of buildings in Deck.gl | Deck gl | JavaScript maps SDK"
description: "Render extruded building layers in Deck.gl using Vector Tiles."
---

# How to display a MVT layer of buildings in Deck.gl

This Deck.gl example demonstrates how to load a Vector Tiles layer. The specific layer showcased in this example is the `building` layer, which is sourced from the [MapTiler 3D Buildings tileset](https://docs.maptiler.com/schema/buildings/#building). The following code block demonstrates how to load and extrude the `building` layer.

In this scenario, the buildings within the layer are visually represented based on the color specified in the `facade_color` field, as well as their respective heights indicated in the `height` field.

Hold down the shift key to rotate the map

### NPM module setup

```bash
npm install --save @maptiler/sdk @deck.gl/core @deck.gl/mapbox @deck.gl/geo-layers chroma-js
```

#### main.js

```js
import { config, Map, MapStyle } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';
import { MapboxOverlay } from '@deck.gl/mapbox';
import { MVTLayer } from '@deck.gl/geo-layers';
import chroma from 'chroma-js';

config.apiKey = 'YOUR_MAPTILER_API_KEY';

const map = new Map({
  container: 'map', // container id
  style: MapStyle.BASE, // style URL
  center: [-74.0115, 40.7082], // starting position [lng, lat]
  zoom: 14.5, // starting zoom
  pitch: 60
});

map.on('load', () => {
  const deckOverlay = new MapboxOverlay({
    interleaved: false,
    layers: [
      new MVTLayer({
        data: `https://api.maptiler.com/tiles/buildings/{z}/{x}/{y}.pbf?key=${config.apiKey}`,
        loadOptions: {
          mvt: {
            layers: ['building']
          }
        },
        minZoom: 0,
        maxZoom: 15,
        getLineColor: f => {
          return f.properties.facade_color && chroma.valid(f.properties.facade_color) ? chroma(f.properties.facade_color).rgb() : [140, 170, 180]
        },
        getFillColor: f => {
          return f.properties.facade_color && chroma.valid(f.properties.facade_color) ? chroma(f.properties.facade_color).rgb() : [140, 170, 180]
        },
        getLineWidth: 1,
        lineWidthMinPixels: 1,
        getElevation: f => {
          return f.properties.height ? f.properties.height : 0
        },
        extruded: true,
        wireframe: true
      })
    ]
  });

  map.addControl(deckOverlay);
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Example | NPM example</title>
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
  height: 100vh;
  width: 100vw;
}
```

### Basic JavaScript setup

```html
<html>

<head>
  <script src="https://unpkg.com/deck.gl@9.2.5/dist.min.js"></script>

  <script src="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.umd.min.js"></script>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />

  <script src="https://cdnjs.cloudflare.com/ajax/libs/chroma-js/2.4.2/chroma.min.js"
    crossorigin="anonymous" referrerpolicy="no-referrer"></script>
  <style>
    body {
      margin: 0;
      padding: 0;
    }

    #map {
      height: 100vh;
      width: 100vw;
    }
  </style>
</head>

<body>
  <div id="map"></div>
</body>

<script type="text/javascript">
  maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

  const map = new maptilersdk.Map({
    container: 'map', // container id
    style: maptilersdk.MapStyle.BASE, // style URL
    center: [-74.0115, 40.7082], // starting position [lng, lat]
    zoom: 14.5, // starting zoom
    pitch: 60
  });

  map.on('load', () => {
    const deckOverlay = new deck.MapboxOverlay({
      interleaved: false,
      layers: [
        new deck.MVTLayer({
          data: `https://api.maptiler.com/tiles/buildings/{z}/{x}/{y}.pbf?key=${maptilersdk.config.apiKey}`,
          loadOptions: {
            mvt: {
              layers: ['building']
            }
          },
          minZoom: 0,
          maxZoom: 15,
          getLineColor: f => {
            return f.properties.facade_color && chroma.valid(f.properties.facade_color) ? chroma(f.properties.facade_color).rgb() : [140, 170, 180]
          },
          getFillColor: f => {
            return f.properties.facade_color && chroma.valid(f.properties.facade_color) ? chroma(f.properties.facade_color).rgb() : [140, 170, 180]
          },
          getLineWidth: 1,
          lineWidthMinPixels: 1,
          getElevation: f => {
            return f.properties.height ? f.properties.height : 0
          },
          extruded: true,
          wireframe: true
        })
      ]
    });

    map.addControl(deckOverlay);
  });    
</script>

</html>
```

Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.

## Related examples

### [GeoJSON in Deck.gl](https://docs.maptiler.com/deck-gl/examples/geojson/)

Examples

Visualize GeoJSON layers and arc connections in Deck.gl.

### [Interleaved Deck.gl layer](https://docs.maptiler.com/deck-gl/examples/interleaved/)

Examples

Interleave Deck.gl layers with MapTiler SDK JS maps.

### [POIs info Deck.gl MVT layer](https://docs.maptiler.com/deck-gl/examples/mvt-tooltip/)

Examples

Display MVT POI layers with tooltips in Deck.gl.

### [3D Terrain](https://docs.maptiler.com/deck-gl/examples/3d-terrain/)

Examples

Display realistic 3D terrain in Deck.gl using MapTiler.
