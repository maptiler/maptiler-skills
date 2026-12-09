# Recipe: Static Map Images (`maptilersdk.staticMaps.centered` / `bounded` / `automatic`)

> Generate Static Maps API image URLs (PNG/JPG/WebP) for emails, PDFs, thumbnails, and no-JS pages. The functions are synchronous and only build the URL; the image itself is billed as **15 requests per image**. Use `markers` (plural), never `marker`.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Static Map Images</title>
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; background: #0b1118; color: #f8fafc; }
    #map { position: relative; width: 100%; height: 100vh; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 12px; padding: 12px; box-sizing: border-box; overflow: auto; }
    figure { margin: 0; } img { width: 100%; border-radius: 8px; display: block; } figcaption { font-size: 12px; opacity: 0.8; padding-top: 4px; }
  </style>
</head>
<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    // 1. Centered: [lng, lat] + zoom (framing does not adapt to markers/path)
    const centered = maptilersdk.staticMaps.centered([14.4213, 50.0875], 14, {
      style: maptilersdk.MapStyle.STREETS,
      width: 640, height: 400, hiDPI: true,
      markers: [14.4213, 50.0875, '#0084FF'], // [lng, lat, color?]
    });

    // 2. Bounded: [west, south, east, north]; zoom is derived from the box and image size
    const bounded = maptilersdk.staticMaps.bounded([12.09, 48.55, 18.86, 51.06], {
      style: maptilersdk.MapStyle.OUTDOOR, width: 640, height: 400, hiDPI: true, padding: 0.1,
    });

    // 3. Automatic: framing fits markers and/or path (long paths are simplified client-side)
    const route = [[14.4213, 50.0875], [14.4140, 50.0865], [14.4005, 50.0909]]; // [lng, lat][]
    const automatic = maptilersdk.staticMaps.automatic({
      style: maptilersdk.MapStyle.BASE.LIGHT, width: 640, height: 400, hiDPI: true, format: 'webp',
      path: route, pathStrokeColor: '#0084FF', pathWidth: 4,
      markers: [[...route[0], '#00D2FF'], [...route[route.length - 1], '#0084FF']],
    });

    document.getElementById('map').innerHTML = [
      ['Centered (zoom 14)', centered], ['Bounded (Czechia)', bounded], ['Automatic (path + markers)', automatic],
    ].map(([label, src]) => `<figure><img src="${src}" alt="${label}" loading="lazy" /><figcaption>${label}</figcaption></figure>`).join('');
  </script>
</body>
</html>
```

---

## Raw REST (no SDK)

```text
https://api.maptiler.com/maps/streets-v4/static/14.4213,50.0875,14/640x400@2x.png?key=YOUR_MAPTILER_API_KEY
https://api.maptiler.com/maps/outdoor-v4/static/12.09,48.55,18.86,51.06/640x400.png?key=YOUR_MAPTILER_API_KEY
```

- Center is `{lng},{lat},{zoom}`; bounds are `{minx},{miny},{maxx},{maxy}`; `@2x` = HiDPI. Use v4 style IDs, never `streets-v2`.
- Node / backend without a map: the same functions exist as `maptilerClient.staticMaps.*` in `@maptiler/client`.
- See [../references/cloud-api-static-maps.md](../references/cloud-api-static-maps.md) and the static maps guides in [../references/INDEX.md](../references/INDEX.md).
