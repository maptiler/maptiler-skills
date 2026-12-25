# Recipe: Native Vector Countries Choropleth (`schema/countries`)

> Build thematic national or regional choropleths using MapTiler's native **Countries Vector Tileset** (`tiles/countries/tiles.json`, `source-layer: 'administrative'`, `level == 0`) joined on `iso_a2`. Never generate hundreds of lines of coarse inline country GeoJSON.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — Countries Vector Choropleth</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .hud {
      position: absolute; top: 14px; left: 14px; z-index: 10; min-width: 220px;
      background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 12px 14px; border-radius: 8px;
      font-size: 13px; line-height: 1.5;
    }
    .legend { display: flex; gap: 6px; margin-top: 8px; font-size: 11px; color: #cbd5e1; }
    .swatch { width: 14px; height: 14px; border-radius: 3px; display: inline-block; vertical-align: middle; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="hud" id="hud">
    <div><strong>European Population Density</strong></div>
    <div id="hover-info">Hover a highlighted country</div>
    <div class="legend">
      <span><i class="swatch" style="background:#004488"></i> &gt;250</span>
      <span><i class="swatch" style="background:#0084FF"></i> 150–250</span>
      <span><i class="swatch" style="background:#60a5fa"></i> &lt;150</span>
    </div>
  </div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const DENSITY_BY_ISO = {
      NL: 520, BE: 383, GB: 279, DE: 240, IT: 198,
      CH: 219, CZ: 139, FR: 122, PL: 120, ES: 96, PT: 112,
    };

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.DATAVIZ.LIGHT,
      center: [8.0, 48.5],
      zoom: 4.3,
      navigationControl: 'top-right',
    });

    const addChoropleth = () => {
      if (map.getSource('countries')) return;

      // SDK auto-injects config.apiKey on MapTiler vector tile URLs
      map.addSource('countries', {
        type: 'vector',
        url: 'https://api.maptiler.com/tiles/countries/tiles.json',
      });

      // Insert below the labels: first label layer above all other map layers (works in every MapTiler style)
      const { layers } = map.getStyle();
      const labelsId = layers[layers.findLastIndex((l) => l.type !== 'symbol') + 1]?.id;

      map.addLayer(
        {
          id: 'countries-choropleth',
          type: 'fill',
          source: 'countries',
          'source-layer': 'administrative',
          filter: ['==', ['get', 'level'], 0], // level 0 = sovereign nations
          paint: {
            'fill-color': [
              'match',
              ['get', 'iso_a2'],
              'NL', '#004488', 'BE', '#004488', 'GB', '#004488',
              'DE', '#0084FF', 'CH', '#0084FF', 'IT', '#0084FF',
              'CZ', '#60a5fa', 'FR', '#60a5fa', 'PL', '#60a5fa', 'PT', '#60a5fa', 'ES', '#60a5fa',
              'rgba(148, 163, 184, 0.15)',
            ],
            'fill-opacity': 0.78,
            'fill-outline-color': '#ffffff',
          },
        },
        labelsId
      );

      const infoEl = document.getElementById('hover-info');
      map.on('mousemove', 'countries-choropleth', (e) => {
        const props = e.features?.[0]?.properties;
        if (!props) return;
        const density = DENSITY_BY_ISO[props.iso_a2];
        infoEl.textContent = density
          ? `${props.name} (${props.iso_a2}): ${density} pop/km2`
          : `${props.name} (${props.iso_a2 || 'N/A'})`;
      });
    };

    map.onReadyAsync().then(addChoropleth);
  </script>
</body>
</html>
```
