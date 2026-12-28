# Source: https://docs.maptiler.com/sdk-js/examples/choropleth-geojson/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to create a choropleth Map from GeoJSON | JavaScript maps SDK"
description: "Create a styled choropleth map using a GeoJSON overlay."
---

# How to create a choropleth Map from GeoJSON

This tutorial demonstrates the process of generating a Choropleth map through the application of styling to a GeoJSON overlay layer on the map. Additionally, it explains how to display a popup when clicked and create a map legend. As an illustrative example, we will be using countries with attributes sourced from EUROSTAT in GeoJSON format. You can download the [Age of the first marriage sample data](https://docs.maptiler.com/sdk-js/assets/Mean_age_of_women_at_first_marriage_in_2019.geojson).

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
       style: maptilersdk.MapStyle.DATAVIZ.DARK,
          
       center: [13.39, 52.51], // starting position [lng, lat]
       zoom: 2, // starting zoom
          
     });
    ```
    
4.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
5.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
6.  Add event handler for map load event. You will add code to create a GeoJSON source and a vector layer in this handler.
    
    ```js
    map.on('load', async function() {
    
     });
    ```
    
7.  Create GeoJSON source. The following snippet creates GeoJSON source hosted on MapTiler (check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial). Publish the dataset and copy the link to the GeoJSON. The GeoJSON used in the example contains data from EUROSTAT Marriage indicators dataset filtrated to just countries with some value of mean age of women at first marriage in 2019. Download the [Age of the first marriage sample data](https://docs.maptiler.com/sdk-js/assets/Mean_age_of_women_at_first_marriage_in_2019.geojson).
    
    ```js
    map.on('load', async function() {
       const result = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
       map.addSource('age', {
         'type': 'geojson',
         'data': result
       });
     });
    ```
    
8.  Get the ID of the first symbol layer. We want to include GeoJSON below the map labels. That means we need to know the ID of the first symbol layer so we can include the GeoJSON layer before this layer.
    
    ```js
    // Find the ID of the first symbol layer in the map style
     const layers = map.getStyle().layers;
     const firstSymbolId = layers.find(layer => layer.type === 'symbol').id;
    ```
    
9.  Add the GeoJSON layer. We need to include `firsSymbolId` on the `map.addLayer` function to display the GeoJSON under the map’s labels.
    
    ```js
    map.addLayer(
       {
         'id': 'IDage',
         'source': 'age',
         'type': 'fill',
         'paint': {
             'fill-color': '#6B7C93',
             'fill-opacity': 1,
             'fill-outline-color': '#000'
         }
       },
       firstSymbolId   
     );
    ```
    
10.  Create a choropleth map based on the age attribute. Change the `fill-color` property of the layer.
     
     ```js
     map.addLayer(
        {
          'id': 'IDage',
          'source': 'age',
          'type': 'fill',
          'paint': {
              'fill-color': [
                'interpolate',
                ['linear'],
                ['get', 'age'],
                23.0,
                '#fff5eb',
                24.0,
                '#fee6ce',
                25.0,
                '#fdd0a2',
                26.0,
                '#fdae6b',
                27.0,
                '#fd8d3c',
                28.0,
                '#f16913',
                29.0,
                '#d94801',
                30.0,
                '#8c2d04'
              ],
              'fill-opacity': 1,
              'fill-outline-color': '#000'
          }
        },
        firstSymbolId   
      );
     ```
     
11.  Display a popup when clicking on the geojson layer and show the information of the age attribute.
     
     ```js
     map.on('click', 'IDage', function (e) {
        new maptilersdk.Popup()
          .setLngLat(e.lngLat)
          .setHTML(`<h3>Average age of </br> women at first marriage </br>in 2019</h3><p>${e.features[0].properties.age}</p>`)
          .addTo(map);
      });
     ```
     
12.  To make our map more user-friendly, we will change the cursor when hovering over a geometry in the geojson layer to indicate to the user that they can click on it.
     
     ```js
     // Change the cursor to a pointer when the mouse is over the layer.
      map.on('mouseenter', 'IDage', function () {
          map.getCanvas().style.cursor = 'pointer';
      });
     
      // Change it back to a pointer when it leaves.
      map.on('mouseleave', 'IDage', function () {
          map.getCanvas().style.cursor = '';
      });
     ```
     
13.  Create a map legend style. Add the legend style to your stylesheet.
     
     ```css
     .legend {
        background-color: #000;
        border-radius: 3px;
        bottom: 30px;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
        color: #fff ;
        font: 12px/20px 'Helvetica Neue', Arial, Helvetica, sans-serif;
        padding: 10px;
        position: absolute;
        right: 10px;
        z-index: 1;
      }
      .legend h4 {
        margin: 0 0 10px;
      }
      .legend div span {
        border-radius: 50%;
        display: inline-block;
        height: 10px;
        margin-right: 5px;
        width: 10px;
      }
     ```
     
14.  Create the map legend elements. Add after the element that contains the map.
     
     ```html
     <div id="state-legend" class="legend">
        <h4>Mean age of </br> women at first marriage</br>in 2019</h4>
          <div><span style="background-color: #fff5eb"></span>23</div>
          <div><span style="background-color: #fee6ce"></span>24</div>
          <div><span style="background-color: #fdd0a2"></span>25</div>
          <div><span style="background-color: #fdae6b"></span>26</div>
          <div><span style="background-color: #fd8d3c"></span>27</div>
          <div><span style="background-color: #f16913"></span>28</div>
          <div><span style="background-color: #d94801"></span>29</div>
          <div><span style="background-color: #8c2d04"></span>30</div>
      </div>
     ```
     

## Basic JavaScript setup

1.  Copy the following code, paste it into your favorite text editor, and save it as a `.html` file.
    
    ```html
    <!DOCTYPE html>
     <html lang="en">
     <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Display a Choropleth Map from GeoJSON</title>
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
             style: maptilersdk.MapStyle.DATAVIZ.DARK,
                
             center: [13.39, 52.51], // starting position [lng, lat]
             zoom: 2, // starting zoom
                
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
    
