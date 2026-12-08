# Source: https://docs.maptiler.com/sdk-js/examples/globe-3d-model-animated/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Animate a 3D plane flight in a globe using MapTiler 3D JS | 3D JS | JavaScript maps SDK"
description: "Animate airplane flight paths using 3D models on globe."
---

# Animate a 3D plane flight in a globe using MapTiler 3D JS

This example shows how to simulate and animate a airplane flight in a globe using [MapTiler 3D JS module](https://docs.maptiler.com/sdk-js/modules/3d/). Thanks to the 3D JS module we can track the flight position of a 3D model.

This demonstration showcases a compact control interface that allows us to animate the plane flight and track the position.

MapTiler 3D Compatibility

This example uses **MapTiler SDK v4.2.1** for compatibility with the `@maptiler/3d` module. We are actively updating the 3D module to support **MapTiler SDK v5.0.0**.

[Model credit](#fn:1)

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/3d lil-gui
```

#### main.js

```js
import { Map, MapStyle, config } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';
import { Layer3D, AltitudeReference } from '@maptiler/3d';
import { GUI } from 'lil-gui';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
    
    const paris = [2.3120283730734648, 48.8556923989924];
    const sydney = [151.174622,-33.940619];

    const map = new Map({
      container: 'map', // container's id or the HTML element to render the map
      style: MapStyle.STREETS.DARK,
      zoom: 2,
      center: paris,
      maptilerLogo: true,
      maxPitch: 85,
      pitch: 71,
      hash: false,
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

  // Adding a mesh of a plane.
  const originalPlaneID = "plane";
  const mesh = await layer3D.addMeshFromURL(
    originalPlaneID,
    "https://docs-media.maptiler.com/docs/models/plane_a340.glb",
    {
      lngLat: paris,
      heading: 45,
      scale: 1000,
      altitude: 0,
      altitudeReference: AltitudeReference.MEAN_SEA_LEVEL,
    }
  );

  const guiObj = {
    play: false,
    trackFlight: true,
    speed: 0.0005,
  }

  const gui = new GUI({ width: 200 });

  gui.add( guiObj, 'trackFlight')

  gui.add( guiObj, 'play')
  .onChange((play) => {
    if (play) {
      playAnimation();
    }
  });

  gui.add( guiObj, 'speed', 0, 0.001);
  
  let progress = 0;

  function playAnimation() {
    progress += guiObj.speed;

    if (progress > 1) {
      progress = 0;
    }

    const position = maptilersdk.math.haversineIntermediateWgs84(paris, sydney, progress);
    if (progress < 0.2) { //taking off
      mesh.modify({lngLat: position, altitude: progress*5000000});
    } else if (progress > 0.8) { //landing
      mesh.modify({lngLat: position, altitude: 1000000 - ((progress - 0.80) * 5000000)});
    } else {
      mesh.modify({lngLat: position, altitude: 1000000});
    }
    
    if (guiObj.trackFlight) {
      map.flyTo({
        center: position,
        pitch: 71,
      });
    }

    if (guiObj.play) {
      requestAnimationFrame(playAnimation);
    }
  }

})();
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Animate a 3D plane flight in a globe using MapTiler 3D JS | NPM example</title>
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
#map { position: absolute; top: 0; bottom: 0; width: 100%; background: #15181c; }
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
  <script src="https://cdn.jsdelivr.net/npm/lil-gui@0.19"></script>

<script src="https://cdn.maptiler.com/maptiler-3d/v4.0.1/maptiler-3d.umd.min.js"></script>
  <style>
    body { margin: 0; padding: 0; }
    #map { position: absolute; top: 0; bottom: 0; width: 100%; background: #15181c; }
  </style>
</head>
<body>
  <div id="map"></div>
  <script>
      maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
      
      const paris = [2.3120283730734648, 48.8556923989924];
      const sydney = [151.174622,-33.940619];

      const map = new maptilersdk.Map({
        container: 'map', // container's id or the HTML element to render the map
        style: maptilersdk.MapStyle.STREETS.DARK,
        zoom: 2,
        center: paris,
        maptilerLogo: true,
        maxPitch: 85,
        pitch: 71,
        hash: false,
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

    // Adding a mesh of a plane.
    const originalPlaneID = "plane";
    const mesh = await layer3D.addMeshFromURL(
      originalPlaneID,
      "https://docs-media.maptiler.com/docs/models/plane_a340.glb",
      {
        lngLat: paris,
        heading: 45,
        scale: 1000,
        altitude: 0,
        altitudeReference: maptiler3d.AltitudeReference.MEAN_SEA_LEVEL,
      }
    );

    const guiObj = {
      play: false,
      trackFlight: true,
      speed: 0.0005,
    }
  
    const gui = new lil.GUI({ width: 200 });

    gui.add( guiObj, 'trackFlight')

    gui.add( guiObj, 'play')
    .onChange((play) => {
      if (play) {
        playAnimation();
      }
    });

    gui.add( guiObj, 'speed', 0, 0.001);
    
    let progress = 0;

    function playAnimation() {
      progress += guiObj.speed;

      if (progress > 1) {
        progress = 0;
      }

      const position = maptilersdk.math.haversineIntermediateWgs84(paris, sydney, progress);
      if (progress < 0.2) { //taking off
        mesh.modify({lngLat: position, altitude: progress*5000000});
      } else if (progress > 0.8) { //landing
        mesh.modify({lngLat: position, altitude: 1000000 - ((progress - 0.80) * 5000000)});
      } else {
        mesh.modify({lngLat: position, altitude: 1000000});
      }
      
      if (guiObj.trackFlight) {
        map.flyTo({
          center: position,
          pitch: 71,
        });
      }

      if (guiObj.play) {
        requestAnimationFrame(playAnimation);
      }
    }

  })();
  </script>
</body>
</html>
```

[plane a340](https://skfb.ly/oJWGw) by mamont nikita is licensed under [Creative Commons Attribution](https://creativecommons.org/licenses/by/4.0/) [↩](#fnref:1)

## Related examples

### [Projection control (globe)](https://docs.maptiler.com/sdk-js/examples/globe-control/)

Tutorials

Toggle between Mercator and globe projections using map controls.

### [Globe with elevation terrain](https://docs.maptiler.com/sdk-js/examples/globe-terrain/)

Examples

Create a 3D globe map featuring terrain elevation.

### [Add a 3D model to globe using MapTiler 3D JS](https://docs.maptiler.com/sdk-js/examples/globe-3d-model/)

Examples

Integrate 3D models into your interactive globe map surface.

### [Add multiple 3D models](https://docs.maptiler.com/sdk-js/examples/3d-js-multi/)

Examples

Incorporate multiple 3D models with adjustable parameters on maps.
