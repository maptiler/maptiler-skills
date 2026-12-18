# Source: https://docs.maptiler.com/sdk-js/examples/flyto/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Fly to a location | JavaScript maps SDK"
description: "Smoothly interpolate between locations using the flyTo animation."
---

# Fly to a location

Use [`flyTo`](https://docs.maptiler.com/sdk-js/api/map/#map#flyto) to smoothly interpolate between locations. Each button click pans and zooms the map to a random nearby location with a fly animation.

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
  center: [74.241, 41.201],
  zoom: 6.16
});

//

document.getElementById('fly').addEventListener('click', function () {
  // Fly to a random location by offsetting the point 74.241, 41.201
  // by up to 5 degrees.
  map.flyTo({
    center: [
      74.241 + (Math.random() - 0.5) * 10,
      41.201 + (Math.random() - 0.5) * 10
    ],
    essential: true // this animation is considered essential with respect to prefers-reduced-motion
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
  <title>Fly to a location | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
  <br />
  <button id="fly">Fly</button>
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

#fly {
  display: block;
  position: relative;
  margin: 0px auto;
  width: 50%;
  height: 40px;
  padding: 10px;
  border: none;
  border-radius: 3px;
  font-size: 12px;
  text-align: center;
  color: #fff;
  background: #ee8a65;
}
```

### Basic JavaScript setup

```html
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Fly to a location</title>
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

    #fly {
      display: block;
      position: relative;
      margin: 0px auto;
      width: 50%;
      height: 40px;
      padding: 10px;
      border: none;
      border-radius: 3px;
      font-size: 12px;
      text-align: center;
      color: #fff;
      background: #ee8a65;
    }
  </style>
</head>

<body>
  <div id="map"></div>
  <br />
  <button id="fly">Fly</button>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [74.241, 41.201],
      zoom: 6.16
    });

    //

    document.getElementById('fly').addEventListener('click', function () {
      // Fly to a random location by offsetting the point 74.241, 41.201
      // by up to 5 degrees.
      map.flyTo({
        center: [
          74.241 + (Math.random() - 0.5) * 10,
          41.201 + (Math.random() - 0.5) * 10
        ],
        essential: true // this animation is considered essential with respect to prefers-reduced-motion
      });
    });
  </script>
</body>

</html>
```

## Related examples

### [Fit to the bounds of a lineString](https://docs.maptiler.com/sdk-js/examples/zoomto-linestring/)

Examples

Get the bounds of a lineString.

### [Fit a map to a bounding box](https://docs.maptiler.com/sdk-js/examples/fitbounds/)

Examples

Fit map to a specific area using fitBounds method.

### [Slowly fly to a location](https://docs.maptiler.com/sdk-js/examples/flyto-options/)

Examples

Slowly zoom to locations using flyTo with flyOptions.

### [Fly to a location based on the scroll position](https://docs.maptiler.com/sdk-js/examples/scroll-fly-to/)

Examples

Fly to locations on the map by scrolling.
