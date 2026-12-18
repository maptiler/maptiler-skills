# Source: https://docs.maptiler.com/sdk-js/examples/dynamic-hillshade/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add dynamic hillshading | JavaScript maps SDK"
description: "Adjust hillshade lighting dynamically to simulate sun movement."
---

# Add dynamic hillshading

Changes in lightning of hills and mountains can easily simulate the movement of the sun during the day. You can achieve this by changing the [paint properties](https://docs.maptiler.com/gl-style-specification/layers/#hillshade) of the “Hillshade” layer from [MapTiler Terrain RGB](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/), which is included in Outdoor map style. Here is an [example how to add a hillshading layer](https://docs.maptiler.com/sdk-js/api/layers/#hillshade) to any map style.

If you do not need dynamic lighting, you can add and [set hillshading values](https://docs.maptiler.com/guides/map-design/editor/layers/styling/#raster-styling) directly in the MapTiler Map Designer tool.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { MapStyle, config, Map } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

// Function to update hillshade layer properties based on UI controls
const update = function () {
  const bw = document.getElementById('bw').checked;
  const paint = {
    // Get values from sliders and checkbox
    "hillshade-illumination-direction": parseFloat(document.getElementById('dir').value),
    "hillshade-exaggeration": parseFloat(document.getElementById('exa').value),
    // Set colors based on B&W checkbox
    "hillshade-highlight-color": bw ? '#FFFFFF' : 'hsla(141, 35%, 47%, 0.75)',
    "hillshade-shadow-color": bw ? '#000000' : 'hsla(130, 43%, 11%, 0.9)',
    "hillshade-accent-color": bw ? '#000000' : '#dcf193'
  };

  // Apply paint properties to the 'Hillshade' layer
  Object.keys(paint).forEach(function (key) {
    map.setPaintProperty('Hillshade', key, paint[key]);
  });
};

const mapId = MapStyle.OUTDOOR;
// Set MapTiler API key
config.apiKey = 'YOUR_MAPTILER_API_KEY';
// Initialize the map
const map = new Map({
  container: 'map',
  zoom: 8,
  center: [9.0144, 46.5664],
  style: mapId
});

// Update hillshade layer once the map style is loaded
map.once('styledata', function () {
  update();
});
  window.update = update;
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Create dynamic hillshade | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  
  <div class="map-options">
    Direction: <br>
    
    <input type="range" min="0" max="359" value="335" oninput="update()" id="dir" /> <br>
    Exaggeration: <br>
    
    <input type="range" min="0" max="1" value="0.4" step="0.05" oninput="update()" id="exa" /> <br>
    
    B&amp;W: <input type="checkbox" onchange="update()" id="bw" /> <br>
  </div>
  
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
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100%;
}

/* Style for the map options control panel */
.map-options {
  position: absolute;
  top: 10px;
  left: 10px;
  padding: 5px 10px;
  font-size: 12px;
  z-index: 85;
  background: #fff;
  border-radius: 4px;
  opacity: 0.9;
  box-shadow: 0 0 0 2px rgba(0, 0, 0, 0.1);
  white-space: nowrap;
}
```

### Basic JavaScript setup

```html
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Create dynamic hillshade</title>
  
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    body {
      margin: 0;
      padding: 0;
    }

    #map {
      position: absolute;
      top: 0;
      bottom: 0;
      width: 100%;
    }

    /* Style for the map options control panel */
    .map-options {
      position: absolute;
      top: 10px;
      left: 10px;
      padding: 5px 10px;
      font-size: 12px;
      z-index: 85;
      background: #fff;
      border-radius: 4px;
      opacity: 0.9;
      box-shadow: 0 0 0 2px rgba(0, 0, 0, 0.1);
      white-space: nowrap;
    }
  </style>
</head>

<body>
  
  <div class="map-options">
    Direction: <br>
    
    <input type="range" min="0" max="359" value="335" oninput="update()" id="dir" /> <br>
    Exaggeration: <br>
    
    <input type="range" min="0" max="1" value="0.4" step="0.05" oninput="update()" id="exa" /> <br>
    
    B&amp;W: <input type="checkbox" onchange="update()" id="bw" /> <br>
  </div>
  
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    // Function to update hillshade layer properties based on UI controls
    const update = function () {
      const bw = document.getElementById('bw').checked;
      const paint = {
        // Get values from sliders and checkbox
        "hillshade-illumination-direction": parseFloat(document.getElementById('dir').value),
        "hillshade-exaggeration": parseFloat(document.getElementById('exa').value),
        // Set colors based on B&W checkbox
        "hillshade-highlight-color": bw ? '#FFFFFF' : 'hsla(141, 35%, 47%, 0.75)',
        "hillshade-shadow-color": bw ? '#000000' : 'hsla(130, 43%, 11%, 0.9)',
        "hillshade-accent-color": bw ? '#000000' : '#dcf193'
      };

      // Apply paint properties to the 'Hillshade' layer
      Object.keys(paint).forEach(function (key) {
        map.setPaintProperty('Hillshade', key, paint[key]);
      });
    };

    const mapId = maptilersdk.MapStyle.OUTDOOR;
    // Set MapTiler API key
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    // Initialize the map
    const map = new maptilersdk.Map({
      container: 'map',
      zoom: 8,
      center: [9.0144, 46.5664],
      style: mapId
    });

    // Update hillshade layer once the map style is loaded
    map.once('styledata', function () {
      update();
    });
      window.update = update;
    </script>
</body>

</html>
```

## Related examples

### [Add hillshading](https://docs.maptiler.com/sdk-js/examples/hillshade/)

Examples

Add raster hillshading effect to a MapTiler map.

### [3D terrain map](https://docs.maptiler.com/sdk-js/examples/3d-map/)

Tutorials

Create and display 3D terrain maps on web pages.

### [Raster layer](https://docs.maptiler.com/sdk-js/examples/raster-layer/)

Tutorials

Add a raster image overlay to the map.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Hillshade](https://docs.maptiler.com/sdk-js/api/layers/#hillshade)
