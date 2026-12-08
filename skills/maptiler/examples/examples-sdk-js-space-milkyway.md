# Source: https://docs.maptiler.com/sdk-js/examples/space-milkyway/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a milkyway and stars background to the globe | JavaScript maps SDK"
description: "Add a milkyway and stars background to the globe."
---

# Add a milkyway and stars background to the globe

Use the `space` **preset** option in the map constructor to provide a more realistic space background for your maps.

This option **only takes effect** when used in conjunction with the `projection: 'globe'` parameter.

In this example, we’ll use a Milky Way background, but you can choose: star backgrounds, space backgrounds, and more. See all the [predefined presets backgrounds](https://docs.maptiler.com/sdk-js/api/types/#predefined-presets-usage).

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { Map, MapStyle, config } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
  container: 'map', // container's id or the HTML element in which the SDK will render the map
  style: MapStyle.SATELLITE,
  projection: "globe",
  zoom: 1,
  center: [75.9, 26.9],
  space: {
    preset: "milkyway-bright"
  }
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add a milkyway and stars background to the globe | NPM example</title>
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
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100%;
}
```

### Basic JavaScript setup

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Globe with space background</title>
  <meta name="viewport" content="initial-scale=1,maximum-scale=1,user-scalable=no" />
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
  </style>
</head>

<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
      container: 'map', // container's id or the HTML element in which the SDK will render the map
      style: maptilersdk.MapStyle.SATELLITE,
      projection: "globe",
      zoom: 1,
      center: [75.9, 26.9],
      space: {
        preset: "milkyway-bright"
      }
    });
  </script>
</body>

</html>
```

## Learn more

For space customization and options, check the [CubemapLayerConstructorOptions](https://docs.maptiler.com/sdk-js/api/types/#CubemapLayerConstructorOptions).

## Related examples

### [Globe with custom halo](https://docs.maptiler.com/sdk-js/examples/halo-custom/)

Examples

Add a custom atmospheric glow effect around your globe.

### [Globe with initial space background](https://docs.maptiler.com/sdk-js/examples/space-simple/)

Examples

Add a deep space background environment to the globe.

### [Globe with milkyway and halo](https://docs.maptiler.com/sdk-js/examples/space-milkyway-halo/)

Examples

Add a red Milky Way and halo to the globe.

### [Add a 3D model to globe using MapTiler 3D JS](https://docs.maptiler.com/sdk-js/examples/globe-3d-model/)

Examples

Integrate 3D models into your interactive globe map surface.
