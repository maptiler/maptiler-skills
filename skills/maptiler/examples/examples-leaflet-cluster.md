# Source: https://docs.maptiler.com/leaflet/examples/cluster/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Visualize points as cluster maps in Leaflet | Leaflet"
description: "Visualize data points as cluster maps using Leaflet JS."
---

# Visualize points as cluster maps in Leaflet

This tutorial shows how to visualize points as cluster maps with Leaflet JS. Learn how to group data points into clusters for effective data analysis and visualization.

In this Leaflet example, we use the Leaflet.markercluster plugin to create a cluster map with smooth animations and high-performance.

### NPM module setup

```bash
npm install --save @maptiler/leaflet-maptilersdk leaflet leaflet.markercluster
```

#### main.js

```js
import { MaptilerLayer, MapStyle } from '@maptiler/leaflet-maptilersdk';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet.markercluster';
import 'leaflet.markercluster/dist/MarkerCluster.css';
import 'leaflet.markercluster/dist/MarkerCluster.Default.css';

const key = 'YOUR_MAPTILER_API_KEY';
const map = new L.Map('map', {maxZoom: 22}).setView([0, 20], 1);
const mtLayer = new MaptilerLayer({
  style: MapStyle.DATAVIZ.LIGHT,
  apiKey: key,
}).addTo(map);

const markers = L.markerClusterGroup();

(async () => {
  const response = await fetch('https://docs.maptiler.com/sdk-js/assets/earthquakes.geojson');
  const jsonData = await response.json();

  for (let i = 0; i < jsonData.features.length; i++) {
    const feature = jsonData.features[i];
    const title = feature.properties.mag;
    const marker = L.marker(new L.LatLng(feature.geometry.coordinates[1], feature.geometry.coordinates[0]), { title: title });
    marker.bindPopup(`${title}`);
    markers.addLayer(marker);
  }

  map.addLayer(markers);
})();
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Visualize points as cluster maps in Leaflet | NPM example</title>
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
#map {position: absolute; top: 0; right: 0; bottom: 0; left: 0;}
```

### Basic JavaScript setup

```html
<html>
<head>
  <title>Cluste</title>
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
  <script src="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.umd.min.js"></script>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.css" rel="stylesheet" />
  <script src="https://cdn.maptiler.com/leaflet-maptilersdk/v4.1.0/leaflet-maptilersdk.umd.min.js"></script>
  
  <script src='https://cdnjs.cloudflare.com/ajax/libs/leaflet.markercluster/1.5.3/leaflet.markercluster.js'></script>
  <link href='https://cdnjs.cloudflare.com/ajax/libs/leaflet.markercluster/1.5.3/MarkerCluster.css' rel='stylesheet' />
  <link href='https://cdnjs.cloudflare.com/ajax/libs/leaflet.markercluster/1.5.3/MarkerCluster.Default.css' rel='stylesheet' />
  <style>
    #map {position: absolute; top: 0; right: 0; bottom: 0; left: 0;}
  </style>
</head>
<body>
	<div id="map"></div>
	<script>
    const key = 'YOUR_MAPTILER_API_KEY';
    const map = new L.Map('map', {maxZoom: 22}).setView([0, 20], 1);
    const mtLayer = L.maptiler.maptilerLayer({
      style: L.maptiler.MapStyle.DATAVIZ.LIGHT,
      apiKey: key,
    }).addTo(map);

    const markers = L.markerClusterGroup();

    (async () => {
      const response = await fetch('https://docs.maptiler.com/sdk-js/assets/earthquakes.geojson');
      const jsonData = await response.json();

      for (let i = 0; i < jsonData.features.length; i++) {
        const feature = jsonData.features[i];
        const title = feature.properties.mag;
        const marker = L.marker(new L.LatLng(feature.geometry.coordinates[1], feature.geometry.coordinates[0]), { title: title });
        marker.bindPopup(`${title}`);
        markers.addLayer(marker);
      }

      map.addLayer(markers);
    })();
    
	</script>
</body>
</html>
```

Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.

## Related examples

### [Plotting millions of points in Leaflet](https://docs.maptiler.com/leaflet/examples/helpers-point/)

Examples

Display millions of points efficiently in Leaflet using maptilersdk.

### [How to create a heatmap layer in Leaflet](https://docs.maptiler.com/leaflet/examples/helpers-heatmap/)

Examples

Create heatmap layers in Leaflet using the maptilersdk plugin.
