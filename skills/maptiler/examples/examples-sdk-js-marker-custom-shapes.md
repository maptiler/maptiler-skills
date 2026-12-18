# Source: https://docs.maptiler.com/sdk-js/examples/marker-custom-shapes/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Customize and create marker shapes interactively | JavaScript maps SDK"
description: "Create draggable markers with custom shapes, content, and colors."
---

# Customize and create marker shapes interactively

Create markers from the panel options and add them to the map center. All markers on the map are draggable.

-   **Shapes and sizes:** `maptiler` (pin), `bubble-circle`, `bubble-square`, `circle`, or `square`, in sizes from `xs` to `l`
-   **Content:** a letter, number, or emoji inside the marker; letters and numbers take the `contentColor`, emoji keep their own colors
-   **Colors and shadows:** `innerColor`, `outerColor`, `shadow` from `none` to `strong`, and an `outline`

Size `xs` always renders as a small dot, whatever shape you choose.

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
  center: [14.425, 50.083],
  zoom: 13,
});

// Initial diverse markers loaded on the map (all draggable)
const initialMarkersData = [
  {
    lngLat: [14.415, 50.088],
    shape: "maptiler",
    size: "m",
    content: "A",
    contentColor: "#FFFFFF",
    innerColor: "#0070F3",
    outerColor: "#FFFFFF",
    shadow: "medium",
    title: "Marker A (pin with letter)",
  },
  {
    lngLat: [14.432, 50.089],
    shape: "bubble-circle",
    size: "l",
    content: "☕",
    contentColor: "#FFFFFF",
    innerColor: "#F59E0B",
    outerColor: "#FFFFFF",
    outline: true,
    shadow: "soft",
    title: "Café spot (bubble with emoji)",
  },
  {
    lngLat: [14.418, 50.076],
    shape: "square",
    size: "m",
    content: "⭐",
    contentColor: "#FFFFFF",
    innerColor: "#8B5CF6",
    outerColor: "#FFFFFF",
    shadow: "strong",
    title: "Star landmark (square with emoji)",
  },
  {
    lngLat: [14.438, 50.077],
    shape: "bubble-square",
    size: "m",
    content: "1",
    contentColor: "#FFFFFF",
    innerColor: "#10B981",
    outerColor: "#FFFFFF",
    outline: true,
    shadow: "medium",
    title: "Checkpoint 1 (bubble square)",
  },
  {
    lngLat: [14.425, 50.083],
    shape: "circle",
    size: "m",
    content: "🚀",
    contentColor: "#FFFFFF",
    innerColor: "#E11D48",
    outerColor: "#FFFFFF",
    shadow: "medium",
    title: "Center point (circle with emoji)",
  },
];

// Add the initial markers
initialMarkersData.forEach((item) => {
  const marker = new Marker({
    shape: item.shape,
    size: item.size,
    content: item.content,
    contentColor: item.contentColor,
    innerColor: item.innerColor,
    outerColor: item.outerColor,
    shadow: item.shadow,
    outline: item.outline ?? false,
    draggable: true,
  })
    .setLngLat(item.lngLat)
    .setPopup(
      new Popup({ offset: 30 }).setHTML(
        `<strong>${item.title}</strong><br>Shape: <code>${item.shape}</code> | Content: <code>${item.content}</code><br><em>Draggable marker</em>`,
      ),
    );

  map.addMarker(marker);
});

