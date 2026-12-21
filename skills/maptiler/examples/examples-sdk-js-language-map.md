# Source: https://docs.maptiler.com/sdk-js/examples/language-map/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to change the default map labels language | JavaScript maps SDK"
description: "This tutorial shows how to change the default map labels language."
---

# How to change the default map labels language

This tutorial shows how to change the default map labels language.

It explains the steps to change the language setting for the labels displayed on maps. By following these instructions, users can customize the language of map labels according to their preferences. This tutorial aims to assist users in personalizing their map experience by adjusting the language used for map labels.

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
          
       center: [11.78, 43.35], // starting position [lng, lat]
       zoom: 3.51, // starting zoom
          
     });
    ```
    
4.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
5.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
6.  Change the map language to Japanese. By default, if nothing is specified, the SDK uses the language defined in the browser. This corresponds to `maptilersdk.Language.AUTO`. If we want to change the default language of the map we must indicate the language in the sdk `config`.
    
    ```js
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
     maptilersdk.config.primaryLanguage = maptilersdk.Language.JAPANESE;
     const map = new maptilersdk.Map({
       container: 'map', // container's id or the HTML element in which MapLibre GL JS will render the map
       style: maptilersdk.MapStyle.STREETS,
       center: [11.78, 43.35], // starting position [lng, lat]
       zoom: 3.51, // starting zoom
     });
    ```
    
7.  Reload the page. Now you should see the map with the Japanese labels.
    
8.  Add event handler for map load event. You will add code to change the map language in this handler.
    
    ```js
    map.on('load', async function() {
        
     });
    ```
    
9.  Change the map language to French. The language generally depends on the style but we made it possible to easily update it with a single function and from a built-in list of languages.
    
    ```js
    map.on('load', async function() {
       map.setLanguage(maptilersdk.Language.FRENCH); 
     });
    ```
    
10.  Reload the page. Now you should see the map with the French labels.
     
11.  Change the map language to Arabic. Right-to-left languages, such as Arabic and Hebrew, are supported by default – there’s no need to install any plugin.
     
     ```js
     map.on('load', async function() {
        map.setLanguage(maptilersdk.Language.ARABIC); 
      });
     ```
     
12.  Reload the page. Now you should see the map with the Arabic labels.
     

## Basic JavaScript setup

1.  Copy the following code, paste it into your favorite text editor, and save it as a `.html` file.
    
    ```html
    <!DOCTYPE html>
     <html lang="en">
     <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Change the map labels language</title>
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
                
             center: [11.78, 43.35], // starting position [lng, lat]
             zoom: 3.51, // starting zoom
                
           });
       </script>
     </body>
     </html>
    ```
    
2.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
3.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
4.  Change the map language to Japanese. By default, if nothing is specified, the SDK uses the language defined in the browser. This corresponds to `maptilersdk.Language.AUTO`. If we want to change the default language of the map we must indicate the language in the sdk `config`.
    
    ```js
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
     maptilersdk.config.primaryLanguage = maptilersdk.Language.JAPANESE;
     const map = new maptilersdk.Map({
       container: 'map', // container's id or the HTML element in which MapLibre GL JS will render the map
       style: maptilersdk.MapStyle.STREETS,
       center: [11.78, 43.35], // starting position [lng, lat]
       zoom: 3.51, // starting zoom
     });
    ```
    
5.  Reload the page. Now you should see the map with the Japanese labels.
    
6.  Add event handler for map load event. You will add code to change the map language in this handler.
    
    ```js
    map.on('load', async function() {
        
     });
    ```
    
7.  Change the map language to French. The language generally depends on the style but we made it possible to easily update it with a single function and from a built-in list of languages.
    
    ```js
    map.on('load', async function() {
       map.setLanguage(maptilersdk.Language.FRENCH); 
     });
    ```
    
8.  Reload the page. Now you should see the map with the French labels.
    
9.  Change the map language to Arabic. Right-to-left languages, such as Arabic and Hebrew, are supported by default – there’s no need to install any plugin.
    
    ```js
    map.on('load', async function() {
       map.setLanguage(maptilersdk.Language.ARABIC); 
     });
    ```
    
10.  Reload the page. Now you should see the map with the Arabic labels.
     

### Complete source code

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Change the map labels language</title>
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
    maptilersdk.config.primaryLanguage = maptilersdk.Language.JAPANESE;
    const map = new maptilersdk.Map({
      container: 'map', // container's id or the HTML element to render the map
      style: maptilersdk.MapStyle.STREETS,
      center: [11.78, 43.35], // starting position [lng, lat]
      zoom: 3.51, // starting zoom
    });
    map.on('load', async function() {
      map.setLanguage(maptilersdk.Language.ARABIC);   
    });
  </script>
</body>

</html>
```

## Learn more

Check out the tutorials [How to change the map labels language based on visitor’s location](https://docs.maptiler.com/sdk-js/examples/ip-map-language/) and [Display and style rich text labels](https://docs.maptiler.com/sdk-js/examples/display-and-style-rich-text-labels/) to learn how to change the map labels language.

## Related examples

### [Map language by IP](https://docs.maptiler.com/sdk-js/examples/ip-map-language/)

Tutorials

This tutorial shows how to automatically change the map labels language based on visitor's location usign the MapTiler Geolocation API.

### [Geocoding language](https://docs.maptiler.com/sdk-js/examples/geocoding-language/)

Examples

Specify languages for geocoding response text and query weighting.

### [Display and style rich text labels](https://docs.maptiler.com/sdk-js/examples/display-and-style-rich-text-labels/)

Examples

Display multilingual rich text labels using format expressions.

### [Change a map's language](https://docs.maptiler.com/sdk-js/examples/language-switch/)

Examples

Use setLanguage function to switch languages dynamically.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Languages](https://docs.maptiler.com/sdk-js/api/languages/)
