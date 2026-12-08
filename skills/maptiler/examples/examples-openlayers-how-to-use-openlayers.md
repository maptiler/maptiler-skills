# Source: https://docs.maptiler.com/openlayers/examples/how-to-use-openlayers/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to use OpenLayers | Openlayers"
description: "Create and display OpenLayers maps on web pages."
---

# How to use OpenLayers

This Step-by-Step tutorial shows how to create an OpenLayers map and display it on a web page using MapTiler.

By following these steps, you will be able to harness the power of MapTiler to effortlessly integrate stunning map visuals and functionality into your web applications. Experiment with different map styles, customizations, and functionalities to create an exceptional mapping experience for your web application users.

1.  Create a basic HTML file.
    
    ```html
    <!DOCTYPE html>
       <html lang="en">
       <head>
         <meta charset="UTF-8">
         <meta name="viewport" content="width=device-width, initial-scale=1.0">
         <title>Display a map</title>
         <style>
           body {
             margin: 0;
             padding: 0;
           }
         </style>
       </head>
       <body>
    
       </body>
       <script>
    
       </script>
       </html>
    ```
    
2.  Include the OpenLayers JavaScript and CSS files in the `<head>` of your HTML file.
    
    ```html
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/ol@v10.1.0/ol.css">
      <script src="https://cdn.jsdelivr.net/npm/ol@v10.1.0/dist/ol.js"></script>
      <style>
    ```
    
3.  Create a `<div>` element with a certain id where you want your map to be.
    
    Add `<div>` tag into your page. This div will be the container where the map will be loaded.
    
    ```html
    <body>
         <div id="map"></div>
       </body>
    ```
    
4.  The div must have non-zero height. Go to the head style section and copy the following lines:
    

```css
#map {
    position: absolute;
    top: 0;
    bottom: 0;
    width: 100%;
}
```

1.  Finally, load the map with the style. Go back to the body script section and white:
    
    ```
    <pre class="line-numbers" data-start="27" data-line-offset="26" data-line="27-46"><code class="language-js">
    const key = 'YOUR_MAPTILER_API_KEY';
    const source = new ol.source.TileJSON({
      url: `https://api.maptiler.com/maps/streets-v4/tiles.json?key=${key}`,
      tileSize: 512,
      crossOrigin: 'anonymous'
    });
    
    const map = new ol.Map({
      layers: [
        new ol.layer.Tile({
          source: source
        })
      ],
      target: 'map',
      view: new ol.View({
        constrainResolution: true,
        center: ol.proj.fromLonLat([16.62662018, 49.2125578]),
        zoom: 14
      })
    });
    </code></pre>
    ```
    
    </div>
    

1.  Install the npm package.
    
    ```bash
    npm install --save ol
    ```
    
2.  Create the map style. Add the map style to your stylesheet. The div must have non-zero height.
    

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
    
2.  Include the CSS file.
    
    If you have a bundler that can handle CSS, you can import the CSS from ol/ol.css.
    
    ```js
    import 'ol/ol.css';
    ```
    
    Note
    
    Including the CSS file using a `<link>` in the head of the document via the CDN is the easiest way.
    
    ```html
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/ol@v10.1.0/dist/ol.js" />
    ```
    
3.  Include the following code in your JavaScript file (Example: main.js).
    
    ```
    <pre class="line-numbers"><code class="language-js"></code></pre>
    ```
    
    </div>
    

1.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.

1.  Create an attribution control that is not collapsible so that it is always visible.
    
    ```js
    const key = 'YOUR_MAPTILER_API_KEY';
     const source = new ol.source.TileJSON({
       url: `https://api.maptiler.com/maps/streets-v4/tiles.json?key=${key}`,
       tileSize: 512,
       crossOrigin: 'anonymous'
     });
    
     const attribution = new ol.control.Attribution({
       collapsible: false,
     });
    
     const map = new ol.Map({
       layers: [
         new ol.layer.Tile({
           source: source
         })
       ],
       target: 'map',
       view: new ol.View({
         constrainResolution: true,
         center: ol.proj.fromLonLat([16.62662018, 49.2125578]),
         zoom: 14
       })
     });
    ```
    
2.  Add the new attribution control to the map. We will modify the default controls on the map so that the attribution is always visible using the non-collapsible attribution control.
    

```js
const map = new ol.Map({
  layers: [
    new ol.layer.Tile({
      source: source
    })
  ],
  controls: ol.control.defaults.defaults({attribution: false}).extend([attribution]),
  target: 'map',
  view: new ol.View({
    constrainResolution: true,
    center: ol.proj.fromLonLat([16.62662018, 49.2125578]),
    zoom: 14
  })
});
```

### Complete source code

```html
<html>

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Display a map</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/ol@v10.1.0/ol.css">
  <script src="https://cdn.jsdelivr.net/npm/ol@v10.1.0/dist/ol.js"></script>
  <style>
    body {
      margin: 0;
      padding: 0;
    }

    #map {
      position: absolute;
      top: 0;
      right: 0;
      bottom: 0;
      left: 0;
    }
  </style>
