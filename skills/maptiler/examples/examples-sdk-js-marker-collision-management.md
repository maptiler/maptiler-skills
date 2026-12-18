# Source: https://docs.maptiler.com/sdk-js/examples/marker-collision-management/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Marker collision management and priorities | JavaScript maps SDK"
description: "Hide or minimize overlapping markers based on their priority."
---

# Marker collision management and priorities

Zoom in and out to see lower-priority markers make room for higher-priority ones. Switch the collision behavior in the panel to compare the options.

-   **Collision behavior:** `hide-by-priority` hides the marker with the lower `priority`, `minimize-by-priority` shrinks it to a dot, and `always-show` lets markers overlap.
-   **Priority:** Landmarks such as Big Ben have priority `10`, other sights `5` or `1`.
-   **Minimized look:** `minimizedOptions` turns minimized markers into small gray dots.
-   **Collision area:** The markers set `collisionRadius`, so collisions are tested on a square centered on each marker instead of its bounding box.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, Marker, Popup } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = "YOUR_MAPTILER_API_KEY";

const map = new Map({
  container: "map",
  style: MapStyle.STREETS,
  center: [-0.1276, 51.5074], // London
  zoom: 12.5,
});

// Dataset of locations with varying collision priorities
const spots = [
  // High priority (10)
  {
    name: "Big Ben",
    lng: -0.1246,
    lat: 51.5007,
    priority: 10,
    color: "#E11D48",
    size: "l",
    shape: "maptiler",
  },
  {
    name: "Tower of London",
    lng: -0.0759,
    lat: 51.5081,
    priority: 10,
    color: "#E11D48",
    size: "l",
    shape: "maptiler",
  },
  {
    name: "Buckingham Palace",
    lng: -0.1419,
    lat: 51.5014,
    priority: 10,
    color: "#E11D48",
    size: "l",
    shape: "maptiler",
  },

  // Medium priority (5)
  {
    name: "London Eye",
    lng: -0.1195,
    lat: 51.5033,
    priority: 5,
    color: "#0070F3",
    size: "m",
    shape: "bubble-circle",
  },
  {
    name: "St Paul's Cathedral",
    lng: -0.0984,
    lat: 51.5138,
    priority: 5,
    color: "#0070F3",
    size: "m",
    shape: "bubble-circle",
  },
  {
    name: "British Museum",
    lng: -0.1269,
    lat: 51.5194,
    priority: 5,
    color: "#0070F3",
    size: "m",
    shape: "bubble-circle",
  },
  {
    name: "Tate Modern",
    lng: -0.0994,
    lat: 51.5076,
    priority: 5,
    color: "#0070F3",
    size: "m",
    shape: "bubble-circle",
  },

  // Low priority (1)
  {
    name: "Covent Garden",
    lng: -0.1227,
    lat: 51.5117,
    priority: 1,
    color: "#10B981",
    size: "s",
    shape: "circle",
  },
  {
    name: "Trafalgar Square",
    lng: -0.1281,
    lat: 51.508,
    priority: 1,
    color: "#10B981",
    size: "s",
    shape: "circle",
  },
  {
    name: "Piccadilly Circus",
    lng: -0.1344,
    lat: 51.5101,
    priority: 1,
    color: "#10B981",
    size: "s",
    shape: "circle",
  },
  {
    name: "Leicester Square",
    lng: -0.1283,
    lat: 51.5113,
    priority: 1,
    color: "#10B981",
    size: "s",
    shape: "circle",
  },
  {
    name: "Westminster Abbey",
    lng: -0.1273,
    lat: 51.4994,
    priority: 1,
    color: "#10B981",
    size: "s",
    shape: "circle",
  },
];

let markers = [];

