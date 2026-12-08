# Source: https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-customized/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Customize Elevation profile control | Elevation profile control | JavaScript maps SDK"
description: "Customize the MapTiler SDK elevation profile control interface."
---

# Customize Elevation profile control

The elevation profile control for MapTiler SDK provides various options for customization, allowing users to choose between metric and imperial units. With built-in defaults, the control effortlessly achieves a visually appealing appearance. Furthermore, it offers a wide range of customization features, including styling options, the ability to define a class for the container, and even the option to display the control in a separate container outside the map.

To demonstrate this, we will utilize specific styling options to personalize the control and create it within its dedicated container located outside the map.

1.  Install the npm package.

```bash
npm install --save @maptiler/sdk @maptiler/elevation-profile-control
```

1.  Create the map style. Add the map style to your stylesheet. The div must have non-zero height.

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

    #profileContainer {
      background: #252525;
      width: 50vw;
      height: 200px;
      margin-top: 20px;
      position: absolute;
      bottom: 10px;
    }
```

1.  Create a `<div>` element with a certain id where you want your map to be.
    
    Add `<div>` tag into your page. This div will be the container where the map will be loaded.
    

```html
<div id="map"></div>
```

1.  Create a `<div>` element with a certain id where you want your control to be.
    
    Add `<div>` tag into your page. This div will be the container where the control will be loaded.
    

```html
<div id="profileContainer"></div>
```

1.  Include the CSS file.
    
    If you have a bundler that can handle CSS, you can import the CSS from @maptiler/sdk/dist/maptiler-sdk.css.
    

```js
import '@maptiler/sdk/dist/maptiler-sdk.css';
```

```
<div class="markdown-alert markdown-alert-note" markdown="1">
<p class="markdown-alert-title">Note</p>
Including the CSS file using a `<link>` in the head of the document via the CDN is the easiest way.

<pre class="language-html" style="position: relative;" markdown="0"><code class="language-html">
&lt;link href=&#39;https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css&#39; rel=&#39;stylesheet&#39; /&gt; </code></pre>

</div>
```

1.  Load the map with the style. Include the following code in your JavaScript.

```js
import { config, Map, helpers, Marker, MapStyle } from '@maptiler/sdk';
    
    config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new Map({
        container: 'map', // container's id or the HTML element in which SDK will render the map
        style: MapStyle.BACKDROP.DARK,
        center: [0.57705, 42.68311], // starting position [lng, lat]
        zoom: 12.22 // starting zoom
    });
```

1.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
2.  Add a GeoJSON trace to the map. Check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial. Download the [Maupas Peak hiking sample data](https://docs.maptiler.com/sdk-js/assets/my_trace.geojson)
    

```js
map.on('load', () => {

      helpers.addPolyline(map, {
        data: YOUR_MAPTILER_DATASET_ID_HERE, //from a URL or a MapTiler Data UUID
        lineColor: '#a103fc', 
        outline: true, 
        outlineWidth: 1.5
      });

    });
```

1.  Create a marker and add it to the map.

```js
map.on('load', () => {

      helpers.addPolyline(map, {
        data: YOUR_MAPTILER_DATASET_ID_HERE, //from a URL or a MapTiler Data UUID
        lineColor: '#a103fc', 
        outline: true, 
        outlineWidth: 1.5
      });

      const marker = new Marker({
        outerColor: "#a103fc",
        contentColor: "#a103fc",
      })
        .setLngLat([0, 0]);
      map.addMarker(marker);

    });
```

1.  Import the MapTiler elevation profile control

```js
import { ElevationProfileControl } from "@maptiler/elevation-profile-control";
```

1.  Instantiate the control and add it to a `Map` instance, most likely inside a _map_ `"load"` event callback

```js
map.on('load', () => {

      helpers.addPolyline(map, {
        data: YOUR_MAPTILER_DATASET_ID_HERE, 
        lineColor: '#66f', 
        lineWidth: 4, 
        outline: true, 
        outlineWidth: 2
      });

      const marker = new Marker({
        outerColor: "#a103fc",
        contentColor: "#a103fc",
      })
        .setLngLat([0, 0]);
      map.addMarker(marker);

      // Create an instance (with the customize options)
      const epc = new ElevationProfileControl({
        container: "profileContainer",
        visible: true,
        showButton: false,
        labelColor: "#FFF6",
        elevationGridColor: "#FFF1",
        tooltipTextColor: "#000b",
        tooltipBackgroundColor: "#eeea",
        profileLineColor: "#a103fc",
        profileBackgroundColor: "#a103fc11",
        crosshairColor: "#66f5",
        displayTooltip: true,
        unit: "imperial",
        onMove: (data) => {
          marker.setLngLat(data.position)
        },
      });

      // Add it to your map
      map.addControl(epc);

      // Add some data (from a URL or a MapTiler Data UUID)
      epc.setData('YOUR_MAPTILER_DATASET_ID_HERE');

    });
```

### Complete source code

```html
import "@maptiler/sdk/dist/maptiler-sdk.css";
import { config, Map, helpers, Marker, MapStyle } from "@maptiler/sdk";
import { ElevationProfileControl } from "@maptiler/elevation-profile-control";

config.apiKey = "YOUR_MAPTILER_API_KEY";

const map = new Map({
  container: "map", // container's id or the HTML element in which SDK will render the map
  center: [0.57705, 42.68311],
  zoom: 12.22,
  style: MapStyle.BACKDROP.DARK,
});

map.on("load", () => {
  helpers.addPolyline(map, {
    data: "YOUR_MAPTILER_DATASET_ID_HERE",
    lineColor: "#a103fc",
    outline: true,
    outlineWidth: 1.5,
  });

  const marker = new Marker({
    outerColor: "#a103fc",
    contentColor: "#a103fc",
  }).setLngLat([0, 0]);
  map.addMarker(marker);

  // Create an instance (with the customize options)
  const epc = new ElevationProfileControl({
    container: "profileContainer",
    visible: true,
    showButton: false,
    labelColor: "#FFF6",
    elevationGridColor: "#FFF1",
    tooltipTextColor: "#000b",
    tooltipBackgroundColor: "#eeea",
    profileLineColor: "#a103fc",
    profileBackgroundColor: "#a103fc11",
    crosshairColor: "#66f5",
    displayTooltip: true,
    unit: "imperial",
    onMove: (data) => {
      marker.setLngLat(data.position);
    },
  });

  // Add it to your map
  map.addControl(epc);

  // Add some data (from a URL or a MapTiler Data UUID)
  epc.setData("YOUR_MAPTILER_DATASET_ID_HERE");
});
```

## Learn more

You can also use elevation control via CDN. See the [Elevation profile control](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-simple/) example to use it as a **CDN** instead of an NPM module.

## Related examples

### [Zoomed section Elevation profile control](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-zoomed-section/)

Examples

Display a zoomed-in section on the elevation profile.

### [Show trace position Elevation profile control](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-marker/)

Examples

Synchronize a moving map marker with elevation profile cursor.

### [Add elevation profile control](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-simple/)

Examples

Show elevation profiles for GeoJSON traces using MapTiler.

### [3D terrain map](https://docs.maptiler.com/sdk-js/examples/3d-map/)

Tutorials

Create and display 3D terrain maps on web pages.
