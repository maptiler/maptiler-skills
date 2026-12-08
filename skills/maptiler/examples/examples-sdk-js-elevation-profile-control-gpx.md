# Source: https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-gpx/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to display GPX track elevation profile | Elevation profile control | JavaScript maps SDK"
description: "Display the elevation profile of any GPX track."
---

# How to display GPX track elevation profile

The elevation profile control for MapTiler SDK is a super easy way to show the elevation profile of any GPX (GPS) trace or GeoJSON. By utilizing elevation data from MapTiler, this feature allows you to effortlessly showcase the elevation profile of your hiking routes, bicycle routes, trail runs, and more.

Following this step-by-step example, you can easily view the profile of various activities.

**Drag and drop** a GPX file onto the map to view your track profile.

1.  Install the npm package.

```bash
npm install --save @maptiler/sdk @maptiler/elevation-profile-control
```

1.  Create the map style. Add the map style to your stylesheet. The div must have a non-zero height.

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
import { config, Map, helpers, MapStyle } from '@maptiler/sdk';
    
    config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new Map({
        container: 'map', // container's id or the HTML element in which SDK will render the map
        style: MapStyle.OUTDOOR,
        center: [7.6011, 45.9078], // starting position [lng, lat]
        zoom: 11.39 // starting zoom
    });
```

1.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
2.  We are going to define some variables that we will use later in the tutorial.
    

```js
let polyline, epc, marker;
```

1.  Add a GPX trace to the map. You can use a GPX directly from a URL or upload your GPX to the MapTiler. Check out the [How to edit your data in MapTiler](https://docs.maptiler.com/guides/vector-data-editor/) tutorial. Download the [Cervinia Valtournenche mountain bike sample data](https://docs.maptiler.com/sdk-js/assets/cervinia-valtournenche.gpx)

```js
map.on('load', async () => {

      polyline = await helpers.addPolyline(map, {
        data: 'https://docs.maptiler.com/sdk-js/assets/cervinia-valtournenche.gpx', //from a URL or a MapTiler Data UUID
        lineColor: '#66f',
        lineWidth: 4, 
        outline: true, 
        outlineWidth: 2
      });

    });
