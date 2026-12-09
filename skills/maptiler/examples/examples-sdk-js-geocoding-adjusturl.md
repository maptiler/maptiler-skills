# Source: https://docs.maptiler.com/sdk-js/examples/geocoding-adjusturl/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Customize API request from geocoding control | Geocoding | JavaScript maps SDK"
description: "Modify geocoding URLs before fetching using the adjustUrl option."
---

# Customize API request from geocoding control

Use the `adjustUrl` option when initializing the geocoding control to modify the geocoding URL prior to fetching. This options supersedes the **deprecated** `adjustUrlQuery` option. Thanks to this capability you can have full control over how the search control behaves.

In this example, we will use the option to customize the URL specifically for coordinate-based searches (reverse geocoding) to display only results of the address type and limit the output to 3 entries. For other search types, it returns all kinds of elements. For instance, entering `41.394442, 2.156936` in the search box, it will return a list of 3 addresses.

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
  style: MapStyle.STREETS,
  geolocate: true
});

//set geocoding control enable reverse and adjustUrl for reverse geocoding
const gc = new GeocodingControl({
  enableReverse: "always",
  adjustUrl(url) {
    // for reverse geocoding use only address type
    if (/\/\d+\.?\d*%2C\d+.?\d*.json$/.test(url.pathname)) {
      url.searchParams.set("types", "address");
      url.searchParams.set("limit", "3");
    }
  },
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
  <title>MapTiler Geocoding control adjustUrl | NPM example</title>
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
  <title>MapTiler Geocoding control adjustUrl</title>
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
      style: maptilersdk.MapStyle.STREETS,
      geolocate: true
    });

    //set geocoding control enable reverse and adjustUrl for reverse geocoding
    const gc = new GeocodingControl({
      enableReverse: "always",
      adjustUrl(url) {
        // for reverse geocoding use only address type
        if (/\/\d+\.?\d*%2C\d+.?\d*.json$/.test(url.pathname)) {
          url.searchParams.set("types", "address");
          url.searchParams.set("limit", "3");
        }
      },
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

### [Geocoding API](https://docs.maptiler.com/sdk-js/examples/geocoding/)

Tutorials

Search for places using the MapTiler Geocoding API.

### [Geocoding limit results by a drawn area](https://docs.maptiler.com/sdk-js/examples/geocoding-filter-draw-bbox/)

Examples

Limit geocoding search results to a drawn polygon bounding box.

### [Geocoding search results by proximity to a specific point](https://docs.maptiler.com/sdk-js/examples/geocoding-filter-proximity/)

Examples

Rank geocoding search results higher based on proximity.

### [Reverse geocoding uses the user’s location](https://docs.maptiler.com/sdk-js/examples/geocoding-reverse-json/)

Examples

Search for places by transforming coordinates into place names.
