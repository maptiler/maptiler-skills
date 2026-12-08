# Recipe: 3D Terrain Elevation & Hillshade (`terrain: true`)

> Enable hardware-accelerated 3D DEM terrain and built-in toggle control using MapTiler SDK JS single-flag constructor options (`terrain`, `terrainExaggeration`, `terrainControl`).

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — 3D Terrain Elevation</title>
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

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.OUTDOOR,
      center: [7.7491, 45.9766], // [lng, lat] — Matterhorn / Zermatt
      zoom: 12.2,
      pitch: 68,
      bearing: 25,
      terrain: true,
      terrainExaggeration: 1.5,
      terrainControl: 'top-right',
      navigationControl: 'top-right',
      scaleControl: 'bottom-left',
      maxPitch: 85,
    });

    map.on('load', () => {
      map.easeTo({ bearing: 45, duration: 4000 });
    });
  </script>
</body>
</html>
```
