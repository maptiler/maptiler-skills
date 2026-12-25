# Recipe: 60 FPS Hover Feature-State & Two-Layer Polygon Composite

> Highlight polygons at 60 FPS on hover without regenerating vector buffers by setting `generateId: true` and pairing a `fill` interior layer with a `line` border layer (`map.setFeatureState`).

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Feature-State Hover Highlight</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .info-card {
      position: absolute; top: 14px; left: 14px; z-index: 10;
      background: rgba(15, 23, 42, 0.92); color: #f8fafc;
      padding: 10px 14px; border-radius: 8px; font-size: 13px;
    }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="info-card" id="card">Hover over a district polygon</div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const DISTRICTS = {
      type: 'FeatureCollection',
      features: [
        {
          type: 'Feature',
          properties: { name: 'Zone Alpha', value: 84 },
          geometry: { type: 'Polygon', coordinates: [[[14.40, 50.09], [14.43, 50.09], [14.43, 50.11], [14.40, 50.11], [14.40, 50.09]]] },
        },
        {
          type: 'Feature',
          properties: { name: 'Zone Beta', value: 62 },
          geometry: { type: 'Polygon', coordinates: [[[14.43, 50.09], [14.46, 50.09], [14.46, 50.11], [14.43, 50.11], [14.43, 50.09]]] },
        },
      ],
    };

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [14.43, 50.10],
      zoom: 12.5,
      navigationControl: 'top-right',
    });

    const addHoverPolygons = () => {
      if (map.getSource('districts')) return;

      map.addSource('districts', {
        type: 'geojson',
        data: DISTRICTS,
        generateId: true, // Mandatory when features lack top-level numeric id
      });

      // Insert below the labels: first label layer above all other map layers (works in every MapTiler style)
      const { layers } = map.getStyle();
      const labelsId = layers[layers.findLastIndex((l) => l.type !== 'symbol') + 1]?.id;

      map.addLayer({
        id: 'districts-fill',
        type: 'fill',
        source: 'districts',
        paint: {
          'fill-color': '#0084FF',
          'fill-opacity': ['case', ['boolean', ['feature-state', 'hover'], false], 0.65, 0.25],
        },
      }, labelsId);

      // Companion line layer for crisp variable-width borders
      map.addLayer({
        id: 'districts-outline',
        type: 'line',
        source: 'districts',
        paint: {
          'line-color': ['case', ['boolean', ['feature-state', 'hover'], false], '#00D2FF', '#1d4ed8'],
          'line-width': ['case', ['boolean', ['feature-state', 'hover'], false], 3, 1.5],
        },
      }, labelsId);

      let hoveredId = null;
      const card = document.getElementById('card');

      map.on('mousemove', 'districts-fill', (e) => {
        if (!e.features.length) return;
        if (hoveredId !== null) {
          map.setFeatureState({ source: 'districts', id: hoveredId }, { hover: false });
        }
        hoveredId = e.features[0].id;
        map.setFeatureState({ source: 'districts', id: hoveredId }, { hover: true });
        card.textContent = `${e.features[0].properties.name} — Score: ${e.features[0].properties.value}`;
        map.getCanvas().style.cursor = 'pointer';
      });

      map.on('mouseleave', 'districts-fill', () => {
        if (hoveredId !== null) {
          map.setFeatureState({ source: 'districts', id: hoveredId }, { hover: false });
        }
        hoveredId = null;
        card.textContent = 'Hover over a district polygon';
        map.getCanvas().style.cursor = '';
      });
    };

    map.onReadyAsync().then(addHoverPolygons);
  </script>
</body>
</html>
```
