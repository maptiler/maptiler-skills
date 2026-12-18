# Recipe: Leaflet with MapTiler Vector & 512px Raster Basemaps

> Render crisp MapTiler Planet v4 vector maps in Leaflet using `@maptiler/leaflet-maptilersdk`, or fallback 512px raster tiles (`tileSize: 512, zoomOffset: -1`). Remember Leaflet uses **`[lat, lng]`** coordinate order.

---

## Standalone HTML (Vector Basemap Default + Raster Switch Option)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Leaflet + MapTiler Planet v4</title>
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
  <!-- The Leaflet plugin requires @maptiler/sdk v4.2.1 (v5.0.0 alters internal Map properties); versions otherwise follow references/versions.md -->
  <link rel="stylesheet" href="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.css" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; }
    #map { position: relative; width: 100%; height: 100vh; }
  </style>
</head>
<body>
  <div id="map"></div>
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
  <script src="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.umd.min.js"></script>
  <script src="https://cdn.maptiler.com/leaflet-maptilersdk/v4.1.1/leaflet-maptilersdk.umd.min.js"></script>
  <script>
    const API_KEY = 'YOUR_MAPTILER_API_KEY';

    // NOTE: Leaflet strictly uses [latitude, longitude] (reversed vs GeoJSON / MapTiler SDK)
    const map = L.map('map').setView([50.1167, 14.4178], 13);

    // Recommended: WebGL Vector Basemap Layer
    const vectorLayer = L.maptiler.maptilerLayer({
      apiKey: API_KEY,
      style: L.maptiler.MapStyle.STREETS, // Planet v4
    }).addTo(map);

    // Optional Raster Satellite Fallback (MANDATORY: tileSize: 512, zoomOffset: -1, never /512/ in path)
    const satelliteRaster = L.tileLayer(
      `https://api.maptiler.com/maps/satellite-v4/{z}/{x}/{y}.jpg?key=${API_KEY}`,
      {
        tileSize: 512,
        zoomOffset: -1,
        minZoom: 1,
        crossOrigin: true,
        attribution: '<a href="https://www.maptiler.com/copyright/" target="_blank">&copy; MapTiler</a>',
      }
    );

    L.control.layers(
      { 'Streets v4 (Vector)': vectorLayer, 'Satellite v4 (512px Raster)': satelliteRaster }
    ).addTo(map);

    L.marker([50.1167, 14.4178]).addTo(map).bindPopup('<strong>Prague</strong>');
  </script>
</body>
</html>
```
