# Recipe: Routing Profiles & Alternative Routes (`profile`, `profileOptions`, `response.alternates`)

> Switch between `car`, `bicycle`, `pedestrian` and `truck` routing, request up to 3 alternative routes, draw them all, and let the user pick one from a list. Each profile has its own typed `profileOptions` (car `mode`, bicycle `type`, pedestrian `walkingSpeed`, truck dimensions).

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Routing Profiles & Alternatives</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .panel { position: absolute; top: 14px; left: 14px; z-index: 10; width: 280px; background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 12px; border-radius: 8px; font-size: 13px; }
    .panel button { margin: 0 4px 6px 0; }
    .panel button.active { background: #0084FF; color: #fff; }
    .route { padding: 6px 8px; margin-top: 4px; border-radius: 6px; cursor: pointer; background: rgba(255, 255, 255, 0.06); }
    .route.selected { outline: 2px solid #00D2FF; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="panel">
    <div id="profiles">
      <button data-profile="car" class="active">Car</button><button data-profile="bicycle">Bike</button>
      <button data-profile="pedestrian">Walk</button><button data-profile="truck">Truck</button>
    </div>
    <div id="routes">Computing routes…</div>
  </div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    // Locations are { lon, lat } objects
    const locations = [{ lon: 14.4213, lat: 50.0875 }, { lon: 14.5136, lat: 50.0458 }]; // Old Town -> Chodov, Prague
    const PROFILE_OPTIONS = {
      car: { mode: 'fastest', avoidances: { tolls: true } },   // mode: fastest | shortest | balanced
      bicycle: { type: 'city' },                               // type: road | gravel | mountain | city
      pedestrian: { walkingSpeed: 5 },                         // km/h
      truck: { height: 4, weight: 18, length: 12, avoidances: { highway: false } },
    };

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [14.46, 50.067], // [lng, lat]
      zoom: 12,
      navigationControl: 'top-right',
    });

    let profile = 'car';
    let routes = [];
    let selected = 0;
    const listEl = document.getElementById('routes');

    function render() {
      const features = routes.map((r, i) => ({
        type: 'Feature',
        properties: { selected: i === selected },
        geometry: { type: 'LineString', coordinates: r.legs.flatMap((leg) => leg.geometry) }, // decoded [lng, lat]
      }));
      const data = { type: 'FeatureCollection', features };
      if (map.getSource('routes')) {
        map.getSource('routes').setData(data);
      } else {
        map.addSource('routes', { type: 'geojson', data });
        map.addLayer({
          id: 'routes-line', type: 'line', source: 'routes',
          layout: { 'line-join': 'round', 'line-cap': 'round', 'line-sort-key': ['case', ['get', 'selected'], 1, 0] },
          paint: {
            'line-color': ['case', ['get', 'selected'], '#0084FF', '#94a3b8'],
            'line-width': ['case', ['get', 'selected'], 7, 5],
            'line-opacity': ['case', ['get', 'selected'], 0.95, 0.7],
          },
        });
      }
      listEl.innerHTML = routes.map((r, i) => {
        const { totalTime, totalLength, toll, highway, ferry } = r.summary;
        const flags = [toll && 'toll', highway && 'highway', ferry && 'ferry'].filter(Boolean).join(', ');
        return `<div class="route ${i === selected ? 'selected' : ''}" data-i="${i}">
          <strong>${i === 0 ? 'Best' : 'Alternative ' + i}</strong>: ${totalLength.toFixed(1)} km · ${Math.round(totalTime / 60)} min${flags ? ' · ' + flags : ''}</div>`;
      }).join('');
    }

    async function compute() {
      listEl.textContent = 'Computing routes…';
      try {
        const result = await maptilersdk.routing.directionsPost({
          profile,
          profileOptions: PROFILE_OPTIONS[profile],
          locations,
          response: { units: 'km', language: 'en', alternates: 2 }, // up to 3 alternates
        });
        routes = [result.route, ...(result.alternates ?? [])];
        selected = 0;
        render();
        const [w, s, e, n] = result.route.summary.bbox; // [west, south, east, north]
        map.fitBounds([[w, s], [e, n]], { padding: { top: 60, bottom: 60, left: 320, right: 60 } });
      } catch (err) {
        listEl.textContent = `Routing failed: ${err.message}. Check your API key.`;
      }
    }

    if (map.isStyleLoaded()) compute(); else map.once('load', compute);

    document.getElementById('profiles').addEventListener('click', (e) => {
      const p = e.target.dataset?.profile;
      if (!p) return;
      profile = p;
      document.querySelectorAll('#profiles button').forEach((b) => b.classList.toggle('active', b === e.target));
      compute();
    });
    listEl.addEventListener('click', (e) => {
      const el = e.target.closest('.route');
      if (!el) return;
      selected = Number(el.dataset.i);
      render();
    });
  </script>
</body>
</html>
```

- `bicycle` and `pedestrian` have no `avoidances`; only `car` and `truck` do (`tolls`, `ferry`, `highway`; singular keys).
- `departureTime` (local ISO, e.g. `'2026-12-01T08:00'`) or `arrivalTime`, never both.
- See [routing-directions.md](routing-directions.md), [../references/cloud-api-routing.md](../references/cloud-api-routing.md), [../references/client-js.md](../references/client-js.md).
