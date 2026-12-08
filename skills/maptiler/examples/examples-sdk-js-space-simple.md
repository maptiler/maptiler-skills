# Source: https://docs.maptiler.com/sdk-js/examples/space-simple/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a start space background to the globe | JavaScript maps SDK"
description: "Add a deep space background environment to the globe."
---

# Add a start space background to the globe

Use the `space:true` option in the map constructor to simulating a deep space background. This feature allows customizing the background environment of the globe, simulating deep space or skybox effects.

This option **only takes effect** when used in conjunction with the `projection: 'globe'` parameter.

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
  space: true
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add a start space background to the globe | NPM example</title>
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
      space: true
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

### [Globe with color background](https://docs.maptiler.com/sdk-js/examples/space-simple-color/)

Examples

Add a custom color background to the globe.

### [Globe with milkyway and stars](https://docs.maptiler.com/sdk-js/examples/space-milkyway/)

Examples

Add a milkyway and stars background to the globe.

### [Globe projection](https://docs.maptiler.com/sdk-js/examples/globe-projection/)

Examples

Enable the 3D globe map projection in your application.
