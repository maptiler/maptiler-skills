# Recipe: Interactive Polygon Digitizing (`mapbox-gl-draw` + Cursor Fix)

> Draw and export GeoJSON polygons interactively using `@mapbox/mapbox-gl-draw` (`v1.4.2`) with the required `.maplibregl-canvas` cursor and `.mapboxgl-ctrl { pointer-events: auto; }` compatibility CSS overrides.

---

## Standalone HTML + UMD Bundle

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Interactive Polygon Drawing</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <link href="https://cdn.jsdelivr.net/npm/@mapbox/mapbox-gl-draw@1.4.2/dist/mapbox-gl-draw.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }

    /* Required compatibility rules so MapboxDraw buttons receive clicks & cursors inside MapTiler/MapLibre */
    .mapboxgl-ctrl, .mapboxgl-ctrl-group, .mapbox-gl-draw_ctrl-draw-btn { pointer-events: auto !important; }
    .maplibregl-canvas.mouse-add { cursor: crosshair !important; }
    .maplibregl-canvas.mouse-drag { cursor: grabbing !important; }

    .summary-box {
      position: absolute; bottom: 16px; left: 16px; z-index: 10;
      background: rgba(15, 23, 42, 0.92); color: #f8fafc;
      padding: 10px 14px; border-radius: 8px; font-size: 13px;
    }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="summary-box" id="summary">Select the polygon tool on the top-left to draw a zone.</div>

  <script src="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.umd.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/@mapbox/mapbox-gl-draw@1.4.2/dist/mapbox-gl-draw.js"></script>
  <script>
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [4.9041, 52.3676], // [lng, lat] — Amsterdam
      zoom: 13,
      navigationControl: 'top-right',
    });

    const draw = new MapboxDraw({
      displayControlsDefault: false,
      controls: { polygon: true, trash: true },
    });
    map.addControl(draw, 'top-left');

    document.querySelectorAll('.mapboxgl-ctrl-group.mapboxgl-ctrl').forEach((el) => {
      el.classList.add('maplibregl-ctrl', 'maplibregl-ctrl-group');
    });

    const updateCount = () => {
      const data = draw.getAll();
      document.getElementById('summary').textContent = `Digitized polygons: ${data.features.length}`;
    };

    map.on('draw.create', updateCount);
    map.on('draw.update', updateCount);
    map.on('draw.delete', updateCount);
  </script>
</body>
</html>
```
