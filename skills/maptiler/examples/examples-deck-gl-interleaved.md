# Source: https://docs.maptiler.com/deck-gl/examples/interleaved/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to display a Deck.gl layers in MapTiler SDK JS | Deck gl | JavaScript maps SDK"
description: "Interleave Deck.gl layers with MapTiler SDK JS maps."
---

# How to display a Deck.gl layers in MapTiler SDK JS

This example shows how to use Deck.gl layers within a MapTiler SDK JS map. The purpose of this demonstration is to exhibit the inclusion of a Deck.gl GeoJSON layer and a Deck.gl arc layer on top of your MapTiler maps. The following code block demonstrates how to add both layers to the map.

In this case, Deck.gl renders within the WebGL context of the underlying base map. This advantageous approach enables occlusion between the Deck.gl layers and the labels and/or 3D features of the base map.

### NPM module setup

```bash
npm install --save @maptiler/sdk @deck.gl/core @deck.gl/mapbox @deck.gl/layers
```

#### main.js

```js
import { config, Map, MapStyle } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';
import { MapboxOverlay } from '@deck.gl/mapbox';
import { ScatterplotLayer, ArcLayer } from '@deck.gl/layers';

config.apiKey = 'YOUR_MAPTILER_API_KEY';

const map = new Map({
  container: 'map', // container id
  style: MapStyle.STREETS, // style URL
  center: [-122.4, 37.79], // starting position [lng, lat]
  zoom: 15, // starting zoom
  pitch: 60
});

map.on('load', () => {
  const firstLabelLayerId = map.getStyle().layers.find(layer => layer.type === 'symbol').id;

  const deckOverlay = new MapboxOverlay({
    interleaved: true,
    layers: [
      new ScatterplotLayer({
        id: 'deckgl-circle',
        data: [
          { position: [-122.402, 37.79], color: [255, 0, 0], radius: 1000 }
        ],
        getPosition: d => d.position,
        getFillColor: d => d.color,
        getRadius: d => d.radius,
        opacity: 0.3,
        beforeId: firstLabelLayerId
      }),
      new ArcLayer({
        id: 'deckgl-arc',
        data: [
          { source: [-122.3998664, 37.7883697], target: [-122.403068, 37.7930503] }
        ],
        getSourcePosition: d => d.source,
        getTargetPosition: d => d.target,
        getSourceColor: [255, 0, 128],
        getTargetColor: [0, 200, 255],
        getWidth: 8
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
    style: maptilersdk.MapStyle.STREETS, // style URL
    center: [-122.4, 37.79], // starting position [lng, lat]
    zoom: 15, // starting zoom
    pitch: 60
  });

  map.on('load', () => {
    const firstLabelLayerId = map.getStyle().layers.find(layer => layer.type === 'symbol').id;

    const deckOverlay = new deck.MapboxOverlay({
      interleaved: true,
      layers: [
        new deck.ScatterplotLayer({
          id: 'deckgl-circle',
          data: [
            { position: [-122.402, 37.79], color: [255, 0, 0], radius: 1000 }
          ],
          getPosition: d => d.position,
          getFillColor: d => d.color,
          getRadius: d => d.radius,
          opacity: 0.3,
          beforeId: firstLabelLayerId
        }),
        new deck.ArcLayer({
          id: 'deckgl-arc',
          data: [
            { source: [-122.3998664, 37.7883697], target: [-122.403068, 37.7930503] }
          ],
          getSourcePosition: d => d.source,
          getTargetPosition: d => d.target,
          getSourceColor: [255, 0, 128],
          getTargetColor: [0, 200, 255],
          getWidth: 8
        })
      ]
    });

    map.addControl(deckOverlay);

  });   
</script>

</html>
```

Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.

## Learn more

Check out the Deck.gl documentation [Base Maps Renderers](https://deck.gl/docs/get-started/using-with-map#base-maps-renderers) to learn about the two types of integration between Deck.gl and a base map renderer.

## Related examples

### [GeoJSON in Deck.gl](https://docs.maptiler.com/deck-gl/examples/geojson/)

Examples

Visualize GeoJSON layers and arc connections in Deck.gl.

### [Buildings Deck.gl MVT layer](https://docs.maptiler.com/deck-gl/examples/mvt-extrude/)

Examples

Render extruded building layers in Deck.gl using Vector Tiles.

### [POIs info Deck.gl MVT layer](https://docs.maptiler.com/deck-gl/examples/mvt-tooltip/)

Examples

Display MVT POI layers with tooltips in Deck.gl.

### [3D Terrain](https://docs.maptiler.com/deck-gl/examples/3d-terrain/)

Examples

Display realistic 3D terrain in Deck.gl using MapTiler.
