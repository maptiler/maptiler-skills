# Recipe: Geocoding Autocomplete Control & Reverse Search

> Integrate the official `@maptiler/geocoding-control` (`v4.1.0`) UI bar using `<script type="importmap">` + `maptilersdk.cdn.mjs` and listen to selection / map click events for forward and reverse geocoding.

---

## Standalone HTML + Browser Import Map (`v5.0.0` + `v4.1.0`)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Geocoding Autocomplete Control</title>
  <script type="importmap">
    {
      "imports": {
        "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs"
      }
    }
  </script>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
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

  <script type="module">
    import * as maptilersdk from '@maptiler/sdk';
    // In bundlers: import { GeocodingControl } from '@maptiler/geocoding-control/maptilersdk';
    import { GeocodingControl } from 'https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.cdn.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [14.4178, 50.1167],
      zoom: 12,
      navigationControl: 'top-right',
    });

    const gc = new GeocodingControl({
      limit: 5,
      placeholder: 'Search address or landmark...',
    });
    map.addControl(gc, 'top-left');

    const statusEl = document.getElementById('status');

    // GeocodingControl implements MapLibre Evented (.on), NOT DOM addEventListener
    gc.on('select', (e) => {
      const feature = e.feature;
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
