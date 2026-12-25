# Recipe: Route with Elevation Profile (`routing.directionsPost` + `elevation.fromLineString`)

> Plan a bicycle route, add ground elevation to every route vertex with `maptilersdk.elevation.fromLineString()`, and draw a lightweight SVG elevation chart with total ascent / descent. For a full interactive chart control, see the `@maptiler/elevation-profile-control` module.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Route Elevation Profile</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .profile { position: absolute; left: 14px; right: 14px; bottom: 28px; z-index: 10; background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 10px 14px; border-radius: 8px; font-size: 13px; }
    .profile svg { display: block; width: 100%; height: 120px; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="profile"><div id="stats">Computing route and elevation…</div><svg id="chart" viewBox="0 0 1000 120" preserveAspectRatio="none"></svg></div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const locations = [{ lon: 7.7491, lat: 46.0207 }, { lon: 7.6971, lat: 45.9763 }]; // Zermatt -> Furi / Schwarzsee area

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.OUTDOOR,
      center: [7.73, 46.0], // [lng, lat]
      zoom: 12,
      terrain: true,
      navigationControl: 'top-right',
    });

    const statsEl = document.getElementById('stats');
    const chart = document.getElementById('chart');

    async function run() {
      try {
        const result = await maptilersdk.routing.directionsPost({
          profile: 'bicycle',
          profileOptions: { type: 'mountain' },
          locations,
          response: { units: 'km' },
        });
        const line = { type: 'LineString', coordinates: result.route.legs.flatMap((leg) => leg.geometry) };

        // Adds a 3rd value (meters) to every [lng, lat]; returns a LineString geometry
        const line3d = await maptilersdk.elevation.fromLineString(line);
        const elev = line3d.coordinates.map((c) => c[2]);

        map.addSource('route', { type: 'geojson', data: { type: 'Feature', properties: {}, geometry: line } });
        map.addLayer({ id: 'route-line', type: 'line', source: 'route', layout: { 'line-join': 'round', 'line-cap': 'round' }, paint: { 'line-color': '#0084FF', 'line-width': 5 } });

        let ascent = 0, descent = 0;
        for (let i = 1; i < elev.length; i++) {
          const d = elev[i] - elev[i - 1];
          if (d > 0) ascent += d; else descent -= d;
        }
        const min = Math.min(...elev), max = Math.max(...elev);
        const pts = elev.map((e, i) => `${(i / (elev.length - 1)) * 1000},${115 - ((e - min) / Math.max(1, max - min)) * 105}`).join(' ');
        chart.innerHTML = `<polygon points="0,120 ${pts} 1000,120" fill="rgba(0,132,255,0.35)"/><polyline points="${pts}" fill="none" stroke="#00D2FF" stroke-width="2" vector-effect="non-scaling-stroke"/>`;

        const { totalLength, totalTime } = result.route.summary;
        statsEl.textContent = `${totalLength.toFixed(1)} km · ${Math.round(totalTime / 60)} min · ↑ ${Math.round(ascent)} m · ↓ ${Math.round(descent)} m · ${Math.round(min)}–${Math.round(max)} m`;

        const lngs = line.coordinates.map((c) => c[0]);
        const lats = line.coordinates.map((c) => c[1]);
        map.fitBounds([[Math.min(...lngs), Math.min(...lats)], [Math.max(...lngs), Math.max(...lats)]], { padding: { top: 40, left: 40, right: 40, bottom: 200 } });
      } catch (err) {
        statsEl.textContent = `Route or elevation failed: ${err.message}. Check your API key.`;
      }
    }

    map.onReadyAsync().then(run);
  </script>
</body>
</html>
```

- `elevation.at([lng, lat])`, `elevation.batch(positions)`, `elevation.fromLineString(geometry)` and `fromMultiLineString(geometry)` take GeoJSON geometries (not Features) and return `[lng, lat, meters]`. `at` and `batch` call the Elevation API (1 request per position); in browsers, `fromLineString` and `fromMultiLineString` read terrain tiles instead, so the cost is per tile, not per position.
- See [elevation-profile-lookup.md](elevation-profile-lookup.md), [../references/cloud-api-elevation.md](../references/cloud-api-elevation.md), [../references/sdk-js-module-elevation-profile.md](../references/sdk-js-module-elevation-profile.md).
