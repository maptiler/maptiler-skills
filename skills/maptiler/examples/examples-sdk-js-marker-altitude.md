# Source: https://docs.maptiler.com/sdk-js/examples/marker-altitude/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Position markers at different altitudes | JavaScript maps SDK"
description: "Position draggable markers at different altitudes above ground and sea."
---

# Position markers at different altitudes

Warning

Marker altitude is experimental, so its API and look may change.

Drag the markers across the mountains to compare the two ways of setting a marker’s altitude:

-   **Above sea level:** `setAltitude(720, { relativeTo: "sea" })` keeps the helicopter and the lookout at a fixed height, so their ground lines get longer or shorter as you drag them.
-   **Above the ground:** `setAltitude(150, { relativeTo: "ground" })` keeps the drone and the basecamp at the same distance above the terrain, so they rise and fall with it.

`setGroundLine(true)` draws the dashed line from each marker down to the ground.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, Marker, Popup } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = "YOUR_MAPTILER_API_KEY";

// Initialize map with 3D terrain, centered on Glencoe, Scotland
const map = new Map({
  container: "map",
  style: MapStyle.HYBRID,
  center: [-5.005, 56.661],
  zoom: 13.7,
  pitch: 60,
  bearing: -15,
  terrain: true,
  terrainControl: true,
});

