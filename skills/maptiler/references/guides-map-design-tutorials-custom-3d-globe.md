# Source: https://docs.maptiler.com/guides/map-design/tutorials/custom-3d-globe/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Create a custom 3D globe | Guides | Tutorials"
description: "Turn your own image into an interactive 3D globe."
---

# Create a custom 3D globe

You can show any MapTiler map as a 3D globe by [switching its projection](https://docs.maptiler.com/sdk-js/examples/globe-projection/). In this tutorial, you’ll go one step further and create a globe from your own image. As an example, we’ll use [Cassini’s terrestrial globe](https://www.davidrumsey.com/blog/2009/9/7/cassini-terrestrial-and-celestial-globes-1790) from 1790:

![Custom 3D globe – result](https://docs.maptiler.com/guides/map-design/tutorials/custom-3d-globe/custom_3d_globe.webp)

You’ll need a [MapTiler account](https://cloud.maptiler.com/). You don’t need to write any code.

## 1\. Get the image

[Download the image of Cassini’s globe](https://rumseygeo.s3.amazonaws.com/CassiniWorldGlobe1790_TIF.zip) (ZIP, 149 MB) and unpack it. It contains one GeoTIFF file, `CassiniWorldGlobe1790.tif`.

To use a different image, make sure that:

-   It shows the **whole world** and its width is exactly **twice its height**, because it covers 360° of longitude and 180° of latitude.
-   It has a high resolution. The larger the image, the closer people can zoom in before it gets blurry.
-   It’s **georeferenced**, which means that the file contains its position on the map, like our example does. If it isn’t, [prepare it in MapTiler Engine](#engine).

## 2\. Upload the image

[Upload the GeoTIFF file](https://cloud.maptiler.com/tiles/new) to your account. We’ll automatically process it into map tiles and you’ll get a new dataset. Large images can take a while.

If your file is too big for the [upload limits](https://docs.maptiler.com/guides/adding-data/upload-formats-and-limits/), [prepare it in MapTiler Engine](#engine).

## 3\. Create the globe

1.  [Create a blank map](https://cloud.maptiler.com/maps/create/empty), give it a name, and click **Customize** to open it in Map Designer. The map is empty for now.
    
2.  In **Layers**, click the plus button and select **Layer**. Find your dataset in **My data sources**, select its layer, and [add it to the map](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/). You’ll see your image as a flat map.
    
3.  Open **Settings** and go to the **Projection** section. Switch **Type** to the globe.
    
4.  Adjust the look of the space around the globe: its color, the background with stars, and the halo.
    
5.  **Save** and **Publish** the map.
    

## Use the globe in your website or app

The globe works like any other map. The easiest way is to [embed it as an iFrame](https://docs.maptiler.com/guides/using-map/iframe/), or you can explore [other ways to use your map](https://docs.maptiler.com/guides/using-map/).

If you prefer to build the globe in code with MapTiler SDK JS, skip step 3. [Add your dataset as a raster source](https://docs.maptiler.com/sdk-js/examples/map-tiles/) and [turn on the globe projection](https://docs.maptiler.com/sdk-js/examples/globe-projection/). You can also use the dataset in [CesiumJS](https://docs.maptiler.com/cesium/).

## Prepare the image in MapTiler Engine

You need this step only if your image isn’t georeferenced or is too big to upload. [MapTiler Engine](https://docs.maptiler.com/guides/on-prem/engine/) is a desktop app that creates map tiles on your computer:

1.  Open your image in MapTiler Engine.
    
2.  If the image isn’t georeferenced, the app asks you for its position:
    -   For **Geolocation**, select **Bounding box** and enter `-180 -90 180 90` to cover the whole world.
    -   For **Coordinates**, enter `4326`, the code of the WGS84 coordinate system.
3.  Select **GeoPackage** as the output format and keep the recommended settings.
    
4.  In the upload options, select **MapTiler Cloud** and log in to your account.

When the processing is finished, you’ll find the dataset in your account. Continue with [creating the globe](#globe).
