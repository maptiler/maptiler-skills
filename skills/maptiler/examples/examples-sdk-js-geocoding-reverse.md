# Source: https://docs.maptiler.com/sdk-js/examples/geocoding-reverse/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Search features by coordinates using the geocoding control | Geocoding | JavaScript maps SDK"
description: "Perform coordinate-based searches using the reverse geocoding control."
---

# Search features by coordinates using the geocoding control

Activate the `enableReverse` option during geocoding control initialization to support coordinate-based searches.

Setting this option to `"always"` lets you locate features using names, addresses, and coordinate pairs. For example typing `41.874836, -87.628261` in the search box will display items that match those coordinates, addresses, regions, states, etc.

Geocoding (forward geocoding and reverse geocoding) is a technique for place identification - either by name or coordinates. See the [Geocoding page](https://www.maptiler.com/cloud/geocoding/) for more details.

Click on the map or type a coordinate in the search box to search for addresses

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/geocoding-control
```

#### main.js

```js
import { config, Map, MapStyle } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

import { GeocodingControl } from "@maptiler/geocoding-control/maptilersdk";

config.apiKey = 'YOUR_MAPTILER_API_KEY';

const map = new Map({
  container: 'map', // container id
  style: MapStyle.STREETS.LIGHT,
  geolocate: true
});

//set geocoding control search by coodinates (reverse geocoding)
const gc = new GeocodingControl({
  enableReverse: "always",
});

map.addControl(gc, 'top-left');
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>MapTiler Geocoding control reverse geocoding | NPM example</title>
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
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>MapTiler Geocoding control reverse geocoding</title>
  <script type="importmap">
    {
      "imports": {
        "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs"
      }
    }
  </script>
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
    import * as maptilersdk from "@maptiler/sdk";
    import { GeocodingControl } from "https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.cdn.mjs";

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map', // container id
      style: maptilersdk.MapStyle.STREETS.LIGHT,
      geolocate: true
    });

    //set geocoding control search by coodinates (reverse geocoding)
    const gc = new GeocodingControl({
      enableReverse: "always",
    });

    map.addControl(gc, 'top-left');
  </script>
</body>

</html>
```

## Learn more

Check the [MapTiler Geocoding control API reference](https://docs.maptiler.com/sdk-js/modules/geocoding/api/api-reference/) for all search options. For example specifying the language of the results, etc.

Do you want to see how the geocoder component is made? Check the [MapTiler Geocoding control repository](https://github.com/maptiler/maptiler-geocoding-control). You can also use it as inspiration to create your component.

Discover the process of integrating the geocoding control feature into your **React** ([Geocoding React component repository](https://docs.maptiler.com/sdk-js/modules/geocoding/api/usage/react/)) or **Svelte** ([Geocoding Svelte component](https://docs.maptiler.com/sdk-js/modules/geocoding/api/usage/svelte/)) applications. Additionally, you have the option to use the [VanillaJS version](https://docs.maptiler.com/sdk-js/modules/geocoding/api/usage/vanilla-js/) to customize it for any of your applications.

Are you currently using a different map library? No worries! Learn how to incorporate the geocoding control functionality with **Leaflet** ([Leaflet Geocoding control](https://docs.maptiler.com/leaflet/examples/geocoding-control)), **OpenLayers** ([OpenLayers Geocoding control](https://docs.maptiler.com/openlayers/examples/geocoding-control/)), or **MapLibre GL JS** ([MapLibre GL JS Geocoding control](https://docs.maptiler.com/sdk-js/modules/geocoding/api/usage/maplibre-gl-js/)).

## Related examples

### [Reverse geocoding](https://docs.maptiler.com/sdk-js/examples/reverse-geocoding/)

Tutorials

Search places by coordinates using reverse geocoding.

### [Customize API request (geocoding control)](https://docs.maptiler.com/sdk-js/examples/geocoding-adjusturl/)

Examples

Modify geocoding URLs before fetching using the adjustUrl option.

### [Geocoding API](https://docs.maptiler.com/sdk-js/examples/geocoding/)

Tutorials

Search for places using the MapTiler Geocoding API.

### [Geocoding search results to specified country(ies)](https://docs.maptiler.com/sdk-js/examples/geocoding-filter-country/)

Examples

Limit geocoding control search results to specific countries.
