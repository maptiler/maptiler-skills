# Recipe: Geocoding Autocomplete Control & Reverse Search

> Integrate the official `@maptiler/geocoding-control` (`v3.1.0`) UI bar and listen to `select` / map `click` events for forward and reverse geocoding.

---

## Standalone HTML + UMD Bundle

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Geocoding Autocomplete Control</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.0/maptiler-sdk.css" rel="stylesheet" />
  <link href="https://cdn.maptiler.com/maptiler-geocoding-control/v3.1.0/style.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .status-bar {
      position: absolute; bottom: 16px; left: 16px; z-index: 10;
      background: rgba(15, 23, 42, 0.9); color: #f8fafc;
      padding: 8px 12px; border-radius: 6px; font-size: 13px;
    }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="status-bar" id="status">Search a place above or click anywhere on the map.</div>

  <script src="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.0/maptiler-sdk.umd.min.js"></script>
  <script src="https://cdn.maptiler.com/maptiler-geocoding-control/v3.1.0/maptilersdk.umd.js"></script>
  <script>
    const API_KEY = 'YOUR_MAPTILER_API_KEY';
    maptilersdk.config.apiKey = API_KEY;

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [14.4178, 50.1167],
      zoom: 12,
      navigationControl: 'top-right',
    });

    // In bundlers: import { GeocodingControl } from '@maptiler/geocoding-control/maptilersdk';
    const gc = new maptilerGeocoder.GeocodingControl({
      apiKey: API_KEY,
      limit: 5,
      placeholder: 'Search address or landmark...',
    });
    map.addControl(gc, 'top-left');

    const statusEl = document.getElementById('status');

    gc.addEventListener('select', (e) => {
      const feature = e.detail?.feature ?? e.detail;
      if (feature?.center) {
        statusEl.textContent = `Selected: ${feature.place_name} [${feature.center.map((n) => n.toFixed(4)).join(', ')}]`;
      }
    });

    map.on('click', async (e) => {
      const lngLat = [e.lngLat.lng, e.lngLat.lat];
      const res = await maptilersdk.geocoding.reverse(lngLat, { limit: 1 });
      const label = res.features?.[0]?.place_name || `${lngLat[0].toFixed(4)}, ${lngLat[1].toFixed(4)}`;
      statusEl.textContent = `Reverse Geocode: ${label}`;
      new maptilersdk.Popup().setLngLat(lngLat).setHTML(`<strong>${label}</strong>`).addTo(map);
    });
  </script>
</body>
</html>
```