// Function to create a custom marker from panel inputs
function createMarkerFromPanel(lngLat) {
  const shape = document.getElementById("marker-shape").value;
  const size = document.getElementById("marker-size").value;
  const content = document.getElementById("marker-content").value || undefined;
  const innerColor = document.getElementById("marker-inner-color").value;
  const contentColor = document.getElementById("marker-content-color").value;
  const outerColor = document.getElementById("marker-outer-color").value;
  const shadow = document.getElementById("marker-shadow").value;
  const outline = document.getElementById("marker-outline").checked;

  const marker = new Marker({
    shape: shape,
    size: size,
    content: content,
    contentColor: contentColor,
    innerColor: innerColor,
    outerColor: outerColor,
    shadow: shadow,
    outline: outline,
    draggable: true,
  })
    .setLngLat(lngLat)
    .setPopup(
      new Popup({ offset: 30 }).setHTML(
        `<strong>Custom marker</strong><br>Shape: <code>${shape}</code> | Content: ${content ? `<code>${content}</code>` : "none"}<br><em>Draggable marker</em>`,
      ),
    );

  map.addMarker(marker);
  return marker;
}

// Create new draggable marker on button click
document.getElementById("btn-create").addEventListener("click", () => {
  const currentCenter = map.getCenter();
  const marker = createMarkerFromPanel(currentCenter);
  marker.togglePopup();
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Marker shapes, icons, and customization | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
  <div class="panel">
    <h3>Create marker</h3>
    <div class="form-row">
      <label for="marker-shape">Shape</label>
      <select id="marker-shape">
        <option value="maptiler" selected>Pin (maptiler)</option>
        <option value="bubble-circle">Bubble circle</option>
        <option value="bubble-square">Bubble square</option>
        <option value="circle">Circle</option>
        <option value="square">Square</option>
      </select>
    </div>

    <div class="form-row">
      <label for="marker-content">Content (text or emoji)</label>
      <input type="text" id="marker-content" value="🎯" maxlength="4" />
    </div>

    <div class="form-row">
      <label for="marker-size">Size</label>
      <select id="marker-size">
        <option value="xs">Extra small (xs)</option>
        <option value="s">Small (s)</option>
        <option value="m" selected>Medium (m)</option>
        <option value="l">Large (l)</option>
      </select>
    </div>

    <div class="form-row">
      <label for="marker-inner-color">Inner color</label>
      <input type="color" id="marker-inner-color" value="#0070F3" />
    </div>

    <div class="form-row">
      <label for="marker-content-color">Content color</label>
      <input type="color" id="marker-content-color" value="#FFFFFF" />
    </div>

    <div class="form-row">
      <label for="marker-outer-color">Outer color</label>
      <input type="color" id="marker-outer-color" value="#FFFFFF" />
    </div>

    <div class="form-row">
      <label for="marker-shadow">Shadow</label>
      <select id="marker-shadow">
        <option value="none">None</option>
        <option value="soft">Soft</option>
        <option value="medium" selected>Medium</option>
        <option value="strong">Strong</option>
      </select>
    </div>

    <div class="form-row checkbox-row">
      <label for="marker-outline">Outline</label>
      <input type="checkbox" id="marker-outline" checked />
    </div>

    <button id="btn-create">Create marker at center</button>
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
  padding: 12px 14px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.15);
  font-family:
    system-ui,
    -apple-system,
    sans-serif;
  font-size: 13px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  width: 240px;
}
.panel h3 {
  margin: 0 0 2px 0;
  font-size: 14px;
  color: #0f172a;
}
.form-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.form-row label {
  color: #475569;
  font-size: 12px;
  font-weight: 500;
}
.form-row select,
.form-row input[type="text"],
.form-row input[type="color"] {
  padding: 3px 6px;
  border: 1px solid #cbd5e1;
  border-radius: 4px;
  font-size: 12px;
  background: #f8fafc;
}
.form-row input[type="text"] {
  width: 90px;
}
.form-row input[type="color"] {
  width: 36px;
  height: 24px;
  padding: 1px;
  cursor: pointer;
}
.form-row.checkbox-row {
  justify-content: flex-start;
  gap: 10px;
}
.form-row.checkbox-row input {
  cursor: pointer;
}
#btn-create {
  background: #0070f3;
  color: #fff;
  border: none;
  border-radius: 6px;
  padding: 8px 12px;
  cursor: pointer;
  font-size: 13px;
  font-weight: 600;
  transition: background 0.2s;
  margin-top: 4px;
}
#btn-create:hover {
  background: #0051b3;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Marker shapes, icons, and customization</title>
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
        padding: 12px 14px;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.15);
        font-family:
          system-ui,
          -apple-system,
          sans-serif;
        font-size: 13px;
        display: flex;
        flex-direction: column;
        gap: 8px;
        width: 240px;
      }
      .panel h3 {
        margin: 0 0 2px 0;
        font-size: 14px;
        color: #0f172a;
      }
      .form-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
      }
      .form-row label {
        color: #475569;
        font-size: 12px;
        font-weight: 500;
      }
      .form-row select,
      .form-row input[type="text"],
      .form-row input[type="color"] {
        padding: 3px 6px;
        border: 1px solid #cbd5e1;
        border-radius: 4px;
        font-size: 12px;
        background: #f8fafc;
      }
      .form-row input[type="text"] {
        width: 90px;
      }
      .form-row input[type="color"] {
        width: 36px;
        height: 24px;
        padding: 1px;
        cursor: pointer;
      }
      .form-row.checkbox-row {
        justify-content: flex-start;
        gap: 10px;
      }
      .form-row.checkbox-row input {
        cursor: pointer;
      }
      #btn-create {
        background: #0070f3;
        color: #fff;
        border: none;
        border-radius: 6px;
        padding: 8px 12px;
        cursor: pointer;
        font-size: 13px;
        font-weight: 600;
        transition: background 0.2s;
        margin-top: 4px;
      }
      #btn-create:hover {
        background: #0051b3;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>
    <div class="panel">
      <h3>Create marker</h3>
      <div class="form-row">
        <label for="marker-shape">Shape</label>
        <select id="marker-shape">
          <option value="maptiler" selected>Pin (maptiler)</option>
          <option value="bubble-circle">Bubble circle</option>
          <option value="bubble-square">Bubble square</option>
          <option value="circle">Circle</option>
          <option value="square">Square</option>
        </select>
      </div>

      <div class="form-row">
        <label for="marker-content">Content (text or emoji)</label>
        <input type="text" id="marker-content" value="🎯" maxlength="4" />
      </div>

      <div class="form-row">
        <label for="marker-size">Size</label>
        <select id="marker-size">
          <option value="xs">Extra small (xs)</option>
          <option value="s">Small (s)</option>
          <option value="m" selected>Medium (m)</option>
          <option value="l">Large (l)</option>
        </select>
      </div>

      <div class="form-row">
        <label for="marker-inner-color">Inner color</label>
        <input type="color" id="marker-inner-color" value="#0070F3" />
      </div>

      <div class="form-row">
        <label for="marker-content-color">Content color</label>
        <input type="color" id="marker-content-color" value="#FFFFFF" />
      </div>

      <div class="form-row">
        <label for="marker-outer-color">Outer color</label>
        <input type="color" id="marker-outer-color" value="#FFFFFF" />
      </div>

      <div class="form-row">
        <label for="marker-shadow">Shadow</label>
        <select id="marker-shadow">
          <option value="none">None</option>
          <option value="soft">Soft</option>
          <option value="medium" selected>Medium</option>
          <option value="strong">Strong</option>
        </select>
      </div>

      <div class="form-row checkbox-row">
        <label for="marker-outline">Outline</label>
        <input type="checkbox" id="marker-outline" checked />
      </div>

      <button id="btn-create">Create marker at center</button>
    </div>

    <script type="module">
      import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";

      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";

      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS,
        center: [14.425, 50.083],
        zoom: 13,
      });

      // Initial diverse markers loaded on the map (all draggable)
      const initialMarkersData = [
        {
          lngLat: [14.415, 50.088],
          shape: "maptiler",
          size: "m",
          content: "A",
          contentColor: "#FFFFFF",
          innerColor: "#0070F3",
          outerColor: "#FFFFFF",
          shadow: "medium",
          title: "Marker A (pin with letter)",
        },
        {
          lngLat: [14.432, 50.089],
          shape: "bubble-circle",
          size: "l",
          content: "☕",
          contentColor: "#FFFFFF",
          innerColor: "#F59E0B",
          outerColor: "#FFFFFF",
          outline: true,
          shadow: "soft",
          title: "Café spot (bubble with emoji)",
        },
        {
          lngLat: [14.418, 50.076],
          shape: "square",
          size: "m",
          content: "⭐",
          contentColor: "#FFFFFF",
          innerColor: "#8B5CF6",
          outerColor: "#FFFFFF",
          shadow: "strong",
          title: "Star landmark (square with emoji)",
        },
        {
          lngLat: [14.438, 50.077],
          shape: "bubble-square",
          size: "m",
          content: "1",
          contentColor: "#FFFFFF",
          innerColor: "#10B981",
          outerColor: "#FFFFFF",
          outline: true,
          shadow: "medium",
          title: "Checkpoint 1 (bubble square)",
        },
        {
          lngLat: [14.425, 50.083],
          shape: "circle",
          size: "m",
          content: "🚀",
          contentColor: "#FFFFFF",
          innerColor: "#E11D48",
          outerColor: "#FFFFFF",
          shadow: "medium",
          title: "Center point (circle with emoji)",
        },
      ];

      // Add the initial markers
      initialMarkersData.forEach((item) => {
        const marker = new maptilersdk.Marker({
          shape: item.shape,
          size: item.size,
          content: item.content,
          contentColor: item.contentColor,
          innerColor: item.innerColor,
          outerColor: item.outerColor,
          shadow: item.shadow,
          outline: item.outline ?? false,
          draggable: true,
        })
          .setLngLat(item.lngLat)
          .setPopup(
            new maptilersdk.Popup({ offset: 30 }).setHTML(
              `<strong>${item.title}</strong><br>Shape: <code>${item.shape}</code> | Content: <code>${item.content}</code><br><em>Draggable marker</em>`,
            ),
          );

        map.addMarker(marker);
      });

      // Function to create a custom marker from panel inputs
      function createMarkerFromPanel(lngLat) {
        const shape = document.getElementById("marker-shape").value;
        const size = document.getElementById("marker-size").value;
        const content = document.getElementById("marker-content").value || undefined;
        const innerColor = document.getElementById("marker-inner-color").value;
        const contentColor = document.getElementById("marker-content-color").value;
        const outerColor = document.getElementById("marker-outer-color").value;
        const shadow = document.getElementById("marker-shadow").value;
        const outline = document.getElementById("marker-outline").checked;

        const marker = new maptilersdk.Marker({
          shape: shape,
          size: size,
          content: content,
          contentColor: contentColor,
          innerColor: innerColor,
          outerColor: outerColor,
          shadow: shadow,
          outline: outline,
          draggable: true,
        })
          .setLngLat(lngLat)
          .setPopup(
            new maptilersdk.Popup({ offset: 30 }).setHTML(
              `<strong>Custom marker</strong><br>Shape: <code>${shape}</code> | Content: ${content ? `<code>${content}</code>` : "none"}<br><em>Draggable marker</em>`,
            ),
          );

        map.addMarker(marker);
        return marker;
      }

      // Create new draggable marker on button click
      document.getElementById("btn-create").addEventListener("click", () => {
        const currentCenter = map.getCenter();
        const marker = createMarkerFromPanel(currentCenter);
        marker.togglePopup();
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

### [Marker animations and states](https://docs.maptiler.com/sdk-js/examples/marker-animation-states/)

Examples

Create animated markers with interactive UI states.

### [Marker collision management](https://docs.maptiler.com/sdk-js/examples/marker-collision-management/)

Examples

Hide or minimize overlapping markers based on their priority.

### [Customize routing control style](https://docs.maptiler.com/sdk-js/examples/routing-control-custom-style/)

Examples

Match the route planning panel and markers to your brand.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Marker](https://docs.maptiler.com/sdk-js/api/markers/#marker)
