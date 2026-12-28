# Recipe: Coordinate Systems — Search & Transform (`maptilersdk.coordinates`)

> Search 10,000+ CRS definitions (epsg.io) and transform coordinates between systems, e.g. WGS84 (EPSG:4326) map clicks to national grids like Lambert-93 (EPSG:9793) or S-JTSK (EPSG:5514). Up to 50 points per `transform` call; both CRS default to EPSG:4326.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Coordinate Transform</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .crs { position: absolute; top: 14px; left: 14px; z-index: 10; background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 10px 14px; border-radius: 8px; font-size: 13px; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="crs" id="out">Click the map to convert WGS84 → EPSG:5514 (S-JTSK / Krovak East North).</div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const TARGET = 5514;
    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [15.47, 49.8], // [lng, lat]
      zoom: 6.5,
      navigationControl: 'top-right',
    });
    const out = document.getElementById('out');

    map.on('click', async (e) => {
      try {
        // Input is [x, y] = [lng, lat] for EPSG:4326; output results[i] = { x, y, z? }
        const { results } = await maptilersdk.coordinates.transform([e.lngLat.lng, e.lngLat.lat], { sourceCrs: 4326, targetCrs: TARGET });
        const { x, y } = results[0];
        out.textContent = `WGS84 ${e.lngLat.lng.toFixed(5)}, ${e.lngLat.lat.toFixed(5)} → EPSG:${TARGET} X ${x.toFixed(2)}, Y ${y.toFixed(2)}`;
      } catch (err) {
        out.textContent = `Transform failed: ${err.message}`;
      }
    });

    // Free-text CRS search (name, country, or "code:XXXX")
    maptilersdk.coordinates.search('code:5514', { transformations: true })
      .then((r) => console.log('CRS:', r.results?.[0]?.name))
      .catch(() => {});
  </script>
</body>
</html>
```

- Batch: pass up to 50 `[x, y]` pairs in one call; split larger sets.
- REST: `GET https://api.maptiler.com/coordinates/transform/{x},{y}.json?s_srs=4326&t_srs=5514&key=YOUR_MAPTILER_API_KEY`.
- See [../references/cloud-api-coordinates.md](../references/cloud-api-coordinates.md), [../references/client-js.md](../references/client-js.md) and the coordinates guides in [../references/INDEX.md](../references/INDEX.md).
