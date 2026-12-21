# Source: https://docs.maptiler.com/sdk-js/examples/default-marker/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Display simple marker on the map | JavaScript maps SDK"
description: "Learn how to add a default marker to your map."
---

# Display simple marker on the map

This comprehensive step-by-step tutorial provides a detailed explanation of how to incorporate a default Marker onto a map. By following this tutorial you will be able to create a map with a pin.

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
       style: maptilersdk.MapStyle.STREETS,
          
       center: [12.550343, 55.665957], // starting position [lng, lat]
       zoom: 9, // starting zoom
          
     });
    ```
    
4.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
5.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
6.  Create a new marker using the `.Marker()` constructor, set its coordinates with `.setLngLat()`, and add it to the map using `map.addMarker()`.
    
    ```js
    const marker = new maptilersdk.Marker()
       .setLngLat([12.550343, 55.665957]);
    
     map.addMarker(marker);
    ```
    

## Basic JavaScript setup

1.  Copy the following code, paste it into your favorite text editor, and save it as a `.html` file.
    
    ```html
    <!DOCTYPE html>
     <html lang="en">
     <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Display a marker</title>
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
             style: maptilersdk.MapStyle.STREETS,
                
             center: [12.550343, 55.665957], // starting position [lng, lat]
             zoom: 9, // starting zoom
                
           });
       </script>
     </body>
     </html>
    ```
    
2.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
3.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
4.  Create a new marker using the `.Marker()` constructor, set its coordinates with `.setLngLat()`, and add it to the map using `map.addMarker()`.
    
    ```js
    const marker = new maptilersdk.Marker()
       .setLngLat([12.550343, 55.665957]);
    
     map.addMarker(marker);
    ```
    

### Complete source code

```html
<!doctype html>
<html>

<head>
  <meta charset="utf-8" />
  <title>Display a marker</title>
  <meta name="viewport" content="initial-scale=1,maximum-scale=1,user-scalable=no" />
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
    // Set the key once: the SDK reads it for every style, tile, and service request.
    maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
    const map = new maptilersdk.Map({
      container: "map", // the element needs a height in CSS, or the map has no space to render
      style: maptilersdk.MapStyle.STREETS,
      center: [12.550343, 55.665957], // [longitude, latitude]: longitude goes first
      zoom: 9,
    });
    const marker = new maptilersdk.Marker().setLngLat([12.550343, 55.665957]);
    // Add markers through the map, not marker.addTo(map): only markers added with
    // map.addMarker() take part in collision handling and follow the style's colors.
    map.addMarker(marker);
  </script>
</body>

</html>
```

## Related examples

### [GeoJSON point layer](https://docs.maptiler.com/sdk-js/examples/geojson-point/)

Tutorials

Add a GeoJSON point overlay to your map application.

### [Add an icon to the map](https://docs.maptiler.com/sdk-js/examples/add-image/)

Examples

Add icons from external URLs to symbol map layers.

### [Attach a popup to a marker instance](https://docs.maptiler.com/sdk-js/examples/set-popup/)

Examples

Attach and display a popup to a map marker.

### [Add custom icon (PNG) to a point layer](https://docs.maptiler.com/sdk-js/examples/custom-points-icon-png/)

Examples

Display a point layer using custom PNG icons.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Marker](https://docs.maptiler.com/sdk-js/api/markers/#marker)
