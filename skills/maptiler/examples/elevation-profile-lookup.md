# Recipe: Elevation Lookup (`elevation.at` & `fromLineString`)

> Query ground elevation (in meters) for any `[lng, lat]` point click or route polyline using `@maptiler/sdk` built-in `elevation` service.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Elevation Lookup</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .elev-badge {
      position: absolute; top: 14px; left: 14px; z-index: 10;
      background: rgba(15, 23, 42, 0.92); color: #f8fafc;
      padding: 10px 14px; border-radius: 8px; font-size: 13px;
    }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="elev-badge" id="output">Click anywhere in the Alps to query DEM elevation.</div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.OUTDOOR,
      center: [7.6586, 46.0207], // Zermatt / Swiss Alps
      zoom: 12,
      terrain: true,
      terrainExaggeration: 1.4,
      pitch: 55,
      navigationControl: 'top-right',
    });

    const outEl = document.getElementById('output');

    map.on('click', async (e) => {
      const lngLat = [e.lngLat.lng, e.lngLat.lat];
      const result = await maptilersdk.elevation.at(lngLat);
      // Result is [lng, lat, elevationMeters]
      const ele = Math.round(result[2]);
      outEl.textContent = `Coordinates: ${lngLat[0].toFixed(4)}, ${lngLat[1].toFixed(4)} · Elevation: ${ele} m`;

      new maptilersdk.Popup()
        .setLngLat(lngLat)
        .setHTML(`<strong>Elevation: ${ele} m</strong>`)
        .addTo(map);
    });
  </script>
</body>
</html>
```