5.  Create GeoJSON source. The following snippet creates GeoJSON source hosted on MapTiler (check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial). Publish the dataset and copy the link to the GeoJSON. The GeoJSON used in the example contains data from EUROSTAT Marriage indicators dataset filtrated to just countries with some value of mean age of women at first marriage in 2019. Download the [Age of the first marriage sample data](https://docs.maptiler.com/sdk-js/assets/Mean_age_of_women_at_first_marriage_in_2019.geojson).
    
    ```js
    map.on('load', async function() {
       const result = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
       map.addSource('age', {
         'type': 'geojson',
         'data': result
       });
     });
    ```
    
6.  Get the ID of the first symbol layer. We want to include GeoJSON below the map labels. That means we need to know the ID of the first symbol layer so we can include the GeoJSON layer before this layer.
    
    ```js
    // Find the ID of the first symbol layer in the map style
     const layers = map.getStyle().layers;
     const firstSymbolId = layers.find(layer => layer.type === 'symbol').id;
    ```
    
7.  Add the GeoJSON layer. We need to include `firsSymbolId` on the `map.addLayer` function to display the GeoJSON under the map’s labels.
    
    ```js
    map.addLayer(
       {
         'id': 'IDage',
         'source': 'age',
         'type': 'fill',
         'paint': {
             'fill-color': '#6B7C93',
             'fill-opacity': 1,
             'fill-outline-color': '#000'
         }
       },
       firstSymbolId   
     );
    ```
    
8.  Create a choropleth map based on the age attribute. Change the `fill-color` property of the layer.
    
    ```js
    map.addLayer(
       {
         'id': 'IDage',
         'source': 'age',
         'type': 'fill',
         'paint': {
             'fill-color': [
               'interpolate',
               ['linear'],
               ['get', 'age'],
               23.0,
               '#fff5eb',
               24.0,
               '#fee6ce',
               25.0,
               '#fdd0a2',
               26.0,
               '#fdae6b',
               27.0,
               '#fd8d3c',
               28.0,
               '#f16913',
               29.0,
               '#d94801',
               30.0,
               '#8c2d04'
             ],
             'fill-opacity': 1,
             'fill-outline-color': '#000'
         }
       },
       firstSymbolId   
     );
    ```
    
9.  Display a popup when clicking on the geojson layer and show the information of the age attribute.
    
    ```js
    map.on('click', 'IDage', function (e) {
       new maptilersdk.Popup()
         .setLngLat(e.lngLat)
         .setHTML(`<h3>Average age of </br> women at first marriage </br>in 2019</h3><p>${e.features[0].properties.age}</p>`)
         .addTo(map);
     });
    ```
    
10.  To make our map more user-friendly, we will change the cursor when hovering over a geometry in the geojson layer to indicate to the user that they can click on it.
     
     ```js
     // Change the cursor to a pointer when the mouse is over the layer.
      map.on('mouseenter', 'IDage', function () {
          map.getCanvas().style.cursor = 'pointer';
      });
     
      // Change it back to a pointer when it leaves.
      map.on('mouseleave', 'IDage', function () {
          map.getCanvas().style.cursor = '';
      });
     ```
     
11.  Create a map legend style. Add the legend style to your stylesheet.
     
     ```css
     .legend {
        background-color: #000;
        border-radius: 3px;
        bottom: 30px;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
        color: #fff ;
        font: 12px/20px 'Helvetica Neue', Arial, Helvetica, sans-serif;
        padding: 10px;
        position: absolute;
        right: 10px;
        z-index: 1;
      }
      .legend h4 {
        margin: 0 0 10px;
      }
      .legend div span {
        border-radius: 50%;
        display: inline-block;
        height: 10px;
        margin-right: 5px;
        width: 10px;
      }
     ```
     
12.  Create the map legend elements. Add after the element that contains the map.
     
     ```html
     <div id="state-legend" class="legend">
        <h4>Mean age of </br> women at first marriage</br>in 2019</h4>
          <div><span style="background-color: #fff5eb"></span>23</div>
          <div><span style="background-color: #fee6ce"></span>24</div>
          <div><span style="background-color: #fdd0a2"></span>25</div>
          <div><span style="background-color: #fdae6b"></span>26</div>
          <div><span style="background-color: #fd8d3c"></span>27</div>
          <div><span style="background-color: #f16913"></span>28</div>
          <div><span style="background-color: #d94801"></span>29</div>
          <div><span style="background-color: #8c2d04"></span>30</div>
      </div>
     ```
     

### Complete source code

```html
<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Display a choropleth Map from GeoJSON</title>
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

    .legend {
      background-color: #000;
      border-radius: 3px;
      bottom: 30px;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
      color: #fff;
      font: 12px/20px 'Helvetica Neue', Arial, Helvetica, sans-serif;
      padding: 10px;
      position: absolute;
      right: 10px;
      z-index: 1;
    }

    .legend h4 {
      margin: 0 0 10px;
    }

    .legend div span {
      border-radius: 50%;
      display: inline-block;
      height: 10px;
      margin-right: 5px;
      width: 10px;
    }
  </style>
</head>

<body>
  <div id="map"></div>
  <div id="state-legend" class="legend">
    <h4>Mean age of </br> women at first marriage </br>in 2019</h4>
    <div><span style="background-color: #fff5eb"></span>23</div>
    <div><span style="background-color: #fee6ce"></span>24</div>
    <div><span style="background-color: #fdd0a2"></span>25</div>
    <div><span style="background-color: #fdae6b"></span>26</div>
    <div><span style="background-color: #fd8d3c"></span>27</div>
    <div><span style="background-color: #f16913"></span>28</div>
    <div><span style="background-color: #d94801"></span>29</div>
    <div><span style="background-color: #8c2d04"></span>30</div>
  </div>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
      container: 'map', // container id
      style: maptilersdk.MapStyle.DATAVIZ.DARK,
      center: [13.39, 52.51], // starting position [lng, lat]
      zoom: 2, // starting zoom
    });
    map.on('load', async function () {
      const result = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
      map.addSource('age', {
        'type': 'geojson',
        'data': result
      });
      // Find the id of the first symbol layer in the map style
      const layers = map.getStyle().layers;
      const firstSymbolId = layers.find(layer => layer.type === 'symbol').id;

      map.addLayer(
        {
          'id': 'IDage',
          'source': 'age',
          'type': 'fill',
          'paint': {
            'fill-color': [
              'interpolate',
              ['linear'],
              ['get', 'age'],
              23.0,
              '#fff5eb',
              24.0,
              '#fee6ce',
              25.0,
              '#fdd0a2',
              26.0,
              '#fdae6b',
              27.0,
              '#fd8d3c',
              28.0,
              '#f16913',
              29.0,
              '#d94801',
              30.0,
              '#8c2d04'
            ],
            'fill-opacity': 1,
            'fill-outline-color': '#000'
          }
        },
        firstSymbolId
      );

      map.on('click', 'IDage', function (e) {
        new maptilersdk.Popup()
          .setLngLat(e.lngLat)
          .setHTML(`<h3>Average age of </br> women at first marriage</br>in 2019</h3><p>${e.features[0].properties.age}</p>`)
          .addTo(map);
      });

      // Change the cursor to a pointer when the mouse is over the layer.
      map.on('mouseenter', 'IDage', function () {
        map.getCanvas().style.cursor = 'pointer';
      });

      // Change it back to a pointer when it leaves.
      map.on('mouseleave', 'IDage', function () {
        map.getCanvas().style.cursor = '';
      });
    });
  </script>
</body>

</html>
```

## Learn more

Get more details about this tutorial on [Zoomable Choropleth Map from GeoJSON with MapLibre](https://docs.maptiler.com/sdk-js/examples/choropleth-geojson/) or check out the following How-tos related to choropleth maps

[How to style a choropleth map in Edit Tool](https://docs.maptiler.com/sdk-js/examples/countries-with-own-data/)

[Join MapTiler Countries with your own custom data and make a choropleth map](https://docs.maptiler.com/sdk-js/examples/countries-with-own-data/)

## Related examples

### [Choropleth legend](https://docs.maptiler.com/sdk-js/examples/control-legend-choropleth/)

Tutorials

Implement an interactive legend control for a choropleth map.

### [Create a 3D choropleth map of Europe with countries extruded](https://docs.maptiler.com/sdk-js/examples/fill-extrusion/)

Examples

Create 3D choropleth map with extruded country polygons.

### [Interactive choropleth map](https://docs.maptiler.com/sdk-js/examples/interactive-choropleth/)

Examples

Use events and feature states to create a interactive choropleth map.

### [Countries filter](https://docs.maptiler.com/sdk-js/examples/countries-filter/)

Tutorials

Filter MapTiler Countries data to create choropleth maps.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [Fill](https://docs.maptiler.com/sdk-js/api/layers/#fill)
