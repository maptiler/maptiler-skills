# Source: https://docs.maptiler.com/sdk-js/examples/ip-disputed-borders/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to display disputed borders based on visitor's location | JavaScript maps SDK"
description: "This tutorial shows how to automatically change disputed borders according to your map visitor's location usign the MapTiler Geolocation API."
---

# How to display disputed borders based on visitor’s location

This tutorial shows how to automatically change disputed borders based on the geographical location of your map visitor’s location using the [MapTiler Geolocation API](https://docs.maptiler.com/cloud/api/geolocation/).

By following this tutorial, you will be able to dynamically adjust disputed borders based on the location of the person accessing the map on your application or according to the official policy of the country your visitor joined from. The MapTiler Geolocation API serves as a powerful tool in achieving this functionality.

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
          
       center: [75.503, 33.629], // starting position [lng, lat]
       zoom: 6, // starting zoom
          
     });
    ```
    
4.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
5.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
6.  Create the `showDisputedBorders` function. This function changes the filters of the disputed border layers to show or hide the borders depending on the country’s policy.
    
    ```js
    const showDisputedBorders = (map, country_code) => {
       /*You can uncomment the following line to force a country code to see the map boundaries changes. Use the country code you want to test.*/
       //country_code = "IN"; 
       const claimed_by_countries = ["RU", "UA", "XN", "AM", "XK", "IN", "PK", "CN", "NP", "BT", "TR", "SY", "PS", "IL", "SY", "ET", "EH", "SD", "SS", "KE"];
       if (!claimed_by_countries.includes(country_code)){ //if the country code is not in the list of disputed ones, do nothing and return
         return;
       }
       if ( map.getLayer("Disputed border")) {
         const boundary_disputed = map.getLayer("Disputed border");
         map.setFilter("Disputed border", [...boundary_disputed.filter, ["==", "claimed_by", country_code]]);
       }
     }
    ```
    
7.  Add event handler for map `load` event. You will add code to change disputed borders according to your map visitor’s location in this handler.
    
    ```js
    map.on('load', async () => {
        
     });
    ```
    
8.  Get the user’s IP country code and call the `showDisputedBorders` function.
    
    ```js
    map.on('load', async () => {
       const geolocationIP = await maptilersdk.geolocation.info();
       const {country_code} = geolocationIP;
       showDisputedBorders(map, country_code);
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
       <title>Display disputed borders based on visitor's view</title>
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
                
             center: [75.503, 33.629], // starting position [lng, lat]
             zoom: 6, // starting zoom
                
           });
       </script>
     </body>
     </html>
    ```
    
2.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
3.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
4.  Create the `showDisputedBorders` function. This function changes the filters of the disputed border layers to show or hide the borders depending on the country’s policy.
    
    ```js
    const showDisputedBorders = (map, country_code) => {
       /*You can uncomment the following line to force a country code to see the map boundaries changes. Use the country code you want to test.*/
       //country_code = "IN"; 
       const claimed_by_countries = ["RU", "UA", "XN", "AM", "XK", "IN", "PK", "CN", "NP", "BT", "TR", "SY", "PS", "IL", "SY", "ET", "EH", "SD", "SS", "KE"];
       if (!claimed_by_countries.includes(country_code)){ //if the country code is not in the list of disputed ones, do nothing and return
         return;
       }
       if ( map.getLayer("Disputed border")) {
         const boundary_disputed = map.getLayer("Disputed border");
         map.setFilter("Disputed border", [...boundary_disputed.filter, ["==", "claimed_by", country_code]]);
       }
     }
    ```
    
5.  Add event handler for map `load` event. You will add code to change disputed borders according to your map visitor’s location in this handler.
    
    ```js
    map.on('load', async () => {
        
     });
    ```
    
6.  Get the user’s IP country code and call the `showDisputedBorders` function.
    
    ```js
    map.on('load', async () => {
       const geolocationIP = await maptilersdk.geolocation.info();
       const {country_code} = geolocationIP;
       showDisputedBorders(map, country_code);
     });
    ```
    

### Complete source code

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Display disputed borders based on visitor's view</title>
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
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
      container: 'map', // container's id or the HTML element to render the map
      style: maptilersdk.MapStyle.STREETS,
      center: [75.503, 33.629], // starting position [lng, lat]
      zoom: 6, // starting zoom
    });

    const showDisputedBorders = (map, country_code) => {
      /*You can uncomment the following line to force a country code to see the map boundaries changes. Use the country code you want to test.*/
      //country_code = "IN"; 
      const claimed_by_countries = ["RU", "UA", "XN", "AM", "XK", "IN", "PK", "CN", "NP", "BT", "TR", "SY", "PS", "IL", "SY", "ET", "EH", "SD", "SS", "KE"];
      if (!claimed_by_countries.includes(country_code)){ //if the country code is not in the list of disputed ones, do nothing and return
        disputedLayers.forEach(layer => {
          const boundary_disputed = map.getLayer(layer);
          map.setFilter(layer, [...disputedLayersFilters[layer]]);
        });
        return;
      }
      if ( map.getLayer("Disputed border")) {
        disputedLayers.forEach(layer => {
          const boundary_disputed = map.getLayer(layer);
          map.setFilter(layer, [...disputedLayersFilters[layer], ["==", "claimed_by", country_code]]);
        });
      }
    }

    map.on('load', async () => {
      const geolocationIP = await maptilersdk.geolocation.info();
      const {country_code} = geolocationIP;
      showDisputedBorders(map, country_code);
    });
  </script>
</body>
</html>
```

## Learn more

Check out the tutorials [How to center map based on visitor’s location](https://docs.maptiler.com/sdk-js/examples/ip-center-map/), [How to change the map labels language based on visitor’s location](https://docs.maptiler.com/sdk-js/examples/ip-map-language/) and [How to display the cookies consent bar according to the visitor’s location](https://docs.maptiler.com/sdk-js/examples/ip-cookie-bar/).

Visit the [MapTiler Geolocation API](https://docs.maptiler.com/cloud/api/geolocation/) reference for Geolocation response object properties. Like for example, the name of the country, the city, etc.

Visit the [MapTiler Planet schema](https://docs.maptiler.com/schema/planet/#boundary) to know how it is organized into different thematic layers and which attribute and values each layer contains.

Learn more about [Disputed borders on your maps](https://docs.maptiler.com/guides/map-design/worldview/borders/)

Check out the [List of disputed border names and tags](https://docs.maptiler.com/guides/map-design/worldview/borders/)

## Related examples

### [Geolocate control (GPS)](https://docs.maptiler.com/sdk-js/examples/geolocate-control/)

Tutorials

Enable GPS location tracking using the geolocate map control.

### [Center map by IP](https://docs.maptiler.com/sdk-js/examples/ip-center-map/)

Tutorials

This tutorial shows how to center map based on the visitor's location using the MapTiler Geolocation API.

### [Map language by IP](https://docs.maptiler.com/sdk-js/examples/ip-map-language/)

Tutorials

This tutorial shows how to automatically change the map labels language based on visitor's location usign the MapTiler Geolocation API.

### [Center map by visitor’s country IP](https://docs.maptiler.com/sdk-js/examples/ip-country-map/)

Tutorials

This tutorial shows how to center map based on the visitor’s country bounds using the MapTiler Geolocation API.