map.on("load", () => {
  // 1. 720 m above sea level: rescue helicopter
  const helicopter = new Marker({
    lngLat: [-5.001, 56.663],
    shape: "maptiler",
    size: "m",
    icon: "hospital",
    innerColor: "#E11D48",
    outerColor: "#FFFFFF",
    title: "Mountain rescue helicopter (720 m above sea level)",
    draggable: true,
  });
  map.addMarker(helicopter);
  helicopter.setAltitude(720, { relativeTo: "sea" }).setGroundLine(true);
  helicopter.setPopup(
    new Popup({ offset: 30 }).setHTML(
      "<strong>Rescue helicopter</strong><br>720 m above sea level<br><em>Draggable marker</em>",
    ),
  );

  // 2. 580 m above sea level: ridge lookout
  const ridge = new Marker({
    lngLat: [-5.007, 56.656],
    shape: "maptiler",
    size: "m",
    icon: "flag",
    innerColor: "#0070F3",
    outerColor: "#FFFFFF",
    title: "Ridge lookout (580 m above sea level)",
    draggable: true,
  });
  map.addMarker(ridge);
  ridge.setAltitude(580, { relativeTo: "sea" }).setGroundLine(true);
  ridge.setPopup(
    new Popup({ offset: 30 }).setHTML(
      "<strong>Ridge lookout</strong><br>580 m above sea level<br><em>Draggable marker</em>",
    ),
  );

  // 3. 150 m above the ground: survey drone
  const drone = new Marker({
    lngLat: [-5.004, 56.659],
    shape: "circle",
    size: "m",
    content: "D",
    contentColor: "#FFFFFF",
    innerColor: "#8B5CF6",
    outerColor: "#FFFFFF",
    title: "Survey drone (150 m above the ground)",
    draggable: true,
  });
  map.addMarker(drone);
  drone.setAltitude(150, { relativeTo: "ground" }).setGroundLine(true);
  drone.setPopup(
    new Popup({ offset: 30 }).setHTML(
      "<strong>Survey drone</strong><br>150 m above the ground<br><em>Draggable marker</em>",
    ),
  );

  // 4. 40 m above the ground: valley basecamp
  const basecamp = new Marker({
    lngLat: [-5.007, 56.664],
    shape: "bubble-circle",
    size: "m",
    innerColor: "#10B981",
    outerColor: "#FFFFFF",
    title: "Valley basecamp (40 m above the ground)",
    draggable: true,
  });
  map.addMarker(basecamp);
  basecamp.setAltitude(40, { relativeTo: "ground" }).setGroundLine(true);
  basecamp.setPopup(
    new Popup({ offset: 30 }).setHTML(
      "<strong>Valley basecamp</strong><br>40 m above the ground<br><em>Draggable marker</em>",
    ),
  );
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>3D markers at different altitudes | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
  <div class="panel">
    <strong>3D markers with altitude</strong>
    <div class="panel-desc">
      Markers positioned at different elevations relative to sea level (ASL) or the ground (AGL),
      with vertical ground lines. Drag any marker to observe how its elevation adjusts over 3D
      terrain.
    </div>
    <div class="legend">
      <div class="legend-item">
        <span class="legend-dot" style="background: #e11d48"></span>
        <span><strong>720 m ASL</strong> – Rescue helicopter (sea level)</span>
      </div>
      <div class="legend-item">
        <span class="legend-dot" style="background: #0070f3"></span>
        <span><strong>580 m ASL</strong> – Ridge lookout (sea level)</span>
      </div>
      <div class="legend-item">
        <span class="legend-dot" style="background: #8b5cf6"></span>
        <span><strong>150 m AGL</strong> – Survey drone (ground)</span>
      </div>
      <div class="legend-item">
        <span class="legend-dot" style="background: #10b981"></span>
        <span><strong>40 m AGL</strong> – Valley basecamp (ground)</span>
      </div>
    </div>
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
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
  font-family:
    system-ui,
    -apple-system,
    sans-serif;
  font-size: 13px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  max-width: 300px;
}
.panel-desc {
  color: #475569;
  font-size: 12px;
  line-height: 1.4;
}
.legend {
  display: flex;
  flex-direction: column;
  gap: 4px;
  margin-top: 4px;
  font-size: 12px;
}
.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
}
.legend-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  flex-shrink: 0;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>3D markers at different altitudes</title>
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
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
        font-family:
          system-ui,
          -apple-system,
          sans-serif;
        font-size: 13px;
        display: flex;
        flex-direction: column;
        gap: 6px;
        max-width: 300px;
      }
      .panel-desc {
        color: #475569;
        font-size: 12px;
        line-height: 1.4;
      }
      .legend {
        display: flex;
        flex-direction: column;
        gap: 4px;
        margin-top: 4px;
        font-size: 12px;
      }
      .legend-item {
        display: flex;
        align-items: center;
        gap: 8px;
      }
      .legend-dot {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        flex-shrink: 0;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>
    <div class="panel">
      <strong>3D markers with altitude</strong>
      <div class="panel-desc">
        Markers positioned at different elevations relative to sea level (ASL) or the ground (AGL),
        with vertical ground lines. Drag any marker to observe how its elevation adjusts over 3D
        terrain.
      </div>
      <div class="legend">
        <div class="legend-item">
          <span class="legend-dot" style="background: #e11d48"></span>
          <span><strong>720 m ASL</strong> – Rescue helicopter (sea level)</span>
        </div>
        <div class="legend-item">
          <span class="legend-dot" style="background: #0070f3"></span>
          <span><strong>580 m ASL</strong> – Ridge lookout (sea level)</span>
        </div>
        <div class="legend-item">
          <span class="legend-dot" style="background: #8b5cf6"></span>
          <span><strong>150 m AGL</strong> – Survey drone (ground)</span>
        </div>
        <div class="legend-item">
          <span class="legend-dot" style="background: #10b981"></span>
          <span><strong>40 m AGL</strong> – Valley basecamp (ground)</span>
        </div>
      </div>
    </div>

    <script type="module">
      import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";

      // Initialize map with 3D terrain, centered on Glencoe, Scotland
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.HYBRID,
        center: [-5.005, 56.661],
        zoom: 13.7,
        pitch: 60,
        bearing: -15,
        terrain: true,
        terrainControl: true,
      });

      map.on("load", () => {
        // 1. 720 m above sea level: rescue helicopter
        const helicopter = new maptilersdk.Marker({
          lngLat: [-5.001, 56.663],
          shape: "maptiler",
          size: "m",
          icon: "hospital",
          innerColor: "#E11D48",
          outerColor: "#FFFFFF",
          title: "Mountain rescue helicopter (720 m above sea level)",
          draggable: true,
        });
        map.addMarker(helicopter);
        helicopter.setAltitude(720, { relativeTo: "sea" }).setGroundLine(true);
        helicopter.setPopup(
          new maptilersdk.Popup({ offset: 30 }).setHTML(
            "<strong>Rescue helicopter</strong><br>720 m above sea level<br><em>Draggable marker</em>",
          ),
        );

        // 2. 580 m above sea level: ridge lookout
        const ridge = new maptilersdk.Marker({
          lngLat: [-5.007, 56.656],
          shape: "maptiler",
          size: "m",
          icon: "flag",
          innerColor: "#0070F3",
          outerColor: "#FFFFFF",
          title: "Ridge lookout (580 m above sea level)",
          draggable: true,
        });
        map.addMarker(ridge);
        ridge.setAltitude(580, { relativeTo: "sea" }).setGroundLine(true);
        ridge.setPopup(
          new maptilersdk.Popup({ offset: 30 }).setHTML(
            "<strong>Ridge lookout</strong><br>580 m above sea level<br><em>Draggable marker</em>",
          ),
        );

        // 3. 150 m above the ground: survey drone
        const drone = new maptilersdk.Marker({
          lngLat: [-5.004, 56.659],
          shape: "circle",
          size: "m",
          content: "D",
          contentColor: "#FFFFFF",
          innerColor: "#8B5CF6",
          outerColor: "#FFFFFF",
          title: "Survey drone (150 m above the ground)",
          draggable: true,
        });
        map.addMarker(drone);
        drone.setAltitude(150, { relativeTo: "ground" }).setGroundLine(true);
        drone.setPopup(
          new maptilersdk.Popup({ offset: 30 }).setHTML(
            "<strong>Survey drone</strong><br>150 m above the ground<br><em>Draggable marker</em>",
          ),
        );

        // 4. 40 m above the ground: valley basecamp
        const basecamp = new maptilersdk.Marker({
          lngLat: [-5.007, 56.664],
          shape: "bubble-circle",
          size: "m",
          innerColor: "#10B981",
          outerColor: "#FFFFFF",
          title: "Valley basecamp (40 m above the ground)",
          draggable: true,
        });
        map.addMarker(basecamp);
        basecamp.setAltitude(40, { relativeTo: "ground" }).setGroundLine(true);
        basecamp.setPopup(
          new maptilersdk.Popup({ offset: 30 }).setHTML(
            "<strong>Valley basecamp</strong><br>40 m above the ground<br><em>Draggable marker</em>",
          ),
        );
      });
    </script>
  </body>
</html>
```

## Related examples

### [Display marker](https://docs.maptiler.com/sdk-js/examples/default-marker/)

Tutorials

Learn how to add a default marker to your map.

### [Create a draggable marker](https://docs.maptiler.com/sdk-js/examples/drag-a-marker/)

Examples

Create a draggable marker and display its map coordinates.

### [Show trace position Elevation profile control](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-marker/)

Examples

Synchronize a moving map marker with elevation profile cursor.

### [Marker shapes and customization](https://docs.maptiler.com/sdk-js/examples/marker-custom-shapes/)

Examples

Create draggable markers with custom shapes, content, and colors.

### [Marker animations and states](https://docs.maptiler.com/sdk-js/examples/marker-animation-states/)

Examples

Create animated markers with interactive UI states.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Marker](https://docs.maptiler.com/sdk-js/api/markers/#marker)
