# Recipe: Two-Level Custom HTML Markers & Popups

> Render animated pulsing HTML markers safely using a two-level DOM wrapper (`.marker-anchor` root + `.pulse-dot` child) so CSS `@keyframes` `transform` animations never override SDK `translate3d` positioning and snap markers to `(0, 0)`.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Custom Animated HTML Markers</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }

    /* Root container managed by SDK inline transform: NEVER apply CSS transform animations here */
    .marker-anchor {
      width: 22px;
      height: 22px;
      cursor: pointer;
    }

    /* Child container safely animates transform/scale without breaking coordinate placement */
    .pulse-dot {
      width: 100%;
      height: 100%;
      border-radius: 50%;
      background: #0084FF;
      border: 3px solid #ffffff;
      box-sizing: border-box;
      animation: marker-pulse 1.8s ease-out infinite;
    }

    @keyframes marker-pulse {
      0% { transform: scale(0.9); box-shadow: 0 0 0 0 rgba(0, 132, 255, 0.7); }
      70% { transform: scale(1.15); box-shadow: 0 0 0 14px rgba(0, 132, 255, 0); }
      100% { transform: scale(0.9); box-shadow: 0 0 0 0 rgba(0, 132, 255, 0); }
    }
  </style>
</head>
<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const HUBS = [
      { name: 'Zurich HQ', lngLat: [8.5417, 47.3769], status: 'Operational · 12ms' },
      { name: 'London Office', lngLat: [-0.1276, 51.5072], status: 'Operational · 18ms' },
      { name: 'Prague Engineering', lngLat: [14.4178, 50.1167], status: 'Operational · 9ms' },
    ];

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.DATAVIZ.DARK,
      center: [7.0, 49.5],
      zoom: 5,
      navigationControl: 'top-right',
    });

    for (const hub of HUBS) {
      const rootEl = document.createElement('div');
      rootEl.className = 'marker-anchor';

      const dotEl = document.createElement('div');
      dotEl.className = 'pulse-dot';
      rootEl.appendChild(dotEl);

      const popup = new maptilersdk.Popup({ offset: 16 }).setHTML(
        `<strong>${hub.name}</strong><br/><span>${hub.status}</span>`
      );

      const marker = new maptilersdk.Marker({ element: rootEl })
        .setLngLat(hub.lngLat)
        .setPopup(popup);
      map.addMarker(marker); // SDK v5: add through the map (marker.addTo(map) is deprecated)
    }
  </script>
</body>
</html>
```
