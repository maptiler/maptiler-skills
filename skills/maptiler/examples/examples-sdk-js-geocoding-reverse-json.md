# Source: https://docs.maptiler.com/sdk-js/examples/geocoding-reverse-json/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Reverse geocoding uses the user’s location to search for places | Geocoding | JavaScript maps SDK"
description: "Search for places by transforming coordinates into place names."
---

# Reverse geocoding uses the user’s location to search for places

This example demonstrates the process of discovering locations by inputting coordinates (known as reverse geocoding) obtained from the user’s current position. Reverse geocoding transforms coordinates into place names.

By default, the example displays the user’s location, which is determined based on their IP address. However, you also have the option to manually enter specific coordinates in the designated text fields or utilize the map interface (click on the map) to search for places at those particular coordinates.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, GeolocationType, geocoding, Marker } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = "YOUR_MAPTILER_API_KEY";

const map = new Map({
  container: "map", // container's id or the HTML element to render the map
  style: MapStyle.STREETS.LIGHT,
  geolocate: GeolocationType.POINT,
});

map.on("click", async (e) => {
  const { lng, lat } = e.lngLat;
  document.getElementById("lat").value = lat;
  document.getElementById("lng").value = lng;
  reverseGeocoding(lng, lat);
});

map.on("load", function () {
  const { lng, lat } = map.getCenter();
  document.getElementById("lat").value = lat;
  document.getElementById("lng").value = lng;
  reverseGeocoding(lng, lat);
});

document.getElementById("btn-search-reverse").addEventListener("click", function () {
  const lng = parseFloat(document.getElementById("lng").value);
  const lat = parseFloat(document.getElementById("lat").value);
  reverseGeocoding(lng, lat);
});

let marker;

async function reverseGeocoding(lng, lat) {
  if (!lng || !lat || lng === "" || lat === "") {
    document.getElementById("results").innerHTML = "";
  } else {
    const result = await geocoding.reverse([lng, lat]);
    document.getElementById("results").innerHTML = JSON.stringify(result, null, 2);
    if (marker) {
      marker.setLngLat([lng, lat]);
    } else {
      marker = new Marker().setLngLat([lng, lat]);
      map.addMarker(marker);
    }
    map.flyTo({
      center: [lng, lat],
      padding: { right: window.innerWidth / 2 },
      essential: true, // this animation is considered essential with respect to prefers-reduced-motion
    });
  }
}
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Reverse geocoding | NPM example</title>
  <link rel="stylesheet" href="./style.css">
    <link rel="stylesheet" href="https://docs.maptiler.com/styles/base.css">
</head>
<body>
  <div id="map"></div>
  <div class="coordinates">
    <div class="mb-1">
      <input
        type="text"
        class="form-control"
        id="lat"
        placeholder="Latitude"
        aria-label="Latitude"
      />
    </div>
    <div class="mb-1">
      <input
        type="text"
        class="form-control"
        id="lng"
        placeholder="Longitude"
        aria-label="Longitude"
      />
    </div>
    <div>
      <button type="button" id="btn-search-reverse" class="btn btn-primary">Search</button>
    </div>
  </div>
  <pre id="results"></pre>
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
#results {
  position: absolute;
  top: 0;
  right: 0;
  bottom: 0;
  width: 50%;
  overflow: auto;
  background: rgba(255, 255, 255, 0.8);
  color: var(--bs-secondary);
  font-size: 0.7em;
}
.coordinates {
  position: relative;
  top: 5px;
  left: 5px;
  z-index: 1000;
  width: fit-content;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Reverse geocoding</title>
    <link href="https://docs.maptiler.com/styles/base.css" rel="stylesheet" />
    <link
      href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css"
      rel="stylesheet"
    />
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
      #results {
        position: absolute;
        top: 0;
        right: 0;
        bottom: 0;
        width: 50%;
        overflow: auto;
        background: rgba(255, 255, 255, 0.8);
        color: var(--bs-secondary);
        font-size: 0.7em;
      }
      .coordinates {
        position: relative;
        top: 5px;
        left: 5px;
        z-index: 1000;
        width: fit-content;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>
    <div class="coordinates">
      <div class="mb-1">
        <input
          type="text"
          class="form-control"
          id="lat"
          placeholder="Latitude"
          aria-label="Latitude"
        />
      </div>
      <div class="mb-1">
        <input
          type="text"
          class="form-control"
          id="lng"
          placeholder="Longitude"
          aria-label="Longitude"
        />
      </div>
      <div>
        <button type="button" id="btn-search-reverse" class="btn btn-primary">Search</button>
      </div>
    </div>
    <pre id="results"></pre>
    <script type="module">
      import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";

      const map = new maptilersdk.Map({
        container: "map", // container's id or the HTML element to render the map
        style: maptilersdk.MapStyle.STREETS.LIGHT,
        geolocate: maptilersdk.GeolocationType.POINT,
      });

      map.on("click", async (e) => {
        const { lng, lat } = e.lngLat;
        document.getElementById("lat").value = lat;
        document.getElementById("lng").value = lng;
        reverseGeocoding(lng, lat);
      });

      map.on("load", function () {
        const { lng, lat } = map.getCenter();
        document.getElementById("lat").value = lat;
        document.getElementById("lng").value = lng;
        reverseGeocoding(lng, lat);
      });

      document.getElementById("btn-search-reverse").addEventListener("click", function () {
        const lng = parseFloat(document.getElementById("lng").value);
        const lat = parseFloat(document.getElementById("lat").value);
        reverseGeocoding(lng, lat);
      });

      let marker;

      async function reverseGeocoding(lng, lat) {
        if (!lng || !lat || lng === "" || lat === "") {
          document.getElementById("results").innerHTML = "";
        } else {
          const result = await maptilersdk.geocoding.reverse([lng, lat]);
          document.getElementById("results").innerHTML = JSON.stringify(result, null, 2);
          if (marker) {
            marker.setLngLat([lng, lat]);
          } else {
            marker = new maptilersdk.Marker().setLngLat([lng, lat]);
            map.addMarker(marker);
          }
          map.flyTo({
            center: [lng, lat],
            padding: { right: window.innerWidth / 2 },
            essential: true, // this animation is considered essential with respect to prefers-reduced-motion
          });
        }
      }
    </script>
  </body>
</html>
```

## Related examples

### [Geocoding API](https://docs.maptiler.com/sdk-js/examples/geocoding/)

Tutorials

Search for places using the MapTiler Geocoding API.

### [Reverse geocoding](https://docs.maptiler.com/sdk-js/examples/reverse-geocoding/)

Tutorials

Search places by coordinates using reverse geocoding.

### [Geocoding search results by proximity to a specific point](https://docs.maptiler.com/sdk-js/examples/geocoding-filter-proximity/)

Examples

Rank geocoding search results higher based on proximity.

### [Geocoding search results to specified country(ies)](https://docs.maptiler.com/sdk-js/examples/geocoding-filter-country/)

Examples

Limit geocoding control search results to specific countries.
