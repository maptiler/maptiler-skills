# Source: https://docs.maptiler.com/sdk-js/examples/style-by-settings/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Set dark mode based on system settings | JavaScript maps SDK"
description: "Switch map light/dark mode based on system color settings."
---

# Set dark mode based on system settings

This example shows how to change the map mode (light/dark) of the map based on the system settings.

The dark mode become more and more popular. To determine whether the system settings are normal or dark, we employ the matchMedia function that allows checking programmatically whether a CSS media query (prefers-color-scheme) has been fulfilled or not.

### NPM module setup

```bash
npm install --save @maptiler/sdk bootstrap bootstrap-icons
```

#### main.js

```js
import { config, MapStyle, Map } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';
import 'bootstrap';
import 'bootstrap/dist/css/bootstrap.min.css';
import 'bootstrap-icons';
import 'bootstrap-icons/font/bootstrap-icons.css';

config.apiKey = 'YOUR_MAPTILER_API_KEY';

let mediaQueryObj = window.matchMedia('(prefers-color-scheme: dark)');
let isDarkMode = mediaQueryObj.matches;

let activeMode = isDarkMode ? "dark" : "light";
const style = getStyleByMode(activeMode);
if (isDarkMode) {
  document.getElementById("modeSwitch").checked = true;
}

function getStyleByMode(mode) {
  return (mode == 'dark') ? MapStyle.DATAVIZ.DARK : MapStyle.DATAVIZ.LIGHT;
}

function switchMode(mode) {
  activeMode = mode;
  const style = getStyleByMode(mode);
  map.setStyle(style);
}

const map = new Map({
  container: 'map',
  style: getStyleByMode(activeMode),
  center: [2.31632, 48.86239],
  zoom: 6,
  hash: true
});

document.getElementById("modeSwitch").addEventListener('change', function() {
  if (this.checked && activeMode == "light") {
    switchMode("dark");
  } else if (!this.checked && activeMode == "dark") {
    switchMode("light");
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
  <title>How to change the style (light/dark) of the map based on system settings | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map">
  <div class="btns hero-card rounded-3 shadow-lg">
    <form>
      <div class="">
        <label class="form-label">Select mode</label>
      </div>
      <div class="d-flex">
        <span class="me-1"><i class="bi bi-sun"></i></span>
        <div class="form-check form-switch">
          <input class="form-check-input" type="checkbox" role="switch" id="modeSwitch">
          <label class="form-check-label" for="modeSwitch"><i class="bi bi-moon"></i></label>
        </div>
      </div>
    </form>
  </div>
  </div>
  <script type="module" src="./main.js"></script>
</body>
</html>
```

#### style.css

```css
body { margin: 0; padding: 0; }
	#map { position: absolute; top: 0; bottom: 0; width: 100%; }
.btns {
  z-index: 1000;
  position: relative;
  background-color: var(--bs-white);
  width: fit-content;
  padding: 10px;
}
```

### Basic JavaScript setup

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<title>How to change the style (light/dark) of the map based on system settings</title>
<meta name="viewport" content="initial-scale=1,maximum-scale=1,user-scalable=no" />
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
<link
  href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
  rel="stylesheet"
  integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH"
  crossorigin="anonymous"
/>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.9.1/font/bootstrap-icons.css">
<style>
	body { margin: 0; padding: 0; }
	#map { position: absolute; top: 0; bottom: 0; width: 100%; }
  .btns {
    z-index: 1000;
    position: relative;
    background-color: var(--bs-white);
    width: fit-content;
    padding: 10px;
  }
</style>
</head>
<body>
<div id="map">
  <div class="btns hero-card rounded-3 shadow-lg">
    <form>
      <div class="">
        <label class="form-label">Select mode</label>
      </div>
      <div class="d-flex">
        <span class="me-1"><i class="bi bi-sun"></i></span>
        <div class="form-check form-switch">
          <input class="form-check-input" type="checkbox" role="switch" id="modeSwitch">
          <label class="form-check-label" for="modeSwitch"><i class="bi bi-moon"></i></label>
        </div>
      </div>
    </form>
  </div>
</div>

<script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
  maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

  let mediaQueryObj = window.matchMedia('(prefers-color-scheme: dark)');
  let isDarkMode = mediaQueryObj.matches;

  let activeMode = isDarkMode ? "dark" : "light";
  const style = getStyleByMode(activeMode);
  if (isDarkMode) {
    document.getElementById("modeSwitch").checked = true;
  }

  function getStyleByMode(mode) {
    return (mode == 'dark') ? maptilersdk.MapStyle.DATAVIZ.DARK : maptilersdk.MapStyle.DATAVIZ.LIGHT;
  }

  function switchMode(mode) {
    activeMode = mode;
    const style = getStyleByMode(mode);
    map.setStyle(style);
  }

  const map = new maptilersdk.Map({
    container: 'map',
    style: getStyleByMode(activeMode),
    center: [2.31632, 48.86239],
    zoom: 6,
    hash: true
  });

  document.getElementById("modeSwitch").addEventListener('change', function() {
    if (this.checked && activeMode == "light") {
      switchMode("dark");
    } else if (!this.checked && activeMode == "dark") {
      switchMode("light");
    }
  });
</script>
</body>
</html>
```

## Related examples

### [Change to dark mode at sunset](https://docs.maptiler.com/sdk-js/examples/style-by-daytime/)

Examples

Toggle light and dark map modes based on time.

### [Switch to dark mode inside tunnels](https://docs.maptiler.com/sdk-js/examples/style-by-tunnel/)

Examples

Change map style to dark mode when entering tunnels.

### [Built-in map styles](https://docs.maptiler.com/sdk-js/examples/built-in-styles/)

Tutorials

Easily create beautiful maps using reliable built-in styles.

### [Change map styles](https://docs.maptiler.com/sdk-js/examples/change-map-styles/)

Tutorials

Switch between built-in and custom map styles dynamically.
