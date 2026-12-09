# Source: https://docs.maptiler.com/sdk-js/examples/add-map/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a map to a webpage | JavaScript maps SDK"
description: "Create maps in HTML elements using MapTiler SDK JS."
---

# Add a map to a webpage

Create a map within an HTML element using MapTiler SDK JS. Additionally, it is possible to [insert maps into websites with a simple iframe](https://docs.maptiler.com/guides/using-map/iframe/) directly from MapTiler.

This is the most basic demonstration of utilizing the MapTiler SDK JS to effortlessly build a web mapping application. Feel free to explore various map styles, customizations, and functionalities to provide an exceptional mapping experience for your users. Take a look at the other [examples](https://docs.maptiler.com/sdk-js/examples/) available to discover the full potential of the SDK.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

// Set the key once: the SDK reads it for every style, tile, and service request.
config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
  container: 'map', // the element needs a height in CSS, or the map has no space to render
  style: MapStyle.STREETS, 
  center: [16.62662018, 49.2125578], // [longitude, latitude]: longitude goes first
  zoom: 10
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add a map to a webpage | NPM example</title>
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
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Add a map to a webpage</title>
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
    // Set the key once: the SDK reads it for every style, tile, and service request.
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
      container: 'map', // the element needs a height in CSS, or the map has no space to render
      style: maptilersdk.MapStyle.STREETS, 
      center: [16.62662018, 49.2125578], // [longitude, latitude]: longitude goes first
      zoom: 10
    });
  </script>
</body>
</html>
```

## Related examples

### [Learn the basics](https://docs.maptiler.com/sdk-js/examples/how-to-use/)

Tutorials

This tutorial shows how to create a map and display it on a web page using MapTiler.

### [Maps SDK TypeScript](https://docs.maptiler.com/sdk-js/examples/ts-get-started/)

Tutorials

Create maps using TypeScript for type safety and completion.

### [Display marker](https://docs.maptiler.com/sdk-js/examples/default-marker/)

Tutorials

Learn how to add a default marker to your map.

### [3D terrain map](https://docs.maptiler.com/sdk-js/examples/3d-map/)

Tutorials

Create and display 3D terrain maps on web pages.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Map](https://docs.maptiler.com/sdk-js/api/map/)
