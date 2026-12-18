# Recipe: 3D Globe Projection with Atmosphere & Halo

> Render a global view with atmospheric `halo`, deep-space skybox (`space: true`), satellite imagery, and interactive projection switching via `projectionControl`.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — 3D Globe Projection</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; background: #030712; }
    #map { position: relative; width: 100%; height: 100vh; }
  </style>
</head>
<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.HYBRID,
      center: [10.0, 28.0], // [lng, lat]
      zoom: 1.8,
      projection: 'globe',
      halo: true,
      space: true,
      projectionControl: 'top-right',
      navigationControl: 'top-right',
    });
  </script>
</body>
</html>
```
