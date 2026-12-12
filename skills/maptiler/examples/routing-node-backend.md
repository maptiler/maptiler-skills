# Recipe: Server-Side Geocoding + Routing in Node.js (`@maptiler/client`)

> Backend / CLI pattern without a map: geocode two addresses, compute a route, and return a compact JSON summary with turn-by-turn steps. Uses `@maptiler/client` (the headless library the SDK re-exports). Keep the API key in an environment variable on the server.

---

## Node.js (ESM, Node 18+)

```bash
npm install @maptiler/client@^3.4.0
MAPTILER_API_KEY=YOUR_MAPTILER_API_KEY node route.mjs "Wenceslas Square, Prague" "Brno main station"
```

```js
// route.mjs
import { config, geocoding, routing, ServiceError } from '@maptiler/client';

config.apiKey = process.env.MAPTILER_API_KEY; // never hard-code or ship to browsers
// config.useEuEndpoints = true;             // EU data residency (paid plans)
// Node < 18 only: config.fetch = (await import('node-fetch')).default;

const [fromQuery, toQuery] = process.argv.slice(2);

async function geocodeOne(query) {
  const { features } = await geocoding.forward(query, { limit: 1, language: 'en' });
  if (!features.length) throw new Error(`No result for "${query}"`);
  const [lon, lat] = features[0].center; // [lng, lat]
  return { lon, lat, name: features[0].place_name };
}

const from = await geocodeOne(fromQuery);
const to = await geocodeOne(toQuery);

let result;
try {
  result = await routing.directionsPost({
    profile: 'car',
    profileOptions: { mode: 'fastest', avoidances: { tolls: false } },
    locations: [from, to].map(({ lon, lat }) => ({ lon, lat })),
    response: { units: 'km', language: 'en', additionalData: { detailLevel: 'instructions' } },
  }, { fetchExtras: { signal: AbortSignal.timeout(15000) } });
} catch (error) {
  if (error instanceof ServiceError) {
    const { code } = await error.res.json(); // e.g. "MT_PATH_NOT_FOUND"
    console.error(`Routing failed (${error.res.status} ${code}): ${error.message}`);
    process.exit(1);
  }
  throw error;
}

const { totalLength, totalTime, bbox } = result.route.summary;
const steps = result.route.legs.flatMap((leg) => leg.steps ?? [])
  .map((s) => ({ instruction: s.maneuver?.instruction, km: s.length, min: +(s.time / 60).toFixed(1) }));

console.log(JSON.stringify({
  from: from.name, to: to.name,
  distanceKm: +totalLength.toFixed(1), durationMin: Math.round(totalTime / 60), bbox, steps,
  attribution: result.attribution,
}, null, 2));
```

## Raw REST (curl)

```bash
curl -s -X POST "https://api.maptiler.com/routing/v1/directions?key=$MAPTILER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile":"pedestrian","locations":[{"lon":14.4213,"lat":50.0875},{"lon":14.4005,"lat":50.0909}]}'
```

- Leg `geometry` is an array of `[lng, lat]` positions in both the client and the REST response (the client also decodes encoded polylines if the API returns them).
- Browser apps call the same functions as `maptilersdk.routing.*` / `maptilersdk.geocoding.*` (see [routing-directions.md](routing-directions.md)).
- Keep request volume in mind: every geocode and every route is billed as a request. Cache results server-side.
- See [../references/client-js.md](../references/client-js.md), [../references/cloud-api-routing.md](../references/cloud-api-routing.md), [../references/cloud-api-geocoding.md](../references/cloud-api-geocoding.md).
