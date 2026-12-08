# Source: https://docs.maptiler.com/sdk-js/examples/globe-3d-model/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a 3D model to globe using MapTiler 3D JS | 3D JS | JavaScript maps SDK"
description: "Integrate 3D models into your interactive globe map surface."
---

# Add a 3D model to globe using MapTiler 3D JS

This example shows how to add a 3D model to globe using [MapTiler 3D JS module](https://docs.maptiler.com/sdk-js/modules/3d/). The 3D JS module enables you to integrate multiple 3D objects onto the globe surface. You can adjust model sizes, create duplicates, position models at specific elevations above sea level, and more. This offers complete flexibility in manipulating your 3D models.

MapTiler 3D Compatibility

This example uses **MapTiler SDK v4.2.1** for compatibility with the `@maptiler/3d` module. We are actively updating the 3D module to support **MapTiler SDK v5.0.0**.

[Model credit](#fn:1)

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/3d
```

#### main.js

```js
import { Map, MapStyle, config } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';
import { Layer3D, AltitudeReference } from '@maptiler/3d';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
  container: 'map', // container's id or the HTML element to render the map
  style:  MapStyle.SATELLITE,
  center: [-15.45, -21.27], // starting position [lng, lat]
  zoom: 0.75, // starting zoom
  projection: 'globe' //enable globe projection
});

(async () => {
  await map.onReadyAsync();

  const layer3D = new Layer3D("custom-3D-layer");
  map.addLayer(layer3D);

  // Increasing the intensity of the ambient light 
  layer3D.setAmbientLight({intensity: 2});

  // Adding a point light
  layer3D.addPointLight("point-light", {intensity: 30});

  const originalPlaneID = "plane";
  await layer3D.addMeshFromURL(
    originalPlaneID,
    "https://docs-media.maptiler.com/docs/models/plane_a340.glb",
    {
      scale: 1000,
      altitude: 1000000,
      heading: 55,
      altitudeReference: AltitudeReference.MEAN_SEA_LEVEL,
      lngLat: [-2.548828,42.617791]
    }
  );

  const originalDuckID = "duck";
  await layer3D.addMeshFromURL(
    originalDuckID,
    "https://docs-media.maptiler.com/docs/models/duck.glb",
    {
      scale: 1000000,
      heading: 155,
      lngLat: [-43.857422,24.447150]
    }
  );

  layer3D.cloneMesh(originalDuckID, `${originalDuckID}_1`, {lngLat: [-26.298828,28.226970], scale: 400000});

})();
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add a 3D model to globe using MapTiler 3D JS | NPM example</title>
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
body { margin: 0; padding: 0; }
#map { position: absolute; top: 0; bottom: 0; width: 100%; background: #000; }
```

### Basic JavaScript setup

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>MapTiler Globe projection</title>
  
  <script src="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.umd.min.js"></script>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.css" rel="stylesheet" />
   
<script src="https://cdn.maptiler.com/maptiler-3d/v4.0.1/maptiler-3d.umd.min.js"></script>
  <style>
    body { margin: 0; padding: 0; }
    #map { position: absolute; top: 0; bottom: 0; width: 100%; background: #000; }
  </style>
</head>
<body>
  <div id="map"></div>
  <script>
      maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
      const map = new maptilersdk.Map({
        container: 'map', // container's id or the HTML element to render the map
        style:  maptilersdk.MapStyle.SATELLITE,
        center: [-15.45, -21.27], // starting position [lng, lat]
        zoom: 0.75, // starting zoom
        projection: 'globe' //enable globe projection
      });

      (async () => {
        await map.onReadyAsync();

        const layer3D = new maptiler3d.Layer3D("custom-3D-layer");
        map.addLayer(layer3D);

        // Increasing the intensity of the ambient light 
        layer3D.setAmbientLight({intensity: 2});

        // Adding a point light
        layer3D.addPointLight("point-light", {intensity: 30});

        const originalPlaneID = "plane";
        await layer3D.addMeshFromURL(
          originalPlaneID,
          "https://docs-media.maptiler.com/docs/models/plane_a340.glb",
          {
            scale: 1000,
            altitude: 1000000,
            heading: 55,
            altitudeReference: maptiler3d.AltitudeReference.MEAN_SEA_LEVEL,
            lngLat: [-2.548828,42.617791]
          }
        );

        const originalDuckID = "duck";
        await layer3D.addMeshFromURL(
          originalDuckID,
          "https://docs-media.maptiler.com/docs/models/duck.glb",
          {
            scale: 1000000,
            heading: 155,
            lngLat: [-43.857422,24.447150]
          }
        );

        layer3D.cloneMesh(originalDuckID, `${originalDuckID}_1`, {lngLat: [-26.298828,28.226970], scale: 400000});

      })();
  </script>
</body>
</html>
```

-   [plane a340](https://skfb.ly/oJWGw) by mamont nikita is licensed under [Creative Commons Attribution](https://creativecommons.org/licenses/by/4.0/)
-   [COLLADA duck](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main) One texture Credit: © 2006, Sony. [SCEA Shared Source License, Version 1.0](https://spdx.org/licenses/SCEA.html)

 [↩](#fnref:1)

## Related examples

### [Projection control (globe)](https://docs.maptiler.com/sdk-js/examples/globe-control/)

Tutorials

Toggle between Mercator and globe projections using map controls.

### [Globe with ocean bathymetry](https://docs.maptiler.com/sdk-js/examples/globe-bathymetry/)

Examples

Display ocean bathymetry and terrain elevation on 3D globe.

### [Add multiple 3D models](https://docs.maptiler.com/sdk-js/examples/3d-js-multi/)

Examples

Incorporate multiple 3D models with adjustable parameters on maps.

### [Animate a 3D plane flight in a globe](https://docs.maptiler.com/sdk-js/examples/globe-3d-model-animated/)

Examples

Animate airplane flight paths using 3D models on globe.
