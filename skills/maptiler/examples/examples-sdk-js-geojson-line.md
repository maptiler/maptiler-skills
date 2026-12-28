# Source: https://docs.maptiler.com/sdk-js/examples/geojson-line/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Show line data from GeoJSON on the map | JavaScript maps SDK"
description: "Add a GeoJSON line overlay to the map application."
---

# Show line data from GeoJSON on the map

This step-by-step tutorial provides a detailed guide on how to incorporate a GeoJSON line overlay onto a map. The following steps will walk you through the process.

## NPM module setup

1.  Install the npm package.
    
    ```bash
    npm install --save @maptiler/sdk
    ```
    
2.  Include the CSS file.
    
    If you have a bundler that can handle CSS, you can `import` the CSS
    
    ```js
    import "@maptiler/sdk/dist/maptiler-sdk.css";
    ```
    
    or include it with a `<link />` in the head of the document via the CDN
    
    ```html
    <link href='https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css' rel='stylesheet' />
    ```
    
3.  Include the following code in your JavaScript file (Example: app.js).
    
    ```js
    import * as maptilersdk from '@maptiler/sdk';
    
     maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
     const map = new maptilersdk.Map({
       container: 'map', // container's id or the HTML element to render the map
       style: maptilersdk.MapStyle.OUTDOOR,
          
       center: [-110.75954, 43.72874], // starting position [lng, lat]
       zoom: 13.5, // starting zoom
          
     });
    ```
    
4.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
5.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
6.  Add event handler for map load event. You will add code to create a GeoJSON source and a vector layer in this handler.
    
    ```js
    map.on('load', async function() {
        
     });
    ```
    
7.  Create GeoJSON source. The following snippet creates GeoJSON source hosted on MapTiler (check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial). Publish the dataset and copy the link to the GeoJSON. Download the [Amphitheater Lake trail sample data](https://docs.maptiler.com/sdk-js/examples/geojson-line/Line_GeoJSON_example.geojson).
    
    ```js
    map.on('load', async function() {
         const geojson = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
         map.addSource('gps_tracks', {
             'type': 'geojson',
             'data': geojson
         });
     });
    ```
    
8.  Add the vector layer
    
    ```js
    map.addLayer({
         'id': 'grand_teton',
         'type': 'line',
         'source': 'gps_tracks',
         'layout': {},
         'paint': {
             'line-color': '#e11',
             'line-width': 4
         }
     });
    ```
    

## Basic JavaScript setup

1.  Copy the following code, paste it into your favorite text editor, and save it as a `.html` file.
    
    ```html
    <!DOCTYPE html>
     <html lang="en">
     <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Display a GeoJSON line layer</title>
       <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
       <style>
         body { margin: 0; padding: 0; }
         #map { position: absolute; top: 0; bottom: 0; width: 100%; }
       </style>
     </head>
     <body>
       <div id="map"></div>
       <script type="module">
           import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
           maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
           const map = new maptilersdk.Map({
             container: 'map', // container's id or the HTML element to render the map
             style: maptilersdk.MapStyle.OUTDOOR,
                
             center: [-110.75954, 43.72874], // starting position [lng, lat]
             zoom: 13.5, // starting zoom
                
           });
       </script>
     </body>
     </html>
    ```
    
2.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
3.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
4.  Add event handler for map load event. You will add code to create a GeoJSON source and a vector layer in this handler.
    
    ```js
    map.on('load', async function() {
        
     });
    ```
    
5.  Create GeoJSON source. The following snippet creates GeoJSON source hosted on MapTiler (check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial). Publish the dataset and copy the link to the GeoJSON. Download the [Amphitheater Lake trail sample data](https://docs.maptiler.com/sdk-js/examples/geojson-line/Line_GeoJSON_example.geojson).
    
    ```js
    map.on('load', async function() {
         const geojson = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
         map.addSource('gps_tracks', {
             'type': 'geojson',
             'data': geojson
         });
     });
    ```
    
6.  Add the vector layer
    
    ```js
    map.addLayer({
         'id': 'grand_teton',
         'type': 'line',
         'source': 'gps_tracks',
         'layout': {},
         'paint': {
             'line-color': '#e11',
             'line-width': 4
         }
     });
    ```
    

### Complete source code

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Display a GeoJSON Line Layer</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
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
  </style>
</head>
<body>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
      maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
      const map = new maptilersdk.Map({
        container: 'map',
        style: maptilersdk.MapStyle.OUTDOOR,
        center: [-110.75954, 43.72874], // [longitude, latitude]: longitude goes first
        zoom: 13.5,
      });
      // Add sources and layers in the load event: before it fires, the style isn't ready for them.
      map.on('load', async function() {
        // Load a dataset from your MapTiler account: replace the placeholder with your dataset ID.
        const geojson = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
        map.addSource('gps_tracks', {
          'type': 'geojson',
          'data': geojson
        });
        map.addLayer({
          'id': 'grand_teton',
          'type': 'line',
          'source': 'gps_tracks',
          'layout': {},
          'paint': {
            'line-color': '#e11',
            'line-width': 4
          }
        });
      });
  </script>
</body>
</html>
```

## Related examples

### [GeoJSON multiGeometry layer](https://docs.maptiler.com/sdk-js/examples/geojson-multigeometry/)

Tutorials

Add a GeoJSON MultiGeometry overlay to your map application.

### [Create a gradient line using an expression](https://docs.maptiler.com/sdk-js/examples/line-gradient/)

Examples

Use the line-gradient paint property and an expression to visualize distance from the starting point of a line.

### [Line layer (polyline helper)](https://docs.maptiler.com/sdk-js/examples/helper-polyline-minimal/)

Examples

Add minimal line layer using MapTiler polyline helper.

### [Add GeoJSON to AR maps](https://docs.maptiler.com/sdk-js/examples/ar-control-geojson-line/)

Examples

Display GeoJSON biking or hiking routes in AR maps.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Line](https://docs.maptiler.com/sdk-js/api/layers/#line)
-   [GeoJSON](https://docs.maptiler.com/sdk-js/api/sources/#geojsonsource)
