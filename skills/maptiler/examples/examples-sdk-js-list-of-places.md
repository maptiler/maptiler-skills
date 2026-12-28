# Source: https://docs.maptiler.com/sdk-js/examples/list-of-places/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to sync the map with a list of places | JavaScript maps SDK"
description: "This tutorial shows how to sync the map with a list of places."
---

# How to sync the map with a list of places

This tutorial shows how to sync the map with a list of places.

This tutorial will guide you through the process of creating a compilation of locations and synchronizing it with a map. The map will display markers for each of these locations. By following these steps, you will be able to generate a list of places where selecting an item from the list will automatically select the pin on the map. Similarly, when making changes to the map view, the list of places will be updated to only show the locations that are currently visible on the map. Additionally, selecting a place on the map will highlight and select the corresponding item on the list.

Download the [shoe sample icon](https://docs.maptiler.com/sdk-js/examples/list-of-places/shoes.png) and the [selected shoe sample icon](https://docs.maptiler.com/sdk-js/examples/list-of-places/shoes_selected.png), The icon is from the [Maps Icons Collection](https://mapicons.mapsmarker.com). Download the [shoe shops GeoJSON sample data](https://docs.maptiler.com/sdk-js/assets/shops_shoe.geojson)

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
          
       center: [-0.0921, 51.5108], // starting position [lng, lat]
       zoom: 11, // starting zoom
          
     });
    ```
    
4.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
5.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
6.  We are going to modify the structure of the web page to have two main elements: a sidebar (`aside`) where we will show the list of shoe stores and the main area (`main`) where we will display the map.
    
    ```html
    <aside class="sidebar">
       <div class="sidebar-content-info"></div>
     </aside>
     <main class="main">
       <div id="map">
         <button class="btn hidden">Search in this area</button>
       </div>
     </main>
    ```
    
7.  Add the CSS classes to create the simple Flexbox Layout for the Sidebar + Main Content Area
    
    ```css
    body {
       margin: 0;
       padding: 0;
       min-height: 100vh;
       display: flex;
     }
    
     .sidebar {
       min-width: 450px;
       max-width: 450px;
       display: flex;
     }
    
     .main {
       flex-grow: 1;
       display: flex;
     }
    
     #map {
       position: relative;
       width: 100%;
       height: 100%;
     }
    
     .btn {
       display: block;
       position: relative;
       margin: 8px auto;
       height: 40px;
       padding: 10px;
       border: none;
       border-radius: 3px;
       font-size: 12px;
       text-align: center;
       color: #fff;
       background:#3174FF;
       z-index: 2;
     }
    
     .hidden {
       display: none;
     }
    
     .sidebar-content-info {
       display: flex;
       flex-direction: column;
       font-size: 1rem;
       width: 100%;
       word-break: break-word;
       overflow-y: auto;
       max-height: 100vh;
     }
    ```
    
8.  Reload the page. Now you should see the app in your browser.
    
    ![Flexbox simple layout sidebar + main](https://docs.maptiler.com/sdk-js/examples/list-of-places/flexbox_simple_2_colum_layout_sidebar_main.webp)
    
9.  Add an event handler for the map load event. You will add code to create a GeoJSON source and a vector layer in this handler. We will also add other map event handlers.
    
    ```js
    map.on('load', async function() {
       //your code here
    
       //end load function code
     });
    ```
    
10.  Add a custom images to the map. You can use any image or download the [shoe image](https://docs.maptiler.com/sdk-js/examples/list-of-places/shoes.png) and the [selected shoe image](https://docs.maptiler.com/sdk-js/examples/list-of-places/shoes_selected.png) we used in the tutorial. In the example, these images are in the same folder as the index.html file
     
     ```js
     //your code here
      const image = await map.loadImage('./shoes.png');
      map.addImage('pinShoe', image.data);
     
      const imageSelected = await map.loadImage('./shoes_selected.png');
      map.addImage('pinShoeSelected', imageSelected.data);
         
      //end load function code
     ```
     
11.  Create GeoJSON source. The following snippet creates GeoJSON source hosted on MapTiler (check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial). Publish the dataset and copy the link to the GeoJSON. Download the [shoe shop GeoJSON sample data](https://docs.maptiler.com/sdk-js/assets/shops_shoe.geojson). In this example we will add a random image (in the photo property) to each of the map elements.
     
     ```js
     const shops = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
     
      function randomIntFromInterval(min = 1, max = 5) { // min and max included 
        return Math.floor(Math.random() * (max - min + 1) + min);
      }
     
      //add a random image to the GeoJSON features
      shops.features.forEach(item => {
        item.properties.photo = `./shoe_shop_${randomIntFromInterval()}.webp`;
      })
     
      map.addSource('shops', {
        type: 'geojson',
        generateId: true,
        data: shops
      });
     
      //end load function code
     ```
     
12.  Add the vector layer. In this example, we will use the shoe image to display a point layer using a custom PNG icon as a pin.
     
     ```js
     map.addLayer({
          'id': 'points',
          'type': 'symbol',
          'source': 'shops',
          'layout': {
            'icon-image': 'pinShoe',
          },
          'paint': {}
        });
         
        //end load function code
     ```
     
13.  Now you should see the map with pins.
     
     ![Map with shoe shop pins](https://docs.maptiler.com/sdk-js/examples/list-of-places/map_with_pins.webp)
     
14.  Change the cursor to a pointer when the mouse is over the points layer.
     
     ```js
     map.on('mouseenter', 'points', (e) => {
        map.getCanvas().style.cursor = 'pointer';
      });
     
      map.on('mouseleave', 'points', (e) => {
        map.getCanvas().style.cursor = '';
      });
     
      //end load function code
     ```
     
15.  Create the list with the elements that are displayed on the map.
     
     ```js
     map.on('render', createListFromSource);
     
      //end load function code
     ```
     
16.  Update the list when the map view is changed. With this event, we will have the map view and the list synchronized. Every time the view is updated (zoomed, panned) the _“Search in this area”_ button is displayed. This will allow us to refresh the list and only show the elements that appear on the map.
     
     ```js
     map.on('moveend', showRefreshListButton);
     
      //end load function code
     ```
     
17.  Get the point layer elements when the user clicks on the map. With the `click` event, the user will be able to select an element on the map. This will allow us to select the same item in the list.
     
     ```js
     map.on('click', getPoint);
     
      //end load function code
     ```
     
18.  We are done with the functions that are executed when the map is loaded. Now we will create the functions outside of the `load` event handler.
     
     ```js
     //end load function code
      });
         
      function createListFromSource() {
          
      }
     
      function showRefreshListButton() {
     
      }
     
      function getPoint(e) {
     
      }
     ```
     
19.  Get the elements that are visible in the map view.
     
     ```js
     function createListFromSource() {
        const features = getRenderedFeatures();
        if (features.length) {
          //stop listening to the map render event
          map.off('render', createListFromSource);
          updateList();
        }
      }
     
      function getRenderedFeatures(point) {
        //if the point is null, it is searched within the bounding box of the map view
        const features = map.queryRenderedFeatures(point, {
          layers: ['points']
        });
        return features;
      }
     ```
     

</code></pre>

1.  Select a map element when the user clicks on it.
    
    ```js
    function getPoint(e) {
       const features = getRenderedFeatures(e.point);
       if (features.length) {
         const element = features[0];
         selectedItem = element.id;
         map.setLayoutProperty('points', 'icon-image',
           [
             'match',
             ['id'], // get the feature id (make sure your data has an id set or use generateIds for GeoJSON sources
             element.id, 'pinShoeSelected', //image when id is the clicked feature id
             'pinShoe' // default
           ]
         );
         selectMapToList(element);
       } else {
         cleanSelection();
       }
     }
    
     function cleanSelection() {
    
     }
    
     function selectMapToList(element) {
    
     }
    ```
    

</code></pre>

1.  Create a list of places.
    
    ```js
    let selectedItem;
    
     function updateList() {
       const features = getRenderedFeatures();
       const listItems = features.map(item => {
         return `<div class='list-item ${item.id === selectedItem ? "selected" : ""}' 
           data-id="${item.id}" data-lnglat="${item.geometry.coordinates.join()}">
             ${createListItemContent(item)}
           </div>`;
       });
       const listContainer = document.querySelector('.sidebar-content-info');
       listContainer.scrollTop = 0;
       listContainer.innerHTML = listItems.join('');
     }
    
     function createListItemContent(item) {
       const html = [`<img src="${item.properties.photo}" alt="shoe shop">`];
       if (item.properties.name) {
         html.push(`<h2>${item.properties.name}</h2>`);  
       }
       if (item.properties.operator) {
         html.push(`<h4>${item.properties.operator}</h4>`);  
       }
       if (item.properties["addr:street"]) {
         html.push(`<div class="addr">${item.properties["addr:street"]}, ${item.properties["addr:housenumber"]}</div>`);
       }
       if (item.properties.opening_hours) {
           html.push(`<h5>Opening hours</h5>`);
           item.properties.opening_hours.split(",").forEach(element => {
             html.push(`<div>${element.trim()}</div>`);
           });
       }
       if (item.properties.phone) {
         html.push(`<div><a href="tel:${item.properties.phone}" target="_blank" rel="noopener noreferrer">${item.properties.phone}</a></div>`);
       }
       if (item.properties.website) {
         html.push(`<div><a href="${item.properties.website}" target="_blank" rel="noopener noreferrer">${item.properties.website}</a></div>`);
       }
       return html.join('');
     }
    ```
    
2.  Create the list style. Add the list style to your stylesheet.
    
    ```css
    .list-item {
       border-bottom: 1px solid #333333;
       padding: 16px;
     }
    
     .list-item:hover {
       cursor: pointer;
       background-color: #E4ECFF;
     }
    
     .list-item h2 {
       margin: 0.23em 0;
     }
    
     .list-item.selected {
       background-color: #05D0DF;
     }
    
     .list-item img {
       width: 100%;
     }
    ```
    
3.  With everything done up until now, you should be able to see your map and the list of places in your browser.
    
    ![Map with a list of places](https://docs.maptiler.com/sdk-js/examples/list-of-places/map_with_a_list_of_places.webp)
    
4.  Next, we are going to add some events to link the list with the map. These events will ensure that when a list item is clicked on, the corresponding marker on the map is selected and centered on the map view.
    
    ```js
    let listContainer = document.querySelector('.sidebar-content-info');
    
     listContainer.addEventListener('click', (e) => {
       cleanSelection();
       const li = e.target.closest('.list-item');
       li.classList.toggle('selected');
       if (li.classList.contains('selected')) {
         selectedItem = parseInt(li.dataset.id);
         selectListToMap(li);
       }
     });
    
     function selectListToMap(item) {
       map.setLayoutProperty('points', 'icon-image',
         [
           'match',
           ['id'], // get the feature id (make sure your data has an id set or use generateIds for GeoJSON sources
           parseInt(item.dataset.id), 'pinShoeSelected', //image when id is the clicked feature id
           'pinShoe' // default
         ]
       );
       map.setCenter(item.dataset.lnglat.split(','));
     }
    ```
    
5.  We have already made it so that selecting an item from the list selects it on the map. Now we will do the other way, when selecting an element on the map it is selected in the list.
    
    ```js
    function selectMapToList(element) {
       cleanListSelection();
       const listSelected = document.querySelector(`.list-item[data-id="${element.id}"]`);
       listSelected.classList.add('selected');
       listSelected.scrollIntoView({behavior: 'smooth', block: 'nearest'});
     }
    ```
    
6.  At this point we already have the list linked and synchronized with the map. Now we will create some functions to toggle the selected elements so that we have only one element selected in both the list and the map.
    
    ```js
    function cleanSelection() {
       selectedItem = null;
       map.setLayoutProperty('points', 'icon-image', 'pinShoe');
       cleanListSelection();
     }
    
     function cleanListSelection() {
       const listSelected = document.querySelector(`.list-item.selected`);
       if (listSelected) {
         listSelected.classList.remove('selected');
       }
     }
    ```
    
7.  Finally, we need to show the _“Search in this area”_ button when the map view is updated and update the list when the user clicks the button.
    
    ```js
    function showRefreshListButton() {
       document.querySelector('.btn').classList.remove('hidden');
     }
    
     document.querySelector('.btn').addEventListener('click', (e) => {
       e.target.classList.add('hidden');
       cleanSelection();
       updateList();
     });
    ```
    
8.  Congratulations! You have your map with place markers synchronized with the list of places.
    

## Basic JavaScript setup

1.  Copy the following code, paste it into your favorite text editor, and save it as a `.html` file.
    
    ```html
    <!DOCTYPE html>
     <html lang="en">
     <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>List of places</title>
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
                
             center: [-0.0921, 51.5108], // starting position [lng, lat]
             zoom: 11, // starting zoom
                
           });
       </script>
     </body>
     </html>
    ```
    
2.  Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
3.  The next is up to you. You can center your map wherever you desire (modifying the `starting position`) and set an appropriate zoom level (modifying the `starting zoom`) to match your users’ needs. Additionally, you can change the map’s look (by updating the `source URL`); choose from a range of visually appealing map styles from our extensive [MapTiler standard maps](https://cloud.maptiler.com/maps/), or create your own to truly differentiate your application.
    
4.  We are going to modify the structure of the web page to have two main elements: a sidebar (`aside`) where we will show the list of shoe stores and the main area (`main`) where we will display the map.
    
    ```html
    <aside class="sidebar">
       <div class="sidebar-content-info"></div>
     </aside>
     <main class="main">
       <div id="map">
         <button class="btn hidden">Search in this area</button>
       </div>
     </main>
    ```
    
5.  Add the CSS classes to create the simple Flexbox Layout for the Sidebar + Main Content Area
    
    ```css
    body {
       margin: 0;
       padding: 0;
       min-height: 100vh;
       display: flex;
     }
    
     .sidebar {
       min-width: 450px;
       max-width: 450px;
       display: flex;
     }
    
     .main {
       flex-grow: 1;
       display: flex;
     }
    
     #map {
       position: relative;
       width: 100%;
       height: 100%;
     }
    
     .btn {
       display: block;
       position: relative;
       margin: 8px auto;
       height: 40px;
       padding: 10px;
       border: none;
       border-radius: 3px;
       font-size: 12px;
       text-align: center;
       color: #fff;
       background:#3174FF;
       z-index: 2;
     }
    
     .hidden {
       display: none;
     }
    
     .sidebar-content-info {
       display: flex;
       flex-direction: column;
       font-size: 1rem;
       width: 100%;
       word-break: break-word;
       overflow-y: auto;
       max-height: 100vh;
     }
    ```
    
6.  Reload the page. Now you should see the app in your browser.
    
    ![Flexbox simple layout sidebar + main](https://docs.maptiler.com/sdk-js/examples/list-of-places/flexbox_simple_2_colum_layout_sidebar_main.webp)
    
7.  Add an event handler for the map load event. You will add code to create a GeoJSON source and a vector layer in this handler. We will also add other map event handlers.
    
    ```js
    map.on('load', async function() {
       //your code here
    
       //end load function code
     });
    ```
    
8.  Add a custom images to the map. You can use any image or download the [shoe image](https://docs.maptiler.com/sdk-js/examples/list-of-places/shoes.png) and the [selected shoe image](https://docs.maptiler.com/sdk-js/examples/list-of-places/shoes_selected.png) we used in the tutorial. In the example, these images are in the same folder as the index.html file
    
    ```js
    //your code here
     const image = await map.loadImage('./shoes.png');
     map.addImage('pinShoe', image.data);
    
     const imageSelected = await map.loadImage('./shoes_selected.png');
     map.addImage('pinShoeSelected', imageSelected.data);
        
     //end load function code
    ```
    
9.  Create GeoJSON source. The following snippet creates GeoJSON source hosted on MapTiler (check out the [How to Upload GeoJSON to MapTiler](https://docs.maptiler.com/guides/adding-data/upload-files/) tutorial). Publish the dataset and copy the link to the GeoJSON. Download the [shoe shop GeoJSON sample data](https://docs.maptiler.com/sdk-js/assets/shops_shoe.geojson). In this example we will add a random image (in the photo property) to each of the map elements.
    
    ```js
    const shops = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');
    
     function randomIntFromInterval(min = 1, max = 5) { // min and max included 
       return Math.floor(Math.random() * (max - min + 1) + min);
     }
    
     //add a random image to the GeoJSON features
     shops.features.forEach(item => {
       item.properties.photo = `./shoe_shop_${randomIntFromInterval()}.webp`;
     })
    
     map.addSource('shops', {
       type: 'geojson',
       generateId: true,
       data: shops
     });
    
     //end load function code
    ```
    
10.  Add the vector layer. In this example, we will use the shoe image to display a point layer using a custom PNG icon as a pin.
     
     ```js
     map.addLayer({
          'id': 'points',
          'type': 'symbol',
          'source': 'shops',
          'layout': {
            'icon-image': 'pinShoe',
          },
          'paint': {}
        });
         
        //end load function code
     ```
     
11.  Now you should see the map with pins.
     
     ![Map with shoe shop pins](https://docs.maptiler.com/sdk-js/examples/list-of-places/map_with_pins.webp)
     
12.  Change the cursor to a pointer when the mouse is over the points layer.
     
     ```js
     map.on('mouseenter', 'points', (e) => {
        map.getCanvas().style.cursor = 'pointer';
      });
     
      map.on('mouseleave', 'points', (e) => {
        map.getCanvas().style.cursor = '';
      });
     
      //end load function code
     ```
     
13.  Create the list with the elements that are displayed on the map.
     
     ```js
     map.on('render', createListFromSource);
     
      //end load function code
     ```
     
14.  Update the list when the map view is changed. With this event, we will have the map view and the list synchronized. Every time the view is updated (zoomed, panned) the _“Search in this area”_ button is displayed. This will allow us to refresh the list and only show the elements that appear on the map.
     
     ```js
     map.on('moveend', showRefreshListButton);
     
      //end load function code
     ```
     
15.  Get the point layer elements when the user clicks on the map. With the `click` event, the user will be able to select an element on the map. This will allow us to select the same item in the list.
     
     ```js
     map.on('click', getPoint);
     
      //end load function code
     ```
     
16.  We are done with the functions that are executed when the map is loaded. Now we will create the functions outside of the `load` event handler.
     
     ```js
     //end load function code
      });
         
      function createListFromSource() {
          
      }
     
      function showRefreshListButton() {
     
      }
     
      function getPoint(e) {
     
      }
     ```
     
17.  Get the elements that are visible in the map view.
     
     ```js
     function createListFromSource() {
        const features = getRenderedFeatures();
        if (features.length) {
          //stop listening to the map render event
          map.off('render', createListFromSource);
          updateList();
        }
      }
     
      function getRenderedFeatures(point) {
        //if the point is null, it is searched within the bounding box of the map view
        const features = map.queryRenderedFeatures(point, {
          layers: ['points']
        });
        return features;
      }
     ```
     

</code></pre>

1.  Select a map element when the user clicks on it.
    
    ```js
    function getPoint(e) {
       const features = getRenderedFeatures(e.point);
       if (features.length) {
         const element = features[0];
         selectedItem = element.id;
         map.setLayoutProperty('points', 'icon-image',
           [
             'match',
             ['id'], // get the feature id (make sure your data has an id set or use generateIds for GeoJSON sources
             element.id, 'pinShoeSelected', //image when id is the clicked feature id
             'pinShoe' // default
           ]
         );
         selectMapToList(element);
       } else {
         cleanSelection();
       }
     }
    
     function cleanSelection() {
    
     }
    
     function selectMapToList(element) {
    
     }
    ```
    

</code></pre>

1.  Create a list of places.
    
    ```js
    let selectedItem;
    
     function updateList() {
       const features = getRenderedFeatures();
       const listItems = features.map(item => {
         return `<div class='list-item ${item.id === selectedItem ? "selected" : ""}' 
           data-id="${item.id}" data-lnglat="${item.geometry.coordinates.join()}">
             ${createListItemContent(item)}
           </div>`;
       });
       const listContainer = document.querySelector('.sidebar-content-info');
       listContainer.scrollTop = 0;
       listContainer.innerHTML = listItems.join('');
     }
    
     function createListItemContent(item) {
       const html = [`<img src="${item.properties.photo}" alt="shoe shop">`];
       if (item.properties.name) {
         html.push(`<h2>${item.properties.name}</h2>`);  
       }
       if (item.properties.operator) {
         html.push(`<h4>${item.properties.operator}</h4>`);  
       }
       if (item.properties["addr:street"]) {
         html.push(`<div class="addr">${item.properties["addr:street"]}, ${item.properties["addr:housenumber"]}</div>`);
       }
       if (item.properties.opening_hours) {
           html.push(`<h5>Opening hours</h5>`);
           item.properties.opening_hours.split(",").forEach(element => {
             html.push(`<div>${element.trim()}</div>`);
           });
       }
       if (item.properties.phone) {
         html.push(`<div><a href="tel:${item.properties.phone}" target="_blank" rel="noopener noreferrer">${item.properties.phone}</a></div>`);
       }
       if (item.properties.website) {
         html.push(`<div><a href="${item.properties.website}" target="_blank" rel="noopener noreferrer">${item.properties.website}</a></div>`);
       }
       return html.join('');
     }
    ```
    
2.  Create the list style. Add the list style to your stylesheet.
    
    ```css
    .list-item {
       border-bottom: 1px solid #333333;
       padding: 16px;
     }
    
     .list-item:hover {
       cursor: pointer;
       background-color: #E4ECFF;
     }
    
     .list-item h2 {
       margin: 0.23em 0;
     }
    
     .list-item.selected {
       background-color: #05D0DF;
     }
    
     .list-item img {
       width: 100%;
     }
    ```
    
3.  With everything done up until now, you should be able to see your map and the list of places in your browser.
    
    ![Map with a list of places](https://docs.maptiler.com/sdk-js/examples/list-of-places/map_with_a_list_of_places.webp)
    
4.  Next, we are going to add some events to link the list with the map. These events will ensure that when a list item is clicked on, the corresponding marker on the map is selected and centered on the map view.
    
    ```js
    let listContainer = document.querySelector('.sidebar-content-info');
    
     listContainer.addEventListener('click', (e) => {
       cleanSelection();
       const li = e.target.closest('.list-item');
       li.classList.toggle('selected');
       if (li.classList.contains('selected')) {
         selectedItem = parseInt(li.dataset.id);
         selectListToMap(li);
       }
     });
    
     function selectListToMap(item) {
       map.setLayoutProperty('points', 'icon-image',
         [
           'match',
           ['id'], // get the feature id (make sure your data has an id set or use generateIds for GeoJSON sources
           parseInt(item.dataset.id), 'pinShoeSelected', //image when id is the clicked feature id
           'pinShoe' // default
         ]
       );
       map.setCenter(item.dataset.lnglat.split(','));
     }
    ```
    
5.  We have already made it so that selecting an item from the list selects it on the map. Now we will do the other way, when selecting an element on the map it is selected in the list.
    
    ```js
    function selectMapToList(element) {
       cleanListSelection();
       const listSelected = document.querySelector(`.list-item[data-id="${element.id}"]`);
       listSelected.classList.add('selected');
       listSelected.scrollIntoView({behavior: 'smooth', block: 'nearest'});
     }
    ```
    
6.  At this point we already have the list linked and synchronized with the map. Now we will create some functions to toggle the selected elements so that we have only one element selected in both the list and the map.
    
    ```js
    function cleanSelection() {
       selectedItem = null;
       map.setLayoutProperty('points', 'icon-image', 'pinShoe');
       cleanListSelection();
     }
    
     function cleanListSelection() {
       const listSelected = document.querySelector(`.list-item.selected`);
       if (listSelected) {
         listSelected.classList.remove('selected');
       }
     }
    ```
    
7.  Finally, we need to show the _“Search in this area”_ button when the map view is updated and update the list when the user clicks the button.
    
    ```js
    function showRefreshListButton() {
       document.querySelector('.btn').classList.remove('hidden');
     }
    
     document.querySelector('.btn').addEventListener('click', (e) => {
       e.target.classList.add('hidden');
       cleanSelection();
       updateList();
     });
    ```
    
8.  Congratulations! You have your map with place markers synchronized with the list of places.
    

### Complete source code

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>List of places</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    body {
      margin: 0;
      padding: 0;
      min-height: 100vh;
      display: flex;
    }

    .sidebar {
      min-width: 450px;
      max-width: 450px;
      display: flex;
    }

    .main {
      flex-grow: 1;
      display: flex;
    }

    #map {
      position: relative;
      width: 100%;
      height: 100%;
    }

    .btn {
      display: block;
      position: relative;
      margin: 8px auto;
      height: 40px;
      padding: 10px;
      border: none;
      border-radius: 3px;
      font-size: 12px;
      text-align: center;
      color: #fff;
      background:#3174FF;
      z-index: 2;
    }

    .hidden {
      display: none;
    }

    .sidebar-content-info {
      display: flex;
      flex-direction: column;
      font-size: 1rem;
      width: 100%;
      word-break: break-word;
      overflow-y: auto;
      max-height: 100vh;
    }

    .list-item {
      border-bottom: 1px solid #333333;
      padding: 16px;
    }

    .list-item:hover {
      cursor: pointer;
      background-color: #E4ECFF;
    }

    .list-item h2 {
      margin: 0.23em 0;
    }

    .list-item.selected {
      background-color: #05D0DF;
    }

    .list-item img {
      width: 100%;
    }
  </style>
</head>
<body>
  <aside class="sidebar">
    <div class="sidebar-content-info"></div>
  </aside>
  <main class="main">
    <div id="map">
      <button class="btn hidden">Search in this area</button>
    </div>
  </main>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
    const map = new maptilersdk.Map({
      container: 'map', // container's id or the HTML element to render the map
      style: maptilersdk.MapStyle.STREETS,
      center: [-0.0921, 51.5108], // starting position [lng, lat]
      zoom: 11, // starting zoom
    });

    map.on('load', async function() {
      //your code here
      const image = await map.loadImage('https://docs.maptiler.com/sdk-js/examples/list-of-places/shoes.png');
      map.addImage('pinShoe', image.data);

      const imageSelected = await map.loadImage('https://docs.maptiler.com/sdk-js/examples/list-of-places/shoes_selected.png');
      map.addImage('pinShoeSelected', imageSelected.data);

      const shops = await maptilersdk.data.get('YOUR_MAPTILER_DATASET_ID_HERE');

      function randomIntFromInterval(min = 1, max = 5) { // min and max included 
        return Math.floor(Math.random() * (max - min + 1) + min);
      }

      //add a random image to the GeoJSON features
      shops.features.forEach(item => {
        item.properties.photo = `./shoe_shop_${randomIntFromInterval()}.webp`;
      });

      map.addSource('shops', {
        type: 'geojson',
        generateId: true,
        data: shops
      });

      map.addLayer({
        'id': 'points',
        'type': 'symbol',
        'source': 'shops',
        'layout': {
          'icon-image': 'pinShoe',
        },
        'paint': {}
      });

      map.on('mouseenter', 'points', (e) => {
        map.getCanvas().style.cursor = 'pointer';
      });

      map.on('mouseleave', 'points', (e) => {
        map.getCanvas().style.cursor = '';
      });

      map.on('render', createListFromSource);

      map.on('moveend', showRefreshListButton);

      map.on('click', getPoint);

      //end load function code
    });

    function createListFromSource() {
      const features = getRenderedFeatures();
      if (features.length) {
        //stop listening to the map render event
        map.off('render', createListFromSource);
        updateList();
      }
    }

    function getRenderedFeatures(point) {
      //if the point is null, it is searched within the bounding box of the map view
      const features = map.queryRenderedFeatures(point, {
        layers: ['points']
      });
      return features;
    }

    function showRefreshListButton() {
      document.querySelector('.btn').classList.remove('hidden');
    }

    document.querySelector('.btn').addEventListener('click', (e) => {
      e.target.classList.add('hidden');
      cleanSelection();
      updateList();
    });

    function getPoint(e) {
      const features = getRenderedFeatures(e.point);
      if (features.length) {
        const element = features[0];
        selectedItem = element.id;
        map.setLayoutProperty('points', 'icon-image',
          [
            'match',
            ['id'], // get the feature id (make sure your data has an id set or use generateIds for GeoJSON sources
            element.id, 'pinShoeSelected', //image when id is the clicked feature id
            'pinShoe' // default
          ]
        );
        selectMapToList(element);
      } else {
        cleanSelection();
      }
    }

    function cleanSelection() {
      selectedItem = null;
      map.setLayoutProperty('points', 'icon-image', 'pinShoe');
      cleanListSelection();
    }

    function cleanListSelection() {
      const listSelected = document.querySelector(`.list-item.selected`);
      if (listSelected) {
        listSelected.classList.remove('selected');
      }
    }

    function selectMapToList(element) {
      cleanListSelection();
      const listSelected = document.querySelector(`.list-item[data-id="${element.id}"]`);
      listSelected.classList.add('selected');
      listSelected.scrollIntoView({behavior: 'smooth', block: 'nearest'});
    }

    let selectedItem;

    function updateList() {
      const features = getRenderedFeatures();
      const listItems = features.map(item => {
        return `<div class='list-item ${item.id === selectedItem ? "selected" : ""}' 
          data-id="${item.id}" data-lnglat="${item.geometry.coordinates.join()}">
            ${createListItemContent(item)}
          </div>`;
      });
      const listContainer = document.querySelector('.sidebar-content-info');
      listContainer.scrollTop = 0;
      listContainer.innerHTML = listItems.join('');
    }

    function createListItemContent(item) {
      const html = [`<img src="${item.properties.photo}" alt="shoe shop">`];
      if (item.properties.name) {
        html.push(`<h2>${item.properties.name}</h2>`);  
      }
      if (item.properties.operator) {
        html.push(`<h4>${item.properties.operator}</h4>`);  
      }
      if (item.properties["addr:street"]) {
        html.push(`<div class="addr">${item.properties["addr:street"]}, ${item.properties["addr:housenumber"]}</div>`);
      }
      if (item.properties.opening_hours) {
          html.push(`<h5>Opening hours</h5>`);
          item.properties.opening_hours.split(",").forEach(element => {
            html.push(`<div>${element.trim()}</div>`);
          });
      }
      if (item.properties.phone) {
        html.push(`<div><a href="tel:${item.properties.phone}" target="_blank" rel="noopener noreferrer">${item.properties.phone}</a></div>`);
      }
      if (item.properties.website) {
        html.push(`<div><a href="${item.properties.website}" target="_blank" rel="noopener noreferrer">${item.properties.website}</a></div>`);
      }
      return html.join('');
    }

    let listContainer = document.querySelector('.sidebar-content-info');

    listContainer.addEventListener('click', (e) => {
      cleanSelection();
      const li = e.target.closest('.list-item');
      li.classList.toggle('selected');
      if (li.classList.contains('selected')) {
        selectedItem = parseInt(li.dataset.id);
        selectListToMap(li);
      }
    });

    function selectListToMap(item) {
      map.setLayoutProperty('points', 'icon-image',
        [
          'match',
          ['id'], // get the feature id (make sure your data has an id set or use generateIds for GeoJSON sources
          parseInt(item.dataset.id), 'pinShoeSelected', //image when id is the clicked feature id
          'pinShoe' // default
        ]
      );
      map.setCenter(item.dataset.lnglat.split(','));
    }
    
  </script>
</body>
</html>
```

## Related examples

### [GeoJSON point layer](https://docs.maptiler.com/sdk-js/examples/geojson-point/)

Tutorials

Add a GeoJSON point overlay to your map application.

### [Get POIs information on click](https://docs.maptiler.com/sdk-js/examples/pois-info/)

Examples

Get POI information by clicking the map.

### [Add custom icon (PNG) to a point layer](https://docs.maptiler.com/sdk-js/examples/custom-points-icon-png/)

Examples

Display a point layer using custom PNG icons.

### [Offset the vanishing point using padding](https://docs.maptiler.com/sdk-js/examples/offset-vanishing-point-with-padding/)

Examples

Offset the map vanishing point using padding.
