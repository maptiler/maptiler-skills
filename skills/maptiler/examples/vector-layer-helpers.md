# Recipe: Data Layers (`HeatmapLayer`, `LineLayer`, `PolygonLayer`, `PointLayer`)

> One-object heatmaps, lines, polygons and points, placed below the basemap labels. Needs SDK JS **5.1 or newer**. These classes replace `helpers.addHeatmap`, `addPolyline`, `addPolygon` and `addPoint`, which SDK 5.1 marks as deprecated. A data layer keeps its state: change it later with `setStyle()` / `setData()`, and it survives `map.setStyle()`.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Data Layers</title>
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

    const route = {
      type: 'Feature',
      properties: {},
      geometry: {
        type: 'LineString',
        coordinates: [[-0.1419, 51.5014], [-0.1276, 51.5072], [-0.0982, 51.5138], [-0.0754, 51.5055]],
      },
    };

    const zone = {
      type: 'Feature',
      properties: {},
      geometry: {
        type: 'Polygon',
        coordinates: [[[-0.105, 51.492], [-0.07, 51.492], [-0.07, 51.501], [-0.105, 51.501], [-0.105, 51.492]]],
      },
    };

    const heatPoints = {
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

    await map.onReadyAsync();

    // Insert below the labels: first label layer above all other map layers (works in every MapTiler style)
    const { layers } = map.getStyle();
    const labelsId = layers[layers.findLastIndex((l) => l.type !== 'symbol') + 1]?.id;

    // `color` is required. A ColorRamp is read along the density (heatmap) or at `property` (other layers)
    const heatmap = new maptilersdk.HeatmapLayer({
      data: heatPoints, // GeoJSON, a URL (GeoJSON / GPX / KML) or a MapTiler dataset UUID
      style: { color: maptilersdk.ColorRampCollection.TURBO, property: 'intensity', radius: 26, opacity: 0.75 },
    });

    const area = new maptilersdk.PolygonLayer({
      data: zone,
      style: { color: '#0084FF', opacity: 0.35, outline: { color: '#0084FF', width: 2 } },
    });

    const line = new maptilersdk.LineLayer({
      data: route,
      style: { color: '#00D2FF', width: 4, outline: { color: '#0b1118', width: 1 } },
    });

    for (const layer of [heatmap, area, line]) map.addLayer(layer, labelsId);
    line.on('click', (e) => console.log('Route clicked at', e.lngLat));
  </script>
</body>
</html>
```

---

- **Points:** `new maptilersdk.PointLayer({ data, style: { color: '#0084FF', radius: 8 }, collisionBehaviour: 'cluster' })`. With `mode: 'markers'` the map draws marker images, which suits large datasets better than one `Marker` per point.
- **Later changes:** `line.setStyle({ dash: 'dotted' })`, `heatmap.setData(newData)`, `area.setVisible(false)`; remove with `map.removeLayer(line.id)`.
- **SDK 5.0:** use `maptilersdk.helpers.addHeatmap(map, { … })` and the other helpers, or raw `map.addSource()` + `map.addLayer()`.
