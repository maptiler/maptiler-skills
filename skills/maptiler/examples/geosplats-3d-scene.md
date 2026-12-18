# Recipe: GeoSplats 3D Gaussian Splatting (`@maptiler/geosplats`)

> Render high-performance 3D Gaussian Splat models georeferenced in WebGPU with mandatory `navigator.gpu` capability detection and an unsupported-browser fallback banner.

---

## Standalone HTML + Native ESM (`v1.2.1`)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler GeoSplats — WebGPU 3D Scene</title>
  <link rel="stylesheet" href="https://cdn.maptiler.com/maptiler-geosplats/v1.2.1/maptiler-geosplats.css" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    #webGpuError {
      position: absolute; top: 20px; left: 50%; transform: translateX(-50%);
      background: rgba(220, 38, 38, 0.94); color: #ffffff;
      padding: 12px 20px; border-radius: 8px; z-index: 9999; font-weight: 500;
    }
    .hidden { display: none; }
  </style>
</head>
<body>
  <div id="webGpuError" class="hidden"></div>
  <div id="map"></div>

  <script type="module">
    import { Map, SplatModel, config } from 'https://cdn.maptiler.com/maptiler-geosplats/v1.2.1/maptiler-geosplats.mjs';

    if (!navigator.gpu) {
      const errorOverlay = document.getElementById('webGpuError');
      errorOverlay.textContent = 'WebGPU is not supported in this browser. Use a WebGPU-capable browser (Chrome/Edge) to render 3D GeoSplats.';
      errorOverlay.classList.remove('hidden');
    }

    config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new Map({
      apiKey: config.apiKey,
      container: 'map',
      center: [7.8604, 46.6865], // [lng, lat]
      zoom: 16,
    });

    map.on('load', () => {
      const splatModel = new SplatModel({
        model: 'YOUR_MAPTILER_SPLAT_MODEL_ID',
      });
      map.addSplatModel(splatModel);
    });
  </script>
</body>
</html>
```
