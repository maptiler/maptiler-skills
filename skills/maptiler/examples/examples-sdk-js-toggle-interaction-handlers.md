# Source: https://docs.maptiler.com/sdk-js/examples/toggle-interaction-handlers/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Toggle interactions | JavaScript maps SDK"
description: "Enable or disable specific user interaction handlers on maps."
---

# Toggle interactions

Enable or disable UI handlers on a map.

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
    container: 'map',
    style: MapStyle.STREETS, 
    center: [103.8382, 1.3565],
    zoom: 10.71
});

document
    .getElementById('listing-group')
    .addEventListener('change', function (e) {
        const handler = e.target.id;
        if (e.target.checked) {
            map[handler].enable();
        } else {
            map[handler].disable();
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
  <title>Toggle interactions | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
  <nav id="listing-group" class="listing-group">
  <input type="checkbox" id="scrollZoom" checked="checked" />
  <label for="scrollZoom">Scroll zoom</label>
  <input type="checkbox" id="boxZoom" checked="checked" />
  <label for="boxZoom">Box zoom</label>
  <input type="checkbox" id="dragRotate" checked="checked" />
  <label for="dragRotate">Drag rotate</label>
  <input type="checkbox" id="dragPan" checked="checked" />
  <label for="dragPan">Drag pan</label>
  <input type="checkbox" id="keyboard" checked="checked" />
  <label for="keyboard">Keyboard</label>
  <input type="checkbox" id="doubleClickZoom" checked="checked" />
  <label for="doubleClickZoom">Double click zoom</label>
  <input type="checkbox" id="touchZoomRotate" checked="checked" />
  <label for="touchZoomRotate">Touch zoom rotate</label>
  </nav>
  <script type="module" src="./main.js"></script>
</body>
</html>
```

#### style.css

```css
body {margin: 0; padding: 0;}
#map {position: absolute; top: 0; bottom: 0; width: 100%;}
.listing-group {
      font: 12px/20px 'Helvetica Neue', Arial, Helvetica, sans-serif;
      font-weight: 600;
      position: absolute;
      top: 10px;
      left: 10px;
      z-index: 1;
      border-radius: 3px;
      max-width: 20%;
      color: #fff;
  }

  .listing-group input[type='checkbox']:first-child + label {
      border-radius: 3px 3px 0 0;
  }

  .listing-group label:last-child {
      border-radius: 0 0 3px 3px;
      border: none;
  }

  .listing-group input[type='checkbox'] {
      display: none;
  }

  .listing-group input[type='checkbox'] + label {
      background-color: #3386c0;
      display: block;
      cursor: pointer;
      padding: 10px;
      border-bottom: 1px solid rgba(0, 0, 0, 0.25);
  }

  .listing-group input[type='checkbox'] + label {
      background-color: #3386c0;
      text-transform: capitalize;
  }

  .listing-group input[type='checkbox'] + label:hover,
  .listing-group input[type='checkbox']:checked + label {
      background-color: #4ea0da;
  }

  .listing-group input[type='checkbox']:checked + label:before {
      content: '✔';
      margin-right: 5px;
  }
```

### Basic JavaScript setup

```html
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Toggle interactions</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
<style>
  body {margin: 0; padding: 0;}
  #map {position: absolute; top: 0; bottom: 0; width: 100%;}
  .listing-group {
        font: 12px/20px 'Helvetica Neue', Arial, Helvetica, sans-serif;
        font-weight: 600;
        position: absolute;
        top: 10px;
        left: 10px;
        z-index: 1;
        border-radius: 3px;
        max-width: 20%;
        color: #fff;
    }

    .listing-group input[type='checkbox']:first-child + label {
        border-radius: 3px 3px 0 0;
    }

    .listing-group label:last-child {
        border-radius: 0 0 3px 3px;
        border: none;
    }

    .listing-group input[type='checkbox'] {
        display: none;
    }

    .listing-group input[type='checkbox'] + label {
        background-color: #3386c0;
        display: block;
        cursor: pointer;
        padding: 10px;
        border-bottom: 1px solid rgba(0, 0, 0, 0.25);
    }

    .listing-group input[type='checkbox'] + label {
        background-color: #3386c0;
        text-transform: capitalize;
    }

    .listing-group input[type='checkbox'] + label:hover,
    .listing-group input[type='checkbox']:checked + label {
        background-color: #4ea0da;
    }

    .listing-group input[type='checkbox']:checked + label:before {
        content: '✔';
        margin-right: 5px;
    }
</style>
</head>
<body>
<div id="map"></div>
<nav id="listing-group" class="listing-group">
    <input type="checkbox" id="scrollZoom" checked="checked" />
    <label for="scrollZoom">Scroll zoom</label>
    <input type="checkbox" id="boxZoom" checked="checked" />
    <label for="boxZoom">Box zoom</label>
    <input type="checkbox" id="dragRotate" checked="checked" />
    <label for="dragRotate">Drag rotate</label>
    <input type="checkbox" id="dragPan" checked="checked" />
    <label for="dragPan">Drag pan</label>
    <input type="checkbox" id="keyboard" checked="checked" />
    <label for="keyboard">Keyboard</label>
    <input type="checkbox" id="doubleClickZoom" checked="checked" />
    <label for="doubleClickZoom">Double click zoom</label>
    <input type="checkbox" id="touchZoomRotate" checked="checked" />
    <label for="touchZoomRotate">Touch zoom rotate</label>
</nav>

<script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
        container: 'map',
        style: maptilersdk.MapStyle.STREETS, 
        center: [103.8382, 1.3565],
        zoom: 10.71
    });

    document
        .getElementById('listing-group')
        .addEventListener('change', function (e) {
            const handler = e.target.id;
            if (e.target.checked) {
                map[handler].enable();
            } else {
                map[handler].disable();
            }
        });
</script>
</body>
</html>
```

## Related examples

### [Disable scroll zoom](https://docs.maptiler.com/sdk-js/examples/disable-scroll-zoom/)

Examples

Prevent scroll actions from zooming your interactive map.

### [Disable map rotation](https://docs.maptiler.com/sdk-js/examples/disable-rotation/)

Examples

Prevent users from rotating your interactive map.