</head>

<body>
  <div id="map"></div>
  <script>
    const key = 'YOUR_MAPTILER_API_KEY';

    const attribution = new ol.control.Attribution({
      collapsible: false,
    });

    const source = new ol.source.TileJSON({
      url: `https://api.maptiler.com/maps/streets-v4/tiles.json?key=${key}`,
      tileSize: 512,
      crossOrigin: 'anonymous'
    });

    const map = new ol.Map({
      layers: [
        new ol.layer.Tile({
          source: source
        })
      ],
      controls: ol.control.defaults.defaults({ attribution: false }).extend([attribution]),
      target: 'map',
      view: new ol.View({
        constrainResolution: true,
        center: ol.proj.fromLonLat([16.62662018, 49.2125578]),
        zoom: 14
      })
    });
  </script>
</body>

</html>
```

1.  Import the attribution control module
    
    ```js
    import Map from 'ol/Map.js';
     import View from 'ol/View.js';
     import TileLayer from 'ol/layer/Tile.js';
     import TileJSON from 'ol/source/TileJSON.js';
     import Attribution from 'ol/control/Attribution.js';
     import { defaults as defaultControls } from 'ol/control/defaults.js';
     import { fromLonLat } from 'ol/proj.js';
    ```
    
2.  Create an attribution control that is not collapsible so that it is always visible.
    

```js
const key = 'YOUR_MAPTILER_API_KEY';

const attribution = new Attribution({
  collapsible: false,
});

const source = new TileJSON({
  url: `https://api.maptiler.com/maps/streets-v4/tiles.json?key=${key}`, // source URL
  tileSize: 512,
  crossOrigin: 'anonymous'
});

const map = new Map({
  layers: [
    new TileLayer({
      source: source
    })
  ],
  target: 'map',
  view: new View({
    constrainResolution: true,
    center: fromLonLat([16.62662018, 49.2125578]), // starting position [lng, lat]
    zoom: 14 // starting zoom
  })
});
```

1.  Add the new attribution control to the map. We will modify the default controls on the map so that the attribution is always visible using the non-collapsible attribution control.

```js
const map = new Map({
  layers: [
    new TileLayer({
      source: source
    })
  ],
  controls: defaultControls({attribution: false}).extend([attribution]),
  target: 'map',
  view: new View({
    constrainResolution: true,
    center: fromLonLat([16.62662018, 49.2125578]), // starting position [lng, lat]
    zoom: 14 // starting zoom
  })
});
```

### Complete source code

```bash
npm install --save ol
```

#### main.js

```js
import Map from 'ol/Map.js';
import View from 'ol/View.js';
import TileLayer from 'ol/layer/Tile.js';
import TileJSON from 'ol/source/TileJSON.js';
import Attribution from 'ol/control/Attribution.js';
import { defaults as defaultControls } from 'ol/control/defaults.js';
import { fromLonLat } from 'ol/proj.js';
import 'ol/ol.css';

const key = 'YOUR_MAPTILER_API_KEY';

const attribution = new Attribution({
  collapsible: false,
});

const source = new TileJSON({
  url: `https://api.maptiler.com/maps/streets-v4/tiles.json?key=${key}`,
  tileSize: 512,
  crossOrigin: 'anonymous'
});

const map = new Map({
  layers: [
    new TileLayer({
      source: source
    })
  ],
  controls: defaultControls({attribution: false}).extend([attribution]),
  target: 'map',
  view: new View({
    constrainResolution: true,
    center: fromLonLat([16.62662018, 49.2125578]),
    zoom: 14
  })
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>How to use OpenLayers | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div id="map"></div>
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
  right: 0; 
  bottom: 0; 
  left: 0;
}
```

## Learn more

There are two ways to use MapTiler maps in OpenLayers:

-   [Raster tiles](https://docs.maptiler.com/openlayers/examples/raster-tiles-in-openlayers)
-   [Vector tiles](https://docs.maptiler.com/openlayers/examples/vector-tiles-in-openlayers)

If you do not know the difference between Raster and Vector or you have doubts about which format is better for you, consult the article [Raster vs Vector Map Tiles: What Is the Difference Between the Two Data Types?](https://docs.maptiler.com/guides/how-maps-work/raster-vector-tiles/)

## Related examples

### [Get started](https://docs.maptiler.com/openlayers/examples/get-started/)

Tutorials

Quickly display your first map with OpenLayers.

### [Display Marker](https://docs.maptiler.com/openlayers/examples/default-marker/)

Tutorials

Add the default marker to your map using OpenLayers.
