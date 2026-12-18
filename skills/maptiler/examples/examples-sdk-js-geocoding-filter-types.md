# Source: https://docs.maptiler.com/sdk-js/examples/geocoding-filter-types/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Geocoding search for POIs near the user's location | Geocoding | JavaScript maps SDK"
description: "Filter geocoding search results by specific place types."
---

# Geocoding search for POIs near the user’s location

The search results filter in the geocoding control can be customized by specifying the type (`poi`) and giving higher priority to results near the user’s location. To search for points of interest (POIs) near the user, you can use the `types` and `proximity` options in the control constructor. The geographical point is represented by latitude and longitude coordinates \[lat, lng\]. For a complete list of geocoding control options, please refer to the [Geocoding control’s reference documentation](https://docs.maptiler.com/sdk-js/modules/geocoding/api/api-reference/types/MaptilerGeocoderOptions/). In the example provided, we want to prioritize results near Times Square in New York, such as “hotels” and “bars”. To see the list of available place types, please check the [place types list](https://docs.maptiler.com/guides/developer/location-services/geocoding-search/place-types-values/) in the geocoding API documentation.

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/geocoding-control
```

#### main.js

```js
import { config, Map, MapStyle, GeolocationType } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

import { GeocodingControl } from "@maptiler/geocoding-control/maptilersdk";

config.apiKey = 'YOUR_MAPTILER_API_KEY';
const map = new Map({
  container: 'map', // container id
  style: MapStyle.STREETS.PASTEL,
  geolocate: GeolocationType.POINT
});
//set geocoding control search filter by type POIs
const gc = new GeocodingControl({
  types: ['poi']
});
map.addControl(gc, 'top-left');
map.on('load', function () {
  //set higher priority for the results near the user's location.
  const userLocation = map.getCenter();
  gc.setOptions({
    proximity: [userLocation.lat, userLocation.lng]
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
  <title>MapTiler Geocoding control filter by types | NPM example</title>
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
  <title>MapTiler Geocoding control filter by types</title>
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
      style: maptilersdk.MapStyle.STREETS.PASTEL,
      geolocate: maptilersdk.GeolocationType.POINT
    });
    //set geocoding control search filter by type POIs
    const gc = new GeocodingControl({
      types: ['poi']
    });
    map.addControl(gc, 'top-left');
    map.on('load', function () {
      //set higher priority for the results near the user's location.
      const userLocation = map.getCenter();
      gc.setOptions({
        proximity: [userLocation.lat, userLocation.lng]
      });
    });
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

### [Geocoding limit results by area](https://docs.maptiler.com/sdk-js/examples/geocoding-filter-bbox/)

Examples

Limit geocoding search results to a specific bounding box area.

### [Geocoding search results by proximity to a specific point](https://docs.maptiler.com/sdk-js/examples/geocoding-filter-proximity/)

Examples

Rank geocoding search results higher based on proximity.

### [Geocoding search results to specified country(ies)](https://docs.maptiler.com/sdk-js/examples/geocoding-filter-country/)

Examples

Limit geocoding control search results to specific countries.
