# Source: https://docs.maptiler.com/sdk-js/examples/custom-marker-icons/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add custom icons with markers | JavaScript maps SDK"
description: "Add custom marker icons to your map."
---

# Add custom icons with markers

Enhance your map by incorporating personalized icons using the [`Marker`](https://docs.maptiler.com/sdk-js/api/markers/#marker) feature. This functionality allows you to include custom icons that align with your specific preferences.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, Popup, Marker } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = "YOUR_MAPTILER_API_KEY";
const geojson = {
  type: "FeatureCollection",
  features: [
    {
      type: "Feature",
      properties: {
        message: "Foo",
        iconSize: [60, 60],
      },
      geometry: {
        type: "Point",
        coordinates: [-66.324462890625, -16.024695711685304],
      },
    },
    {
      type: "Feature",
      properties: {
        message: "Bar",
        iconSize: [50, 50],
      },
      geometry: {
        type: "Point",
        coordinates: [-61.2158203125, -15.97189158092897],
      },
    },
    {
      type: "Feature",
      properties: {
        message: "Baz",
        iconSize: [40, 40],
      },
      geometry: {
        type: "Point",
        coordinates: [-63.29223632812499, -18.28151823530889],
      },
    },
  ],
};

const map = new Map({
  container: "map",
  style: MapStyle.STREETS,
  center: [-65.017, -16.457],
  zoom: 5,
});

// add markers to map
geojson.features.forEach(function (marker) {
  // A custom element replaces the default marker. Its size comes from the feature's
  // properties, so each marker can have a different size.
  const el = document.createElement("div");
  el.className = "marker";
  el.style.backgroundImage = `url(https://docs.maptiler.com/sdk-js/examples/custom-marker-icons/${marker.properties.iconSize[0]}.jpg)`;
  el.style.width = marker.properties.iconSize[0] + "px";
  el.style.height = marker.properties.iconSize[1] + "px";

  // offset (in pixels) moves the popup away from the marker, so it doesn't cover the icon.
  const popup = new Popup({ offset: 25 }).setText(marker.properties.message);

  // setPopup() opens the popup when the marker is clicked: no click listener is needed.
  const customMarker = new Marker({ element: el })
    .setLngLat(marker.geometry.coordinates)
    .setPopup(popup);

  // Add markers with map.addMarker(); marker.addTo(map) is deprecated in SDK v5.
  map.addMarker(customMarker);
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Add custom icons with Markers | NPM example</title>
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

.marker {
  display: block;
  border: none;
  border-radius: 50%;
  cursor: pointer;
  padding: 0;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">

<head>
  <meta charset="UTF-8" />
  <meta http-equiv="X-UA-Compatible" content="IE=edge" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Add custom icons with Markers</title>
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

    .marker {
      display: block;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      padding: 0;
    }
  </style>
</head>

<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
    const geojson = {
      type: "FeatureCollection",
      features: [
        {
          type: "Feature",
          properties: {
            message: "Foo",
            iconSize: [60, 60],
          },
          geometry: {
            type: "Point",
            coordinates: [-66.324462890625, -16.024695711685304],
          },
        },
        {
          type: "Feature",
          properties: {
            message: "Bar",
            iconSize: [50, 50],
          },
          geometry: {
            type: "Point",
            coordinates: [-61.2158203125, -15.97189158092897],
          },
        },
        {
          type: "Feature",
          properties: {
            message: "Baz",
            iconSize: [40, 40],
          },
          geometry: {
            type: "Point",
            coordinates: [-63.29223632812499, -18.28151823530889],
          },
        },
      ],
    };

    const map = new maptilersdk.Map({
      container: "map",
      style: maptilersdk.MapStyle.STREETS,
      center: [-65.017, -16.457],
      zoom: 5,
    });

    // add markers to map
    geojson.features.forEach(function (marker) {
      // A custom element replaces the default marker. Its size comes from the feature's
      // properties, so each marker can have a different size.
      const el = document.createElement("div");
      el.className = "marker";
      el.style.backgroundImage = `url(https://docs.maptiler.com/sdk-js/examples/custom-marker-icons/${marker.properties.iconSize[0]}.jpg)`;
      el.style.width = marker.properties.iconSize[0] + "px";
      el.style.height = marker.properties.iconSize[1] + "px";

      // offset (in pixels) moves the popup away from the marker, so it doesn't cover the icon.
      const popup = new maptilersdk.Popup({ offset: 25 }).setText(marker.properties.message);

      // setPopup() opens the popup when the marker is clicked: no click listener is needed.
      const customMarker = new maptilersdk.Marker({ element: el })
        .setLngLat(marker.geometry.coordinates)
        .setPopup(popup);

      // Add markers with map.addMarker(); marker.addTo(map) is deprecated in SDK v5.
      map.addMarker(customMarker);
    });
  </script>
</body>

</html>
```

## Related examples

### [Add an icon to the map](https://docs.maptiler.com/sdk-js/examples/add-image/)

Examples

Add icons from external URLs to symbol map layers.

### [Add custom icon (PNG) to a point layer](https://docs.maptiler.com/sdk-js/examples/custom-points-icon-png/)

Examples

Display a point layer using custom PNG icons.

### [Add custom icon (SVG) to a point layer](https://docs.maptiler.com/sdk-js/examples/custom-points-icon-svg/)

Examples

Display a point layer using custom SVG icons.

### [GeoJSON point layer](https://docs.maptiler.com/sdk-js/examples/geojson-point/)

Tutorials

Add a GeoJSON point overlay to your map application.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Marker](https://docs.maptiler.com/sdk-js/api/markers/#marker)
