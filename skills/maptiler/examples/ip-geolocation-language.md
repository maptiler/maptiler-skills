# Recipe: IP Geolocation & Map Language (`geolocate`, `geolocation.info()`, `Language.*`)

> Center the map on the visitor without a browser permission prompt (IP-based, city-level precision), and localize labels. `geolocate: GeolocationType.POINT | COUNTRY` handles the camera in the constructor; `maptilersdk.geolocation.info()` returns country, city, timezone and `country_languages` for custom logic.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — IP Geolocation & Language</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .info { position: absolute; top: 14px; left: 14px; z-index: 10; background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 10px 14px; border-radius: 8px; font-size: 13px; }
    .info button { margin: 6px 4px 0 0; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="info" id="info">Locating visitor by IP…<br />
    <button data-lang="AUTO">Browser</button><button data-lang="LOCAL">Local</button><button data-lang="ENGLISH">English</button><button data-lang="VISITOR">Visitor</button>
  </div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.STREETS,
      geolocate: maptilersdk.GeolocationType.POINT, // or COUNTRY to frame the visitor's country
      language: maptilersdk.Language.AUTO,          // browser language; STYLE_LOCK only in the constructor
      navigationControl: 'top-right',
    });

    const info = document.getElementById('info');
    map.on('load', async () => {
      try {
        const geo = await maptilersdk.geolocation.info();
        const { city, country, timezone, country_languages } = geo;
        info.firstChild.textContent = `${city ?? '?'}, ${country ?? '?'} · ${timezone ?? ''} · languages: ${(country_languages ?? []).join(', ')}`;
      } catch (err) {
        info.firstChild.textContent = `Geolocation failed: ${err.message}`;
      }
    });

    // Runtime switching: Language constants or a raw "name:xx" field
    info.addEventListener('click', (e) => {
      const key = e.target.dataset?.lang;
      if (key) map.setLanguage(maptilersdk.Language[key]);
    });
  </script>
</body>
</html>
```

- IP geolocation is approximate (city level) and less accurate outside Europe on the EU endpoint; use `GeolocateControl` (`geolocateControl: true`) when GPS precision and user consent are needed.
- Docs pattern for the visitor's own language: `map.setLanguage(\`name:${country_languages[0]}\`)`.
- See [../references/sdk-js-languages.md](../references/sdk-js-languages.md), [../references/cloud-api-geolocation.md](../references/cloud-api-geolocation.md), [../references/guides-map-design-worldview-language.md](../references/guides-map-design-worldview-language.md).
