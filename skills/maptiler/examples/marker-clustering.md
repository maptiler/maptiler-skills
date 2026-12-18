# Recipe: High-Density Point Clustering (`cluster: true`)

> Display clustered point datasets with dynamic count badges, click-to-expand cluster zooming (`getClusterExpansionZoom`), and individual point popups. Keep client-side GeoJSON clustering at **<= 50,000 points** (for larger datasets, upload to MapTiler Cloud via the Tilesets Admin API).

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Point Clustering</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; }
    #map { position: relative; width: 100%; height: 100vh; }
  </style>
</head>
<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    // Generate 500 sample store points around London (client-side cap <= 50,000 points)
    const features = Array.from({ length: 500 }, (_, i) => ({
      type: 'Feature',
      properties: { id: i + 1, name: `Store #${i + 1}`, revenue: Math.round(20 + (i * 13) % 180) },
      geometry: {
        type: 'Point',
        coordinates: [-0.1276 + (Math.sin(i * 12.9) * 0.25), 51.5072 + (Math.cos(i * 7.3) * 0.14)],
      },
    }));

    const storesGeoJSON = { type: 'FeatureCollection', features };

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [-0.1276, 51.5072],
      zoom: 10.5,
      navigationControl: 'top-right',
    });

    const addClusterLayers = () => {
      if (map.getSource('stores')) return;

      map.addSource('stores', {
        type: 'geojson',
        data: storesGeoJSON,
        cluster: true,
        clusterMaxZoom: 14,
        clusterRadius: 50,
      });

      map.addLayer({
        id: 'clusters',
        type: 'circle',
        source: 'stores',
        filter: ['has', 'point_count'],
        paint: {
          'circle-color': ['step', ['get', 'point_count'], '#38bdf8', 25, '#0084FF', 100, '#1d4ed8'],
          'circle-radius': ['step', ['get', 'point_count'], 18, 25, 24, 100, 32],
          'circle-stroke-width': 2,
          'circle-stroke-color': '#ffffff',
        },
      });

      map.addLayer({
        id: 'cluster-count',
        type: 'symbol',
        source: 'stores',
        filter: ['has', 'point_count'],
        layout: {
          'text-field': '{point_count_abbreviated}',
          'text-size': 12,
        },
        paint: { 'text-color': '#ffffff' },
      });

      map.addLayer({
        id: 'unclustered-point',
        type: 'circle',
        source: 'stores',
        filter: ['!', ['has', 'point_count']],
        paint: {
          'circle-color': '#0084FF',
          'circle-radius': 6,
          'circle-stroke-width': 2,
          'circle-stroke-color': '#ffffff',
        },
      });

      map.on('click', 'clusters', async (e) => {
        const cluster = e.features[0];
        const zoom = await map.getSource('stores').getClusterExpansionZoom(cluster.properties.cluster_id);
        map.easeTo({ center: cluster.geometry.coordinates, zoom });
      });

      map.on('click', 'unclustered-point', (e) => {
        const { coordinates } = e.features[0].geometry;
        const { name, revenue } = e.features[0].properties;
        new maptilersdk.Popup()
          .setLngLat(coordinates)
          .setHTML(`<strong>${name}</strong><br/>Monthly Revenue: $${revenue}k`)
          .addTo(map);
      });

      for (const layerId of ['clusters', 'unclustered-point']) {
        map.on('mouseenter', layerId, () => { map.getCanvas().style.cursor = 'pointer'; });
        map.on('mouseleave', layerId, () => { map.getCanvas().style.cursor = ''; });
      }
    };

    if (map.isStyleLoaded()) {
      addClusterLayers();
    } else {
      map.once('load', addClusterLayers);
    }
  </script>
</body>
</html>
```
