# Recipe: Vector Layer Helpers (`helpers.addPolyline`, `addPolygon`, `addHeatmap`)

> Use `@maptiler/sdk` built-in `helpers.*` utilities for one-line polylines, polygons, and heatmaps ordered cleanly beneath basemap labels (`beforeId: 'waterway-label'`).

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Layer Helpers</title>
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

    const routeGeoJSON = {
      type: 'Feature',
      geometry: {
        type: 'LineString',
        coordinates: [[-0.1419, 51.5014], [-0.1276, 51.5072], [-0.0982, 51.5138], [-0.0754, 51.5055]],
      },
    };

    const heatmapPoints = {
      type: 'FeatureCollection',
      features: Array.from({ length: 120 }, (_, i) => ({
        type: 'Feature',
        properties: { intensity: (i % 5) + 1 },
        geometry: {
          type: 'Point',
          coordinates: [-0.12 + Math.sin(i * 3.1) * 0.04, 51.505 + Math.cos(i * 2.7) * 0.02],
        },
      })),
    };

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.DATAVIZ.DARK,
      center: [-0.11, 51.507],
      zoom: 12.2,
      navigationControl: 'top-right',
    });

    const addHelperLayers = () => {
      maptilersdk.helpers.addHeatmap(map, {
        data: heatmapPoints,
        property: 'intensity',
        weight: [
          { propertyValue: 1, value: 0.2 },
          { propertyValue: 5, value: 1 },
        ],
        colorRamp: maptilersdk.ColorRampCollection.TURBO,
        radius: 26,
        opacity: 0.75,
        beforeId: 'waterway-label',
      });

      maptilersdk.helpers.addPolyline(map, {
        data: routeGeoJSON,
        lineColor: '#00D2FF',
        lineWidth: 4,
        outline: true,
        outlineColor: '#0b1118',
        beforeId: 'waterway-label',
      });
    };

    if (map.isStyleLoaded()) addHelperLayers(); else map.once('load', addHelperLayers);
  </script>
</body>
</html>
```