function renderMarkers(collisionBehaviour) {
  if (markers.length > 0) {
    markers.forEach((m) => m.remove());
    markers = [];
  }

  markers = spots.map((spot) => {
    return new Marker({
      shape: spot.shape,
      size: spot.size,
      innerColor: spot.color,
      outerColor: "#FFFFFF",
      priority: spot.priority,
      collisionBehaviour: collisionBehaviour,
      collisionRadius: 28,
      minimizedOptions: {
        size: "xs",
        innerColor: "#94A3B8",
        outerColor: "#FFFFFF",
      },
      shadow: "soft",
    })
      .setLngLat([spot.lng, spot.lat])
      .setPopup(
        new Popup({ offset: 25 }).setHTML(
          `<strong>${spot.name}</strong><br>Priority: ${spot.priority}`,
        ),
      );
  });

  markers.forEach((m) => map.addMarker(m));
}

map.on("load", () => {
  renderMarkers("hide-by-priority");
});

document.getElementById("collision-mode").addEventListener("change", (e) => {
  renderMarkers(e.target.value);
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Marker collision management and priorities | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
  <div class="panel">
    <strong>Collision management</strong>
    <div class="panel-desc">
      Zoom in and out. Lower-priority markers hide or minimize to avoid overlapping.
    </div>
    <label for="collision-mode">Collision behavior:</label>
    <select id="collision-mode">
      <option value="hide-by-priority" selected>Hide by priority</option>
      <option value="minimize-by-priority">Minimize by priority</option>
      <option value="always-show">Always show (allow overlap)</option>
    </select>
  </div>
  <script type="module" src="./main.js"></script>
</body>
</html>
```

#### style.css

```css
body {
  margin: 0;
  padding: 0;
}
#map {
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100%;
}
.panel {
  position: absolute;
  top: 10px;
  left: 10px;
  z-index: 10;
  background: rgba(255, 255, 255, 0.95);
  border-radius: 8px;
  padding: 10px 14px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
  font-family:
    system-ui,
    -apple-system,
    sans-serif;
  font-size: 13px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-width: 280px;
}
.panel-desc {
  color: #475569;
  font-size: 12px;
  line-height: 1.4;
}
.panel select {
  padding: 6px 10px;
  border: 1px solid #cbd5e1;
  border-radius: 4px;
  font-size: 12px;
  background: #f8fafc;
  cursor: pointer;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Marker collision management and priorities</title>
    <meta name="viewport" content="initial-scale=1,maximum-scale=1,user-scalable=no" />
    <link
      href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css"
      rel="stylesheet"
    />
    <style>
      body {
        margin: 0;
        padding: 0;
      }
      #map {
        position: absolute;
        top: 0;
        bottom: 0;
        width: 100%;
      }
      .panel {
        position: absolute;
        top: 10px;
        left: 10px;
        z-index: 10;
        background: rgba(255, 255, 255, 0.95);
        border-radius: 8px;
        padding: 10px 14px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
        font-family:
          system-ui,
          -apple-system,
          sans-serif;
        font-size: 13px;
        display: flex;
        flex-direction: column;
        gap: 8px;
        max-width: 280px;
      }
      .panel-desc {
        color: #475569;
        font-size: 12px;
        line-height: 1.4;
      }
      .panel select {
        padding: 6px 10px;
        border: 1px solid #cbd5e1;
        border-radius: 4px;
        font-size: 12px;
        background: #f8fafc;
        cursor: pointer;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>
    <div class="panel">
      <strong>Collision management</strong>
      <div class="panel-desc">
        Zoom in and out. Lower-priority markers hide or minimize to avoid overlapping.
      </div>
      <label for="collision-mode">Collision behavior:</label>
      <select id="collision-mode">
        <option value="hide-by-priority" selected>Hide by priority</option>
        <option value="minimize-by-priority">Minimize by priority</option>
        <option value="always-show">Always show (allow overlap)</option>
      </select>
    </div>

    <script type="module">
      import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";

      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS,
        center: [-0.1276, 51.5074], // London
        zoom: 12.5,
      });

      // Dataset of locations with varying collision priorities
      const spots = [
        // High priority (10)
        {
          name: "Big Ben",
          lng: -0.1246,
          lat: 51.5007,
          priority: 10,
          color: "#E11D48",
          size: "l",
          shape: "maptiler",
        },
        {
          name: "Tower of London",
          lng: -0.0759,
          lat: 51.5081,
          priority: 10,
          color: "#E11D48",
          size: "l",
          shape: "maptiler",
        },
        {
          name: "Buckingham Palace",
          lng: -0.1419,
          lat: 51.5014,
          priority: 10,
          color: "#E11D48",
          size: "l",
          shape: "maptiler",
        },

        // Medium priority (5)
        {
          name: "London Eye",
          lng: -0.1195,
          lat: 51.5033,
          priority: 5,
          color: "#0070F3",
          size: "m",
          shape: "bubble-circle",
        },
        {
          name: "St Paul's Cathedral",
          lng: -0.0984,
          lat: 51.5138,
          priority: 5,
          color: "#0070F3",
          size: "m",
          shape: "bubble-circle",
        },
        {
          name: "British Museum",
          lng: -0.1269,
          lat: 51.5194,
          priority: 5,
          color: "#0070F3",
          size: "m",
          shape: "bubble-circle",
        },
        {
          name: "Tate Modern",
          lng: -0.0994,
          lat: 51.5076,
          priority: 5,
          color: "#0070F3",
          size: "m",
          shape: "bubble-circle",
        },

        // Low priority (1)
        {
          name: "Covent Garden",
          lng: -0.1227,
          lat: 51.5117,
          priority: 1,
          color: "#10B981",
          size: "s",
          shape: "circle",
        },
        {
          name: "Trafalgar Square",
          lng: -0.1281,
          lat: 51.508,
          priority: 1,
          color: "#10B981",
          size: "s",
          shape: "circle",
        },
        {
          name: "Piccadilly Circus",
          lng: -0.1344,
          lat: 51.5101,
          priority: 1,
          color: "#10B981",
          size: "s",
          shape: "circle",
        },
        {
          name: "Leicester Square",
          lng: -0.1283,
          lat: 51.5113,
          priority: 1,
          color: "#10B981",
          size: "s",
          shape: "circle",
        },
        {
          name: "Westminster Abbey",
          lng: -0.1273,
          lat: 51.4994,
          priority: 1,
          color: "#10B981",
          size: "s",
          shape: "circle",
        },
      ];

      let markers = [];

      function renderMarkers(collisionBehaviour) {
        if (markers.length > 0) {
          markers.forEach((m) => m.remove());
          markers = [];
        }

        markers = spots.map((spot) => {
          return new maptilersdk.Marker({
            shape: spot.shape,
            size: spot.size,
            innerColor: spot.color,
            outerColor: "#FFFFFF",
            priority: spot.priority,
            collisionBehaviour: collisionBehaviour,
            collisionRadius: 28,
            minimizedOptions: {
              size: "xs",
              innerColor: "#94A3B8",
              outerColor: "#FFFFFF",
            },
            shadow: "soft",
          })
            .setLngLat([spot.lng, spot.lat])
            .setPopup(
              new maptilersdk.Popup({ offset: 25 }).setHTML(
                `<strong>${spot.name}</strong><br>Priority: ${spot.priority}`,
              ),
            );
        });

        markers.forEach((m) => map.addMarker(m));
      }

      map.on("load", () => {
        renderMarkers("hide-by-priority");
      });

      document.getElementById("collision-mode").addEventListener("change", (e) => {
        renderMarkers(e.target.value);
      });
    </script>
  </body>
</html>
```

## Related examples

### [Display marker](https://docs.maptiler.com/sdk-js/examples/default-marker/)

Tutorials

Learn how to add a default marker to your map.

### [HTML clusters with custom properties](https://docs.maptiler.com/sdk-js/examples/cluster-html/)

Examples

Enhance map clustering using HTML markers and custom expressions.

### [Marker shapes and customization](https://docs.maptiler.com/sdk-js/examples/marker-custom-shapes/)

Examples

Create draggable markers with custom shapes, content, and colors.

### [Marker animations and states](https://docs.maptiler.com/sdk-js/examples/marker-animation-states/)

Examples

Create animated markers with interactive UI states.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Marker](https://docs.maptiler.com/sdk-js/api/markers/#marker)
