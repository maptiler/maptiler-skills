# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-standalone-router/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Standalone routing router component with language locales | Routing control | JavaScript maps SDK"
description: "Plan multi-modal routes with localized languages and distance units."
---

# Standalone routing router component with language locales

Use the `<maptiler-directions>` Web Component from the [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) as an independent route search and directions panel without binding it to a map canvas.

The component supports internationalization through the `locale` attribute (for example, `locale="ja"` or `locale="uk"`), customizable profile lists (`profiles="bicycle,pedestrian"`), and distance measurement units (`distance-unit="mi"` or `distance-unit="km"`).

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/geocoding-control @maptiler/routing-control
```

#### main.js

```js
import { config } from "@maptiler/sdk";
import "@maptiler/sdk/dist/maptiler-sdk.css";
import "@maptiler/routing-control/directions";
import "@maptiler/routing-control/style.css";

config.apiKey = "YOUR_MAPTILER_API_KEY";
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Standalone routing router component with language locales</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div class="router-container">
      <maptiler-directions></maptiler-directions>
      <maptiler-directions locale="ja" profiles="bicycle,pedestrian"></maptiler-directions>
    </div>
    <script type="module" src="./main.js"></script>
  </body>
</html>
```

#### style.css

```css
html,
body {
  margin: 0;
  padding: 0;
  background: #f4f4f6;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
.router-container {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 20px;
  padding: 20px;
}
maptiler-directions {
  max-width: 24rem;
  width: 100%;
  background: #ffffff;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  overflow: hidden;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Standalone routing router component with language locales</title>
    <script type="importmap">
      {
        "imports": {
          "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs",
          "@maptiler/geocoding-control/maptilersdk": "https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.cdn.mjs",
          "@maptiler/routing-control/directions": "https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/directions.cdn.mjs"
        }
      }
    </script>
    <link
      href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css"
      rel="stylesheet"
    />
    <link
      href="https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/style.css"
      rel="stylesheet"
    />
    <style>
      html,
      body {
        margin: 0;
        padding: 0;
        background: #f4f4f6;
        font-family:
          -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      }
      .router-container {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 20px;
        padding: 20px;
      }
      maptiler-directions {
        max-width: 24rem;
        width: 100%;
        background: #ffffff;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
        overflow: hidden;
      }
    </style>
  </head>
  <body>
    <div class="router-container">
      <maptiler-directions></maptiler-directions>
      <maptiler-directions locale="ja" profiles="bicycle,pedestrian"></maptiler-directions>
    </div>

    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import "@maptiler/routing-control/directions";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
    </script>
  </body>
</html>
```

## Learn more

Check out the [Routing control JS module reference](https://docs.maptiler.com/sdk-js/modules/routing/)

## Related examples

### [Add routing control](https://docs.maptiler.com/sdk-js/examples/routing-control-simple/)

Examples

Add interactive route planning to your MapTiler map.

### [Routing configuration](https://docs.maptiler.com/sdk-js/examples/routing-control-configuration/)

Examples

Configure navigation preferences, vehicle parameters, and avoidance settings.

### [Custom routing profiles](https://docs.maptiler.com/sdk-js/examples/routing-control-custom-profiles/)

Examples

Configure bicycle and pedestrian routing options with custom transport profiles.

### [Routing control languages](https://docs.maptiler.com/sdk-js/examples/routing-control-language/)

Examples

Show route planning and directions in your users' language.
