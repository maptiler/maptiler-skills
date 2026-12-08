# Recipe: Planet v4 Runtime Style Switcher

> Switch between MapTiler Planet v4 styles (`STREETS`, `OUTDOOR`, `SATELLITE`, `DATAVIZ.DARK`) at runtime while preserving custom overlays cleanly across `styledata` reloads. Zero legacy `v2` styles.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Planet v4 Style Switcher</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .style-panel {
      position: absolute; top: 12px; left: 12px; z-index: 10;
      display: flex; gap: 6px; padding: 8px;
      background: rgba(15, 23, 42, 0.9); border-radius: 8px;
    }
    .style-panel button {
      border: 1px solid #334155; background: #1e293b; color: #f8fafc;
      padding: 6px 10px; border-radius: 6px; cursor: pointer; font-size: 13px;
    }
    .style-panel button.active { background: #0084FF; border-color: #0084FF; font-weight: 600; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="style-panel" id="switcher">
    <button data-style="streets" class="active">Streets v4</button>
    <button data-style="outdoor">Outdoor v4</button>
    <button data-style="satellite">Satellite v4</button>
    <button data-style="datavizDark">Dataviz Dark v4</button>
  </div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const STYLES = {
      streets: maptilersdk.MapStyle.STREETS,
      outdoor: maptilersdk.MapStyle.OUTDOOR,
      satellite: maptilersdk.MapStyle.SATELLITE,
      datavizDark: maptilersdk.MapStyle.DATAVIZ.DARK,
    };

    const routeGeoJSON = {
      type: 'Feature',
      geometry: {
        type: 'LineString',
        coordinates: [[8.536, 47.376], [8.545, 47.372], [8.552, 47.366]],
      },
    };

    const map = new maptilersdk.Map({
      container: 'map',
      style: STYLES.streets,
      center: [8.5417, 47.3769], // [lng, lat] — Zurich
      zoom: 13,
      navigationControl: 'top-right',
    });

    const addCustomOverlay = () => {
      if (!map.getSource('zurich-route')) {
        map.addSource('zurich-route', { type: 'geojson', data: routeGeoJSON });
      }
      if (!map.getLayer('zurich-route-line')) {
        map.addLayer({
          id: 'zurich-route-line',
          type: 'line',
          source: 'zurich-route',
          paint: { 'line-color': '#00D2FF', 'line-width': 4 },
        });
      }
    };

    if (map.isStyleLoaded()) {
      addCustomOverlay();
    } else {
      map.once('load', addCustomOverlay);
    }

    document.getElementById('switcher').addEventListener('click', (event) => {
      const btn = event.target.closest('button[data-style]');
      if (!btn) return;
      document.querySelectorAll('#switcher button').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      map.once('styledata', addCustomOverlay);
      map.setStyle(STYLES[btn.dataset.style]);
    });
  </script>
</body>
</html>
```
