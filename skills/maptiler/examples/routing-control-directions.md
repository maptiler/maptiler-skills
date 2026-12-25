# Recipe: Routing Control UI (`@maptiler/routing-control`, `DirectionsControl`)

> Ready-made route planner panel for MapTiler SDK JS v5: start, destination and stops with search (Geocoding control v4), up to three compared routes, turn-by-turn directions, profile switch (`car` / `truck` / `bicycle` / `pedestrian`), departure time, avoidances, print / PDF and GPX export, 26 languages.
>
> **Use this control** when the user wants a full routing UI. **Use `maptilersdk.routing.directionsPost()`** ([routing-directions](routing-directions.md)) when they need the raw route data, a custom UI, or a backend.

**Requirements:** `@maptiler/routing-control@1.0.0` needs `@maptiler/sdk` **v5** and `@maptiler/geocoding-control` **v4** (peer dependencies). Import the control from the **`/directions`** entry point, not the package root.

---

## Standalone HTML + Native ESM (import map)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler Routing Control — Directions</title>
  <script type="importmap">
    {
      "imports": {
        "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs",
        "@maptiler/geocoding-control/maptilersdk": "https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.cdn.mjs",
        "@maptiler/routing-control/directions": "https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/directions.cdn.mjs"
      }
    }
  </script>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <link href="https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/style.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    :root { --mt-routing-panel-width: 24rem; } /* optional theming: --mt-routing-color-*, --mt-routing-font-family */
    #status { position: absolute; bottom: 12px; left: 50%; transform: translateX(-50%); z-index: 10; background: rgba(15, 23, 42, 0.9); color: #f8fafc; padding: 6px 10px; border-radius: 6px; font-size: 13px; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div id="status">Search or click the map to set start and destination.</div>
  <script type="module">
    import * as maptilersdk from '@maptiler/sdk';
    import '@maptiler/geocoding-control/maptilersdk'; // registers the Geocoding control v4 the panel uses
    import { DirectionsControl } from '@maptiler/routing-control/directions';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      center: [14.4378, 50.0755], // [lng, lat] Prague
      zoom: 11,
    });

    // placement is fixed at construction: 'sidebar' (default) | 'control' (map corner) | 'element' (inside `target`)
    const directions = new DirectionsControl({
      placement: 'sidebar',
      side: 'left',                                   // sidebar side, default 'right'
      profiles: ['car', 'bicycle', 'pedestrian'],     // subset/order of car | truck | bicycle | pedestrian
      profileDisplayMode: 'both',                     // 'both' | 'icon' | 'text'
      distanceUnit: 'km',                             // default 'mi' only for en-US, en-LR, my
      locale: 'en',                                   // default: map language, else English
    });
    map.addControl(directions);

    const status = document.getElementById('status');
    directions.on('routeschange', (e) => { status.textContent = `${e.routes?.length ?? 0} route(s) found`; });
    directions.on('routeselect', () => { status.textContent = 'Route selected: open it for turn-by-turn directions.'; });
    directions.on('routesclear', () => { status.textContent = 'Routes cleared.'; });
    directions.on('routeserror', (e) => { status.textContent = `Routing failed (${e.code ?? 'error'}): ${e.message ?? 'check your API key'}`; });
  </script>
</body>
</html>
```

---

## npm (bundler)

```bash
npm install --save @maptiler/routing-control @maptiler/sdk @maptiler/geocoding-control
```

```js
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/geocoding-control/maptilersdk';
import { DirectionsControl } from '@maptiler/routing-control/directions';
import '@maptiler/sdk/dist/maptiler-sdk.css';
import '@maptiler/routing-control/style.css';

maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

const map = new maptilersdk.Map({ container: 'map', style: maptilersdk.MapStyle.STREETS });
map.addControl(new DirectionsControl()); // defaults: right sidebar, all four profiles
```

## UMD (no modules)

Load in order: `https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.umd.min.js`, `https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.umd.js`, then `https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/maptiler-routing-control.umd.js`. The control is the global `maptilerRouting.DirectionsControl`:

```js
map.addControl(new maptilerRouting.DirectionsControl({ placement: 'control' }));
```

---

## Options, methods and events

| Option | Default | Notes |
| --- | --- | --- |
| `placement` | `'sidebar'` | `'sidebar'`, `'control'` or `'element'`; cannot be changed after construction |
| `side` / `collapsible` / `target` | `'right'` / `true` / — | The sidebar starts collapsed behind a toggle button in the map's top-right control corner; `collapsible: false` keeps it always open. `target` is the container element for `placement: 'element'` |
| `apiKey` | the map's key | |
| `profiles` | all four | only `car`, `truck`, `bicycle`, `pedestrian` exist |
| `profileDisplayMode` | `'both'` | `'icon'`, `'text'` |
| `distanceUnit` / `locale` | by locale | `'km'` or `'mi'`; 26 UI languages |
| `geocodingTypes` / `reverseGeocodingTypes` | `DEFAULT_GEOCODING_TYPES` | place kinds offered in search |
| `flyTo` | `true` | or `fitBounds` options |
| `startMarkerStyle` / `endMarkerStyle` / `waypointMarkerStyle` | circle / pin / small circle | |
| `createPdf` | — | `(route, { name, locale, distanceUnit }) => Blob \| url` for custom PDFs |
| `session` | SDK config (`true`) | sends `mtsid` |

- **Methods:** `setOptions({...})`, `getOptions()`, `on` / `once` / `off(type, listener)`. Change UI wording with `translationsConfig.setOverrides({...})` (import from `/directions`) **before** adding the control. `routeToGpx` is exported for GPX export.
- **Events:** `locationschange` (`locations`), `routesrequest` (`request`), `routeschange` (`routes`), `routeselect` (`route`), `routesclear`, `routeserror` (`code`, `message`), `mappickstart` / `mappickend`, `routedetailopen` (`route`) / `routedetailclose`.
- **Theming:** CSS custom properties `--mt-routing-color-*`, `--mt-routing-font-family`, `--mt-routing-panel-width` (default `25rem`).

## Gotchas

- Do not install it with SDK v4 or Geocoding control v3: peers are `@maptiler/sdk@5` and `@maptiler/geocoding-control@4`.
- Import `DirectionsControl` from `@maptiler/routing-control/directions`; the package root only holds shared building blocks.
- With an import map, map **all three** specifiers (`@maptiler/sdk`, `@maptiler/geocoding-control/maptilersdk`, `@maptiler/routing-control/directions`); the routing module imports the other two by name.
- The default sidebar opens on `side` but starts **collapsed**: users click the top-right toggle. Keep page overlays away from the sidebar edge, or set `collapsible: false`.
- Include `@maptiler/routing-control/style.css` (or the CDN `style.css`), or the panel renders unstyled.
- Every route request uses the MapTiler Routing API on your key and counts as **8 requests**.
- There is no method to set the start and destination in code. To preload a route, fill the panel's fields through its shadow DOM (`maptiler-directions` → `maptiler-directions-configuration` → `updateLocation(id, { center, text })`), as in [examples-sdk-js-routing-control-simple.md](examples-sdk-js-routing-control-simple.md).

---

_Source: `@maptiler/routing-control` v1.0.0 README and type definitions (npm, `cdn.maptiler.com/maptiler-routing-control/v1.0.0/`) and the docs module page ([sdk-js-module-routing.md](../references/sdk-js-module-routing.md)). 18 more docs examples (events, language, styling, sidebar placement, standalone web components): `examples-sdk-js-routing-control-*.md`._
