# Source: https://docs.maptiler.com/guides/adding-data/use-raster-data/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Prepare and add your images to map | Guides | Map tiling hosting | Data hosting"
description: "Host, process, and use raster image data in your maps."
---

# Prepare and add your images to map

There’s many different types of imagery you might want to use in your map, from simple icons to large sets of images taken from a drone, or even digitized historical maps. How to add them depends on the complexity of the task at hand.

## Add image directly

The easiest way is to add an image to your map as a linked data source. However, it’s only possible if the image has a public URL, and only advisable for simple tasks like adding a single image. Here are some examples how to add an  image using [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/):

-   [Drone image](https://docs.maptiler.com/sdk-js/examples/raster-layer/)
-   [PNG image (icon)](https://docs.maptiler.com/sdk-js/examples/add-image/)
-   [Dynamically generated image](https://docs.maptiler.com/sdk-js/examples/add-image-generated/)

If you need anything more advanced than that, it becomes much easier to process your image into **map tiles**. You can create tiles from any image at all, but it’s especially useful if the image is very large or if you have many of them.

## Upload and tile your image

MapTiler provides hosting for your image data of any size, so you can integrate it with a map without having to manage the hosting infrastructure. When you upload your image, we automatically process it into a special map-ready format. This preparation is called _geoprocessing_ and it cuts your image into a set of raster [map tiles](https://docs.maptiler.com/guides/how-maps-work/map-data/), fully ready to be added into an interactive (zoomable) map.

Here’s what to do to tile your image and prepare the map tiles:

1.  [Upload the image(s)](https://cloud.maptiler.com/tiles/new) to your MapTiler account. If you prefer using the CLI or other ways, see [How to upload your data](https://docs.maptiler.com/guides/adding-data/upload-files/).

Note

Note that there are [format and size limits](https://docs.maptiler.com/guides/adding-data/upload-formats-and-limits/) for the upload. If your image data doesn’t comply, or you just prefer to use your own hardware, check out [MapTiler Engine](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/) for processing virtually any type or volume of data on-prem.

1.  [Georeference your image](https://docs.maptiler.com/guides/georeferencer/get-started/). _This step is only required if we don’t find any location metadata (coordinates) in the image._
    
2.  When georeferenced, we automatically cut your image into map tiles. You’ll find your new tileset on page [**Tiles**](https://cloud.maptiler.com/tiles/).
    

## Add tiled image to map

Now that your image is ready in your MapTiler account, you can proceed to showing it on a map. Select your preferred way, with or without code:

### Add image to map programmatically

A convenient option for developers is to use the **MapTiler SDK JS**. To get the code, go to the example [Add a raster tile source](https://docs.maptiler.com/sdk-js/examples/map-tiles/). Don’t forget you’ll need a [MapTiler API key](https://docs.maptiler.com/guides/credentials/api-key/) for the code to work.

### Add image in visual editor

For a no-code approach, use our visual map editor **Map Designer**. Here’s the steps:

1.  Go to page [**Maps**](https://cloud.maptiler.com/maps/) in your MapTiler account and click on **New map**.
    
2.  Select a map you’d like to use and click **Customize**. This takes you to the map editor.
    
3.  In the left menu panel, go to **Data sources** and add a new map data source using the plus button. From a list of all available data sources, select your raster tileset.
    
4.  The data source is now associated with the map, but not actually used yet. Go to **Layers** and add a new map layer. You’ll get a list of data sources to choose from, including the one you added in the previous step. Select the layer in the source (there will be just one raster layer) and add it to the map. _If you don’t see the image on the map now, make sure you’re in the right place and on the right zoom level._
    
    ![Ebedding raster tiles in your map](https://docs.maptiler.com/guides/adding-data/use-raster-data/use-raster-tiles.webp)
    
5.  By default, the image layer gets added on top of the map. If you want to display some of the map features over your image, switch from the **Blocks** to **Verticality** view and reorder the layers, so that the desired features get on top.
    
6.  Once you’re happy with the result, **save** and **publish** your map. _Publishing_ means that the map is ready to be shared with the world, but it’s not actually visible to anyone unless you take further steps to [use the map](https://docs.maptiler.com/guides/using-map/) on a website or in your app.
