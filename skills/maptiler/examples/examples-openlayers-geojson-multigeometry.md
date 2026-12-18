# Source: https://docs.maptiler.com/openlayers/examples/geojson-multigeometry/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Show MultiGeometry data from GeoJSON on the Map with OpenLayers | Openlayers"
description: "Display MultiGeometry GeoJSON data on map using OpenLayers."
---

# Show MultiGeometry data from GeoJSON on the Map with OpenLayers

This tutorial shows how to add a MultiGeometry GeoJSON overlay to the map using OpenLayers.

1.  Copy the following code, paste it into your favorite text editor, and save it as a `.html` file.
    
    ```html
    <!DOCTYPE html>
     <html>
       <head>
         <meta name="viewport" content="initial-scale=1,maximum-scale=1,user-scalable=no" />
         <title>Display a GeoJSON MultiGeometry Layer</title>
         <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/ol@v10.1.0/ol.css">
         <script src="https://cdn.jsdelivr.net/npm/ol@v10.1.0/dist/ol.js"></script>
         <style>
           #map {position: absolute; top: 0; right: 0; bottom: 0; left: 0;}
         </style>
       </head>
       <body>
         <div id="map">
           <a href="https://www.maptiler.com" style="position:absolute;left:10px;bottom:10px;z-index:999;"><img src="https://api.maptiler.com/resources/logo.svg" alt="MapTiler logo"></a>
         </div>
         <script>
           const key = 'YOUR_MAPTILER_API_KEY';
    
           const attribution = new ol.control.Attribution({
             collapsible: false,
           });
    
           const source = new ol.source.TileJSON({
             url: `https://api.maptiler.com/maps/streets-v4/tiles.json?key=${key}`, // source URL
             tileSize: 512,
             crossOrigin: 'anonymous'
           });
    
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
               center: ol.proj.fromLonLat([-43.206091, -22.920387,]), // starting position [lng, lat]
               zoom: 12 // starting zoom
             })
           });
         </script>
       </body>
     </html>
    ```
    

Check out the step-by-step tutorial [How to use OpenLayers](https://docs.maptiler.com/openlayers/examples/how-to-use-openlayers/)

1.  Install the npm package.
    
    ```bash
    npm install --save ol
    ```
    
2.  Include the CSS file.
    
    If you have a bundler that can handle CSS, you can [`import`](#) the CSS or include it with a [`<link>`](#) in the head of the document via the CDN
    
    ```js
    import "ol/ol.css";
    ```
    
    ```html
    <link href='https://cdn.jsdelivr.net/npm/ol@v10.1.0/dist/ol.js' rel='stylesheet' />
    ```
    
3.  Include the following code in your JavaScript file (Example: main.js).
    
    ```js
    import Map from 'ol/Map.js';
    import View from 'ol/View.js';
    import TileLayer from 'ol/layer/Tile.js';
    import TileJSON from 'ol/source/TileJSON.js';
    import Attribution from 'ol/control/Attribution.js';
    import { defaults as defaultControls } from 'ol/control/defaults.js';
    import { fromLonLat } from 'ol/proj.js';
        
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
      controls: defaultControls({attribution: false}).extend([attribution]),
      target: 'map',
      view: new View({
        constrainResolution: true,
        center: fromLonLat([-43.206091, -22.920387,]), // starting position [lng, lat]
        zoom: 12 // starting zoom
      })
    });
    ```
    

1.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
2.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    

1.  Create GeoJSON source. The following snippet creates GeoJSON source hosted on MapTiler (check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial). Publish the dataset and copy the link to the geojson. Download the [GeoJSON multigeometries sample data](https://docs.maptiler.com/sdk-js/assets/geoJSON_multigeometries.geojson).
    
    ```js
    const geojsonOverlay = new ol.source.Vector({
         url: `https://api.maptiler.com/data/YOUR_MAPTILER_DATASET_ID_HERE/features.json?key=${key}`,
         format: new ol.format.GeoJSON(),
       });
    ```
    
2.  Create the styles. Create one style for each geometry type: point, line, polygon, etc.
    
    ```js
    const styles = {
       'Point': new ol.style.Style({
         image: new ol.style.Circle({
           radius: 7,
           fill: new ol.style.Fill({
             color: 'rgb(68, 138, 255)',
           }),
           stroke: new ol.style.Stroke({color: '#fff', width: 4}),
         }),
       }),
       'LineString': new ol.style.Style({
         stroke: new ol.style.Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
       }),
       'MultiLineString': new ol.style.Style({
         stroke: new ol.style.Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
       }),
       'MultiPoint': new ol.style.Style({
         image: new ol.style.Circle({
           radius: 5,
           fill: null,
           stroke: new ol.style.Stroke({color: 'red', width: 1}),
         }),
       }),
       'MultiPolygon': new ol.style.Style({
         stroke: new ol.style.Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
         fill: new ol.style.Fill({
           color: 'rgba(255, 255, 255, 0.4)',
         }),
       }),
       'Polygon': new ol.style.Style({
         stroke: new ol.style.Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
         fill: new ol.style.Fill({
           color: 'rgba(255, 255, 255, 0.4)',
         }),
       }),
       'GeometryCollection': new ol.style.Style({
         stroke: new ol.style.Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
         fill: new ol.style.Fill({
           color: 'rgba(255, 255, 255, 0.4)',
         }),
         image: new ol.style.Circle({
           radius: 5,
           fill: null,
           stroke: new ol.style.Stroke({color: 'red', width: 1}),
         }),
       }),
       'Circle': new ol.style.Style({
         stroke: new ol.style.Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
         fill: new ol.style.Fill({
           color: 'rgba(255, 255, 255, 0.4)',
         }),
       }),
     };
    ```
    
3.  Create a function that returns the style depending on the type of geometry of the features in the GeoJSON
    
    ```js
    const styleFunction = function (feature) {
       return styles[feature.getGeometry().getType()];
     };
    ```
    
4.  Add the vector layer.
    
    ```js
    const geojsonOverlayLayer = new ol.layer.Vector({
       source: geojsonOverlay,
       style: styleFunction
     });
     map.addLayer(geojsonOverlayLayer);
    ```
    
5.  Fit the map view to the bounding box of the data.
    
    ```js
    geojsonOverlay.once('featuresloadend', function() {
       map.getView().fit(geojsonOverlay.getExtent());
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

    const geojsonOverlay = new ol.source.Vector({
      url: `https://api.maptiler.com/data/YOUR_MAPTILER_DATASET_ID_HERE/features.json?key=${key}`,
      format: new ol.format.GeoJSON(),
    });

    const styles = {
      'Point': new ol.style.Style({
        image: new ol.style.Circle({
          radius: 7,
          fill: new ol.style.Fill({
            color: 'rgb(68, 138, 255)',
          }),
          stroke: new ol.style.Stroke({ color: '#fff', width: 4 }),
        }),
      }),
      'LineString': new ol.style.Style({
        stroke: new ol.style.Stroke({
          color: 'rgb(68, 138, 255)',
          width: 3,
        }),
      }),
      'MultiLineString': new ol.style.Style({
        stroke: new ol.style.Stroke({
          color: 'rgb(68, 138, 255)',
          width: 3,
        }),
      }),
      'MultiPoint': new ol.style.Style({
        image: new ol.style.Circle({
          radius: 5,
          fill: null,
          stroke: new ol.style.Stroke({ color: 'red', width: 1 }),
        }),
      }),
      'MultiPolygon': new ol.style.Style({
        stroke: new ol.style.Stroke({
          color: 'rgb(68, 138, 255)',
          width: 3,
        }),
        fill: new ol.style.Fill({
          color: 'rgba(255, 255, 255, 0.4)',
        }),
      }),
      'Polygon': new ol.style.Style({
        stroke: new ol.style.Stroke({
          color: 'rgb(68, 138, 255)',
          width: 3,
        }),
        fill: new ol.style.Fill({
          color: 'rgba(255, 255, 255, 0.4)',
        }),
      }),
      'GeometryCollection': new ol.style.Style({
        stroke: new ol.style.Stroke({
          color: 'rgb(68, 138, 255)',
          width: 3,
        }),
        fill: new ol.style.Fill({
          color: 'rgba(255, 255, 255, 0.4)',
        }),
        image: new ol.style.Circle({
          radius: 5,
          fill: null,
          stroke: new ol.style.Stroke({ color: 'red', width: 1 }),
        }),
      }),
      'Circle': new ol.style.Style({
        stroke: new ol.style.Stroke({
          color: 'rgb(68, 138, 255)',
          width: 3,
        }),
        fill: new ol.style.Fill({
          color: 'rgba(255, 255, 255, 0.4)',
        }),
      }),
    };

    const styleFunction = function (feature) {
      return styles[feature.getGeometry().getType()];
    };

    const geojsonOverlayLayer = new ol.layer.Vector({
      source: geojsonOverlay,
      style: styleFunction
    });
    map.addLayer(geojsonOverlayLayer);

    geojsonOverlay.once('featuresloadend', function () {
      map.getView().fit(geojsonOverlay.getExtent());
    });
  </script>
</body>

</html>
```

1.  Import the new modules needed to add the new functionality.
    
    ```js
    import VectorLayer from 'ol/layer/Vector.js';
     import VectorSource from 'ol/source/Vector.js';
     import Style from 'ol/style/Style.js';
     import Stroke from 'ol/style/Stroke.js';
     import Fill from 'ol/style/Fill.js';
     import CircleStyle from 'ol/style/Circle.js';
     import GeoJSON from 'ol/format/GeoJSON.js';
    ```
    
2.  Create GeoJSON source. The following snippet creates GeoJSON source hosted on MapTiler (check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial). Publish the dataset and copy the link to the geojson. Download the [GeoJSON multigeometries sample data](https://docs.maptiler.com/sdk-js/assets/geoJSON_multigeometries.geojson).
    
    ```js
    const geojsonOverlay = new new VectorSource({
         url: `https://api.maptiler.com/data/YOUR_MAPTILER_DATASET_ID_HERE/features.json?key=${key}`,
         format: new GeoJSON(),
       });
    ```
    
3.  Create the styles. Create one style for each geometry type: point, line, polygon, etc.
    
    ```js
    const styles = {
       'Point': new Style({
         image: new Circle({
           radius: 7,
           fill: new Fill({
             color: 'rgb(68, 138, 255)',
           }),
           stroke: new Stroke({color: '#fff', width: 4}),
         }),
       }),
       'LineString': new Style({
         stroke: new Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
       }),
       'MultiLineString': new Style({
         stroke: new Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
       }),
       'MultiPoint': new Style({
         image: new Circle({
           radius: 5,
           fill: null,
           stroke: new Stroke({color: 'red', width: 1}),
         }),
       }),
       'MultiPolygon': new Style({
         stroke: new Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
         fill: new Fill({
           color: 'rgba(255, 255, 255, 0.4)',
         }),
       }),
       'Polygon': new Style({
         stroke: new Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
         fill: new Fill({
           color: 'rgba(255, 255, 255, 0.4)',
         }),
       }),
       'GeometryCollection': new Style({
         stroke: new Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
         fill: new Fill({
           color: 'rgba(255, 255, 255, 0.4)',
         }),
         image: new Circle({
           radius: 5,
           fill: null,
           stroke: new Stroke({color: 'red', width: 1}),
         }),
       }),
       'Circle': new Style({
         stroke: new Stroke({
           color: 'rgb(68, 138, 255)',
           width: 3,
         }),
         fill: new Fill({
           color: 'rgba(255, 255, 255, 0.4)',
         }),
       }),
     };
    ```
    
4.  Create a function that returns the style depending on the type of geometry of the features in the GeoJSON
    
    ```js
    const styleFunction = function (feature) {
       return styles[feature.getGeometry().getType()];
     };
    ```
    
5.  Add the vector layer.
    
    ```js
    const geojsonOverlayLayer = new VectorLayer({
       source: geojsonOverlay,
       style: styleFunction
     });
     map.addLayer(geojsonOverlayLayer);
    ```
    
6.  Fit the map view to the bounding box of the data.
    
    ```js
    geojsonOverlay.once('featuresloadend', function() {
       map.getView().fit(geojsonOverlay.getExtent());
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
import VectorLayer from 'ol/layer/Vector.js';
import VectorSource from 'ol/source/Vector.js';
import TileJSON from 'ol/source/TileJSON.js';
import Style from 'ol/style/Style.js';
import Fill from 'ol/style/Fill.js';
import Stroke from 'ol/style/Stroke.js';
import CircleStyle from 'ol/style/Circle.js';
import Attribution from 'ol/control/Attribution.js';
import GeoJSON from 'ol/format/GeoJSON.js';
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

const geojsonOverlay = new VectorSource({
  url: `https://api.maptiler.com/data/YOUR_MAPTILER_DATASET_ID_HERE/features.json?key=${key}`,
  format: new GeoJSON(),
});

const styles = {
  'Point': new Style({
    image: new CircleStyle({
      radius: 7,
      fill: new Fill({
        color: 'rgb(68, 138, 255)',
      }),
      stroke: new Stroke({color: '#fff', width: 4}),
    }),
  }),
  'LineString': new Style({
    stroke: new Stroke({
      color: 'rgb(68, 138, 255)',
      width: 3,
    }),
  }),
  'MultiLineString': new Style({
    stroke: new Stroke({
      color: 'rgb(68, 138, 255)',
      width: 3,
    }),
  }),
  'MultiPoint': new Style({
    image: new CircleStyle({
      radius: 5,
      fill: null,
      stroke: new Stroke({color: 'red', width: 1}),
    }),
  }),
  'MultiPolygon': new Style({
    stroke: new Stroke({
      color: 'rgb(68, 138, 255)',
      width: 3,
    }),
    fill: new Fill({
      color: 'rgba(255, 255, 255, 0.4)',
    }),
  }),
  'Polygon': new Style({
    stroke: new Stroke({
      color: 'rgb(68, 138, 255)',
      width: 3,
    }),
    fill: new Fill({
      color: 'rgba(255, 255, 255, 0.4)',
    }),
  }),
  'GeometryCollection': new Style({
    stroke: new Stroke({
      color: 'rgb(68, 138, 255)',
      width: 3,
    }),
    fill: new Fill({
      color: 'rgba(255, 255, 255, 0.4)',
    }),
    image: new CircleStyle({
      radius: 5,
      fill: null,
      stroke: new Stroke({color: 'red', width: 1}),
    }),
  }),
  'Circle': new Style({
    stroke: new Stroke({
      color: 'rgb(68, 138, 255)',
      width: 3,
    }),
    fill: new Fill({
      color: 'rgba(255, 255, 255, 0.4)',
    }),
  }),
};

const styleFunction = function (feature) {
  return styles[feature.getGeometry().getType()];
};

const geojsonOverlayLayer = new VectorLayer({
  source: geojsonOverlay,
  style: styleFunction
});
map.addLayer(geojsonOverlayLayer);

geojsonOverlay.once('featuresloadend', function() {
  map.getView().fit(geojsonOverlay.getExtent());
});
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Show MultiGeometry data from GeoJSON on the Map | NPM example</title>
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

## Related examples

### [Point GeoJSON Layer](https://docs.maptiler.com/openlayers/examples/geojson-points/)

Tutorials

Add Point GeoJSON data to OpenLayers maps easily.

### [Polygon GeoJSON Layer](https://docs.maptiler.com/openlayers/examples/geojson-polygon/)

Tutorials

Display Polygon GeoJSON data on map using OpenLayers.

### [Vector tiles with GeoJSON](https://docs.maptiler.com/openlayers/examples/vector-tiles-with-polygon-from-geojson/)

Tutorials

Display GeoJSON polygons over vector tiles using OpenLayers.

### [Choropleth GeoJSON](https://docs.maptiler.com/openlayers/examples/choropleth-geojson/)

Tutorials

Create a choropleth map from GeoJSON using OpenLayers.
