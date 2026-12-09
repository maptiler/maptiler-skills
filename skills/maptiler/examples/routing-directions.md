# Recipe: Routing & Turn-by-Turn Directions (`maptilersdk.routing.directionsPost`)

> Compute a route with the MapTiler Routing API through the SDK v5 `routing` module, draw it as a line layer, fit the camera, show travel time and distance, and list turn-by-turn instructions. Click the map to move the destination. Profiles: `car`, `truck`, `bicycle`, `pedestrian`.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Routing & Directions</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .route-panel {
      position: absolute; top: 14px; left: 14px; z-index: 10; max-width: 320px; max-height: 60vh; overflow: auto;
      background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 12px 14px; border-radius: 8px; font-size: 13px;
    }
    .route-panel ol { margin: 8px 0 0; padding-left: 18px; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="route-panel" id="panel">Computing route… Click the map to move the destination.</div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    // Routing locations are { lon, lat } objects (not [lng, lat] arrays)
    const start = { lon: 14.4213, lat: 50.0875 }; // Old Town Square, Prague
    let end = { lon: 14.4005, lat: 50.0909 };     // Prague Castle

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [14.411, 50.088], // [lng, lat]
      zoom: 14,
      navigationControl: 'top-right',
    });

    const panel = document.getElementById('panel');
    map.addMarker(new maptilersdk.Marker({ innerColor: '#00D2FF' }).setLngLat([start.lon, start.lat]));
    let endMarker = new maptilersdk.Marker({ innerColor: '#0084FF' }).setLngLat([end.lon, end.lat]);
    map.addMarker(endMarker);

    async function drawRoute() {
      try {
        const result = await maptilersdk.routing.directionsPost({
          profile: 'pedestrian',
          locations: [start, end],
          response: { units: 'km', language: 'en', additionalData: { detailLevel: 'instructions' } },
        });

        // Leg geometry is already decoded to [lng, lat] positions
        const coordinates = result.route.legs.flatMap((leg) => leg.geometry);
        const data = { type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates } };

        if (map.getSource('route')) {
          map.getSource('route').setData(data);
        } else {
          map.addSource('route', { type: 'geojson', data });
          map.addLayer({
            id: 'route-line', type: 'line', source: 'route',
            layout: { 'line-join': 'round', 'line-cap': 'round' },
            paint: { 'line-color': '#0084FF', 'line-width': 6, 'line-opacity': 0.85 },
          });
        }

        const lngs = coordinates.map((c) => c[0]);
        const lats = coordinates.map((c) => c[1]);
        map.fitBounds([[Math.min(...lngs), Math.min(...lats)], [Math.max(...lngs), Math.max(...lats)]], { padding: 60 });

        const { totalTime, totalLength } = result.route.summary; // seconds, chosen units
        const steps = result.route.legs.flatMap((leg) => leg.steps ?? []);
        panel.innerHTML = `<strong>${totalLength.toFixed(2)} km · ${Math.round(totalTime / 60)} min walk</strong>
          <ol>${steps.map((s) => `<li>${s.maneuver?.instruction ?? ''}</li>`).join('')}</ol>`;
      } catch (err) {
        panel.textContent = `Routing failed: ${err.message}. Check your API key.`;
      }
    }

    if (map.isStyleLoaded()) drawRoute(); else map.once('load', drawRoute);

    map.on('click', (e) => {
      end = { lon: e.lngLat.lng, lat: e.lngLat.lat };
      map.removeMarker(endMarker.id);
      endMarker = new maptilersdk.Marker({ innerColor: '#0084FF' }).setLngLat([end.lon, end.lat]);
      map.addMarker(endMarker);
      drawRoute();
    });
  </script>
</body>
</html>
```

---

## npm / Bundler

```js
import * as maptilersdk from '@maptiler/sdk';

const result = await maptilersdk.routing.directionsPost({
  profile: 'truck',
  profileOptions: { height: 4, weight: 18, avoidances: { tolls: true } },
  locations: [{ lon: 14.4213, lat: 50.0875 }, { lon: 16.6068, lat: 49.1951 }], // Prague -> Brno
  departureTime: '2026-12-01T08:00',
  response: { units: 'km', alternates: 2, additionalData: { detailLevel: 'steps' } },
});
// result.route.summary.{totalTime,totalLength,bbox}; result.route.legs[i].{geometry,steps}; result.alternates
```

- `directionsPost` supports every option; `directionsGet` drops per-location `heading` / `waypoint` and `avoidLocations`.
- The SDK adds session-based billing (`mtsid`) by default; pass `{ session: false }` as the second argument to opt out.
- Without the SDK (Client JS): `maptilerClient.routing.directionsPost(...)`. Raw REST: `POST https://api.maptiler.com/routing/v1/directions?key=YOUR_MAPTILER_API_KEY`. See [../references/cloud-api-routing.md](../references/cloud-api-routing.md) and [../references/client-js.md](../references/client-js.md).
