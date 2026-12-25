# Recipe: Multi-Stop Routes, Pass-Through Points & Avoid Zones (`waypoint`, `avoidLocations`, draggable markers)

> Route through several stops in order, add a pass-through point (`waypoint: false`) that shapes the route without splitting it into a new leg, avoid tolls / highways / ferries, and block a no-go area with `avoidLocations`. Drag any stop to re-route. These options need `directionsPost` (not `directionsGet`).

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Multi-Stop Routing</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .panel { position: absolute; top: 14px; left: 14px; z-index: 10; width: 290px; background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 12px; border-radius: 8px; font-size: 13px; }
    .panel label { display: block; margin: 2px 0; }
    .panel ol { margin: 8px 0 0; padding-left: 18px; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="panel">
    <label><input type="checkbox" id="tolls" checked /> Avoid tolls</label>
    <label><input type="checkbox" id="highway" /> Avoid highways</label>
    <label><input type="checkbox" id="ferry" checked /> Avoid ferries</label>
    <label><input type="checkbox" id="zone" checked /> Avoid the red zone</label>
    <div id="summary">Computing route…</div>
  </div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    // Ordered stops: { lon, lat, name, waypoint }. waypoint: false = pass-through (no new leg)
    const stops = [
      { lon: 14.4213, lat: 50.0875, name: 'Depot (Prague)', waypoint: true },
      { lon: 14.2700, lat: 50.1000, name: 'Via Kladno road', waypoint: false },
      { lon: 14.1031, lat: 50.1473, name: 'Kladno', waypoint: true },
      { lon: 14.4748, lat: 50.3521, name: 'Mělník', waypoint: true },
    ];
    // No-go zone as a GeoJSON MultiPolygon ([lng, lat] rings, closed). The outlines may total 10 km at most
    const avoidZone = {
      type: 'MultiPolygon',
      coordinates: [[[[14.304, 50.304], [14.328, 50.304], [14.328, 50.318], [14.304, 50.318], [14.304, 50.304]]]],
    };

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [14.29, 50.22], // [lng, lat]
      zoom: 9.7,
      navigationControl: 'top-right',
    });

    const summaryEl = document.getElementById('summary');
    const checked = (id) => document.getElementById(id).checked;

    function setData(id, data, layer) {
      if (map.getSource(id)) return map.getSource(id).setData(data);
      map.addSource(id, { type: 'geojson', data });
      map.addLayer({ id: `${id}-layer`, source: id, ...layer });
    }

    async function route() {
      summaryEl.textContent = 'Computing route…';
      try {
        const result = await maptilersdk.routing.directionsPost({
          profile: 'car',
          profileOptions: { mode: 'balanced', avoidances: { tolls: checked('tolls'), highway: checked('highway'), ferry: checked('ferry') } },
          locations: stops.map(({ lon, lat, waypoint }) => ({ lon, lat, waypoint })),
          ...(checked('zone') ? { avoidLocations: avoidZone } : {}),
          response: { units: 'km', language: 'en', additionalData: { detailLevel: 'instructions' } },
        });
        const coordinates = result.route.legs.flatMap((leg) => leg.geometry);
        setData('route', { type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates } },
          { type: 'line', layout: { 'line-join': 'round', 'line-cap': 'round' }, paint: { 'line-color': '#0084FF', 'line-width': 6 } });
        const stopNames = stops.filter((s) => s.waypoint).map((s) => s.name);
        const legs = result.route.legs.map((leg, i) =>
          `<li>${stopNames[i]} → ${stopNames[i + 1]}: ${leg.summary.totalLength.toFixed(1)} km, ${Math.round(leg.summary.totalTime / 60)} min</li>`).join('');
        const { totalLength, totalTime } = result.route.summary;
        summaryEl.innerHTML = `<strong>${totalLength.toFixed(1)} km · ${Math.round(totalTime / 60)} min</strong><ol>${legs}</ol>`;
      } catch (err) {
        summaryEl.textContent = `Routing failed: ${err.message}`;
      }
    }

    function init() {
      setData('avoid-zone', { type: 'Feature', properties: {}, geometry: avoidZone },
        { type: 'fill', paint: { 'fill-color': '#ef4444', 'fill-opacity': 0.25 } });
      stops.forEach((stop, i) => {
        const marker = new maptilersdk.Marker({
          draggable: true,
          shape: stop.waypoint ? 'circle' : 'square',
          size: stop.waypoint ? 'm' : 's',
          content: stop.waypoint ? String(stops.slice(0, i + 1).filter((s) => s.waypoint).length) : '',
        }).setLngLat([stop.lon, stop.lat]);
        marker.on('dragend', () => {
          const { lng, lat } = marker.getLngLat();
          Object.assign(stops[i], { lon: lng, lat });
          route();
        });
        map.addMarker(marker);
      });
      route();
    }

    map.onReadyAsync().then(init);
    document.querySelector('.panel').addEventListener('change', route);
  </script>
</body>
</html>
```

- Legs split only at `waypoint: true` locations (default), so `result.route.legs.length` = number of real stops − 1.
- `avoidLocations` accepts a GeoJSON `MultiPoint` (avoid points) or `MultiPolygon` (avoid areas, no holes; a plain `Polygon` is rejected). The outlines of all areas together may be **10 km long at most** (error 400 `MT_AVOID_LOCATIONS`), so use small zones on the roads to avoid. It is a `directionsPost`-only option, like per-location `heading` / `waypoint`.
- The API computes the route for the stop order you give; it does not reorder stops.
- See [routing-directions.md](routing-directions.md) and [../references/cloud-api-routing.md](../references/cloud-api-routing.md).