```

1.  Add the `Marker` object to the `@maptiler/sdk` import.

```js
import { config, Map, helpers, MapStyle, Marker } from '@maptiler/sdk';
```

1.  Create a marker and add it to the map. We will use this marker to display the location of the elevation profile cursor with the position of the marker on the map.

```js
map.on('load', async () => {

      polyline = await helpers.addPolyline(map, {
        data: 'https://docs.maptiler.com/sdk-js/assets/cervinia-valtournenche.gpx', //from a URL or a MapTiler Data UUID
        lineColor: '#66f', 
        lineWidth: 4, 
        outline: true, 
        outlineWidth: 2
      });

      marker = new Marker({
        outerColor: "#fff",
        contentColor: "#fff",
        innerColor: "#66f"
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
map.on('load', async () => {

      polyline = await helpers.addPolyline(map, {
        data: 'https://docs.maptiler.com/sdk-js/assets/cervinia-valtournenche.gpx', //from a URL or a MapTiler Data UUID
        lineColor: '#66f', 
        lineWidth: 4, 
        outline: true, 
        outlineWidth: 2
      });

      marker = new Marker({
        outerColor: "#fff",
        contentColor: "#fff",
        innerColor: "#66f"
      })
        .setLngLat([0, 0]);
      map.addMarker(marker);

      // Create an instance
      epc = new ElevationProfileControl({
        container: "profileContainer",
        visible: true,
        showButton: false,
        profileLineColor: "#66f",
        profileBackgroundColor: "#a103fc11",
        displayTooltip: true,
        onMove: (data) => {
          marker.setLngLat(data.position)
        },
      });

      // Add it to your map
      map.addControl(epc);

      // Add some data (from a URL or a MapTiler Data UUID)
      const sourceObject = map.getSource(polyline.polylineSourceId);
      epc.setData(sourceObject._data);

      moveMarkerToGPXStart(sourceObject._data);

    });
```

1.  Move the Marker to the GPX start point

```js
function moveMarkerToGPXStart(data) {
      marker.setLngLat(data.features[0].geometry.coordinates[0])
    }
```

1.  Let’s add some styling to the profile control to see the track profile on the map along with your GPS track.

```css
#profileContainer {
      background:#fff;
      width: 50vw;
      height: 200px;
      margin-top: 20px;
      position: absolute;
      bottom: 10px;
      opacity: 0.9;
    }
```

1.  With these steps, you have your map where the GPX track is shown with its elevation profile. In the following steps, we will see how to add the functionality of dragging and dropping a GPX file on the map to view the new track along with its profile.
    
2.  Use the [HTML Drag and Drop API](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API) to drag a file onto our map.
    

```js
document.getElementById('map').addEventListener('drop', function(ev) {
        ev.preventDefault();

        if (ev.dataTransfer.files) {
          // Use DataTransfer interface to access the file(s)
          [...ev.dataTransfer.files].forEach((file, i) => {
            readGPXFile(file);
          });
        } else {
          // Use DataTransferItemList interface to access the file(s)
          [...ev.dataTransfer.items].forEach((item, i) => {
            // If dropped items aren't files, reject them
            if (item.kind === "file") {
              const file = item.getAsFile();
              readGPXFile(file);
            }
          });
        }
      });
      document.getElementById('map').addEventListener('dragover', function(ev) {
        ev.preventDefault();
      });
```

1.  Add the `gpx` function and the `LngLatBounds` object to the `@maptiler/sdk` import.

```js
import { config, Map, helpers, MapStyle, Marker, gpx, LngLatBounds } from '@maptiler/sdk';
```

1.  Read the GPX file data. To read the content of the file in the browser without having to upload it to any server, we will use the [FileReader object](https://developer.mozilla.org/en-US/docs/Web/API/FileReader).

```js
function readGPXFile(file){
      if (file.name.split('.').pop().toLowerCase() !== 'gpx') {
        return;
      }
      const reader = new FileReader();
      reader.onload = function (event) {
        const sourceObject = map.getSource(polyline.polylineSourceId);
        sourceObject.setData(gpx(event.target.result));

        epc.setData(sourceObject._data);
        fitToDataBounds(sourceObject._data);
      };
      reader.readAsText(file, 'UTF-8');
    }
```

1.  Adjust the map view to the newly loaded track and move the marker to the track start point.

```js
function fitToDataBounds(data) {
      // Geographic coordinates of the LineString
      const coordinates = data.features[0].geometry.coordinates;

      // Pass the first coordinates in the LineString to `lngLatBounds` &
      // wrap each coordinate pair in `extend` to include them in the bounds
      // result. A variation of this technique could be applied to zooming
      // to the bounds of multiple Points or Polygon geomteries - it just
      // requires wrapping all the coordinates with the extend method.
      const bounds = coordinates.reduce((bounds, coord) => {
          return bounds.extend(coord);
      }, new LngLatBounds(coordinates[0], coordinates[0]));

      map.fitBounds(bounds, {
        padding: 20
      });
      moveMarkerToGPXStart(data);
    }
```

### Complete source code

```html
import "@maptiler/sdk/dist/maptiler-sdk.css";
import { config, Map, helpers, MapStyle, Marker, gpx, LngLatBounds } from "@maptiler/sdk";
import { ElevationProfileControl } from "@maptiler/elevation-profile-control";

config.apiKey = "YOUR_MAPTILER_API_KEY";

let polyline, epc, marker;

const map = new Map({
  container: "map", // container's id or the HTML element in which SDK will render the map
  center: [7.6011, 45.9078], // starting position [lng, lat]
  zoom: 11.39, // starting zoom
  style: MapStyle.OUTDOOR,
});

map.on("load", async () => {
  polyline = await helpers.addPolyline(map, {
    data: "YOUR_MAPTILER_DATASET_ID_HERE",
    lineColor: "#66f",
    lineWidth: 4,
    outline: true,
    outlineWidth: 2,
  });

  marker = new Marker({
    outerColor: "#fff",
    contentColor: "#fff",
    innerColor: "#66f",
  }).setLngLat([0, 0]);
  map.addMarker(marker);

  // Create an instance (with no options)
  epc = new ElevationProfileControl({
    container: "profileContainer",
    visible: true,
    showButton: false,
    profileLineColor: "#66f",
    profileBackgroundColor: "#a103fc11",
    displayTooltip: true,
    onMove: (data) => {
      marker.setLngLat(data.position);
    },
  });

  // Add it to your map
  map.addControl(epc);

  // Add some data (from a URL or a MapTiler Data UUID)
  const sourceObject = map.getSource(polyline.polylineSourceId);
  epc.setData(sourceObject._data);

  moveMarkerToGPXStart(sourceObject._data);
});

function fitToDataBounds(data) {
  // Geographic coordinates of the LineString
  const coordinates = data.features[0].geometry.coordinates;

  // Pass the first coordinates in the LineString to `lngLatBounds` &
  // wrap each coordinate pair in `extend` to include them in the bounds
  // result. A variation of this technique could be applied to zooming
  // to the bounds of multiple Points or Polygon geomteries - it just
  // requires wrapping all the coordinates with the extend method.
  const bounds = coordinates.reduce(
    (bounds, coord) => {
      return bounds.extend(coord);
    },
    new LngLatBounds(coordinates[0], coordinates[0]),
  );

  map.fitBounds(bounds, {
    padding: 20,
  });
  moveMarkerToGPXStart(data);
}

function moveMarkerToGPXStart(data) {
  marker.setLngLat(data.features[0].geometry.coordinates[0]);
}

function readGPXFile(file) {
  if (file.name.split(".").pop().toLowerCase() !== "gpx") {
    return;
  }
  const reader = new FileReader();
  reader.onload = function (event) {
    const sourceObject = map.getSource(polyline.polylineSourceId);
    sourceObject.setData(gpx(event.target.result));

    epc.setData(sourceObject._data);
    fitToDataBounds(sourceObject._data);
  };
  reader.readAsText(file, "UTF-8");
}
```

## Learn more

You can also use elevation control via CDN. See the [Elevation profile control](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-simple/) example to use it as a **CDN** instead of an NPM module.

## Related examples

### [Add a GPX Line layer (polyline helper)](https://docs.maptiler.com/sdk-js/examples/helper-polyline-gpx/)

Examples

Add GPX line layer using MapTiler polyline helper.

### [Show trace position Elevation profile control](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-marker/)

Examples

Synchronize a moving map marker with elevation profile cursor.

### [Customize Elevation profile control](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-customized/)

Examples

Customize the MapTiler SDK elevation profile control interface.

### [3D terrain map](https://docs.maptiler.com/sdk-js/examples/3d-map/)

Tutorials

Create and display 3D terrain maps on web pages.
