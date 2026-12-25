# Recipe: 3D Buildings Extrusion (`buildings` Vector Tileset)

> Render granular 3D buildings using MapTiler's specialized `buildings` tileset (`height`, `height_min`, `facade_color`) placed underneath basemap street/place labels.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — 3D Buildings Extrusion</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; }
    #map { position: relative; width: 100%; height: 100vh; }
  </style>
</head>
<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [139.7671, 35.6812], // [lng, lat] — Tokyo
      zoom: 16,
      pitch: 60,
      bearing: -25,
      navigationControl: 'top-right',
    });

    const addBuildingsLayer = () => {
      if (map.getSource('specialized-buildings')) return;

      // MapTiler SDK auto-injects config.apiKey; do NOT append ?key= manually
      map.addSource('specialized-buildings', {
        type: 'vector',
        url: 'https://api.maptiler.com/tiles/buildings/tiles.json',
      });

      // Insert below the labels: first label layer above all other map layers (works in every MapTiler style)
      const { layers } = map.getStyle();
      const labelsId = layers[layers.findLastIndex((l) => l.type !== 'symbol') + 1]?.id;

      // Specialized buildings tileset uses height / height_min / facade_color (NOT render_height)
      map.addLayer(
        {
          id: 'buildings-3d',
          source: 'specialized-buildings',
          'source-layer': 'building',
          type: 'fill-extrusion',
          minzoom: 13,
          paint: {
            'fill-extrusion-color': ['coalesce', ['get', 'facade_color'], '#cbd5e1'],
            'fill-extrusion-height': ['coalesce', ['get', 'height'], 0],
            'fill-extrusion-base': ['coalesce', ['get', 'height_min'], 0],
            'fill-extrusion-opacity': 0.9,
          },
        },
        labelsId
      );
    };

    map.onReadyAsync().then(addBuildingsLayer);
  </script>
</body>
</html>
```
