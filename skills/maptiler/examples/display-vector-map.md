# Recipe: Display a Vector Map (`@maptiler/sdk`)

> Canonical standalone initialization of MapTiler SDK JS (`v5.0.0`) with Streets v4, explicit container height, `[lng, lat]` coordinates, and built-in constructor controls.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Display Vector Map</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; }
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
      style: maptilersdk.MapStyle.STREETS,
      center: [14.4178, 50.1167], // [longitude, latitude] — Prague
      zoom: 12,
      navigationControl: 'top-right',
      geolocateControl: 'top-right',
      fullscreenControl: 'top-right',
      scaleControl: 'bottom-left',
      hash: true,
    });

    map.on('load', () => {
      console.log('MapTiler vector map initialized');
    });
  </script>
</body>
</html>
```
