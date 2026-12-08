# Recipe: Camera Flight (`flyTo` & `fitBounds`)

> Smoothly animate camera transitions between `[lng, lat]` destinations using `map.flyTo()` and fit geographic bounding boxes with asymmetric UI padding via `map.fitBounds()`.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Camera FlyTo & FitBounds</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .controls {
      position: absolute; top: 14px; left: 14px; z-index: 10;
      display: flex; flex-direction: column; gap: 6px;
      background: rgba(15, 23, 42, 0.92); padding: 10px; border-radius: 8px; width: 200px;
    }
    .controls button {
      background: #1e293b; color: #f8fafc; border: 1px solid #334155;
      padding: 8px; border-radius: 6px; cursor: pointer; text-align: left;
    }
    .controls button:hover { background: #0084FF; border-color: #0084FF; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="controls" id="waypoints">
    <button data-target="zurich">Fly to Zurich (60° pitch)</button>
    <button data-target="prague">Fly to Prague (45° pitch)</button>
    <button data-target="london">Fly to London</button>
    <button data-target="bounds">Fit All Corridor</button>
  </div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const POINTS = {
      zurich: { center: [8.5417, 47.3769], zoom: 14, pitch: 60, bearing: 20 },
      prague: { center: [14.4178, 50.1167], zoom: 14, pitch: 45, bearing: -15 },
      london: { center: [-0.1276, 51.5072], zoom: 13.5, pitch: 50, bearing: 10 },
    };

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: POINTS.zurich.center,
      zoom: 12,
      navigationControl: 'top-right',
    });

    document.getElementById('waypoints').addEventListener('click', (e) => {
      const target = e.target.closest('button')?.dataset.target;
      if (!target) return;
      if (target === 'bounds') {
        map.fitBounds([[-0.2, 47.2], [14.6, 51.6]], {
          padding: { top: 40, bottom: 40, left: 240, right: 40 },
          pitch: 0,
          bearing: 0,
          duration: 1500,
        });
      } else {
        map.flyTo({ ...POINTS[target], speed: 1.2, curve: 1.4, essential: true });
      }
    });
  </script>
</body>
</html>
```
