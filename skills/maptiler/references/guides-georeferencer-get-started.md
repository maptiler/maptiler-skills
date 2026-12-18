# Source: https://docs.maptiler.com/guides/georeferencer/get-started/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to georeference your image | Guides"
description: "Step-by-step guide to georeferencing your images in MapTiler's online editor."
---

# How to georeference your image

This guide explains how to assign a precise location to your images in our visual [Georeferencer](https://docs.maptiler.com/guides/georeferencer/), so that you can add the image to a map.

## Upload your image

1.  In your MapTiler account, go to page **Tiles** → [**New tileset**](https://cloud.maptiler.com/tiles/new) and upload your image.
    
2.  In the image preview, click **Georeference image**.
    
    ![Georeference your image](https://docs.maptiler.com/guides/georeferencer/img/georeferencer-start.webp)
    

## Locate the image

When you open the editor, you see your image and a map. You can georeference the image in two ways:

-   [**Automatically**](#automatic-georeferencing): Let AI find the location for you. Works for drone and aerial images that can be matched to a satellite map. To georeference these images from your own code, use the [Auto georeferencing API](https://docs.maptiler.com/cloud/admin-api/auto_georeference/).
-   [**Manually**](#manual-georeferencing): Add control points yourself by clicking matching spots in the image and on the map. Works for any image.

### Automatic georeferencing

Automatic georeferencing works for drone photos and aerial imagery. For other images, like scanned maps or floor plans, use [manual georeferencing](#manual-georeferencing).

1.  Open the **Automatic georeferencing** panel.
    
2.  **Start georeferencing:** How you start depends on whether your image contains location data, like the GPS location a drone camera saves. The editor preselects the matching option for you.
    
    -   Image with location data: Keep **Use location from image** and start to have it georeferenced fully automatically.
    -   Image without location data: Keep **Pick location on map**. After you click the start button, move the map to the area your image shows and click anywhere within it. The AI then finds the exact location of your image; all it needs from you is a rough idea of where to start looking.
    
    If you’ve already added control points, the editor asks you to confirm, because automatic georeferencing replaces them.
    
3.  **Wait for the result:** Georeferencing usually takes up to a minute. If the AI can’t find a match, try another starting location within your image’s area, or switch to [manual georeferencing](#manual-georeferencing).
    
4.  **Check the result:** When it’s done, the editor shows your image over the map in the **Overlay** view. Check that the image fits the map well. To fine-tune it, edit the points the AI added as described in [manual georeferencing](#manual-georeferencing).
    
    The AI also switches the transformation method to [Thin Plate Spline (TPS)](https://docs.maptiler.com/guides/georeferencer/map-transformations/#tps-thin-plate-spline), which fits the image to all points exactly.
    

### Manual georeferencing

1.  Open the **Search** panel and find the right location.
    
    The map helps you visually find the place where the image should be placed. If the default reference map doesn’t suit you, pick another one using the **Basemap** button in the left menu.
    
2.  **Add a control point:** Click on a spot in the image and then on the same spot on the map (or vice versa). This creates a point which ties your image to the map location.
    
    ![Georeferencing points added](https://docs.maptiler.com/guides/georeferencer/img/georeferencer-split-screen-satellite.webp)
    
3.  **Place more points:** Repeat the previous step in different parts of the image to get the required minimum of control points (depends on the transformation method, see next step). Place them as accurately as possible.
    
    If you make a mistake, move the point, or delete it with `Delete` or `Backspace` key.
    
    To see all points you’ve placed so far, go to **Control points** in the left menu. Right-click any point in the list for more actions and editing.
    
4.  **Change transformation method** (optional): During georeferencing, we adjust your image to fit the coordinates, and you can choose how exactly we do that. In the left menu, go to **Settings** and use the slider to set your preference:
    
    -   **Fit to image** will keep your image untouched (without any distortion) but the location might not be 100% accurate.
    -   **Fit to map** will fit your image to location accurately, but the image might get slightly skewed or distorted to achieve that.
    -   The default position in the middle keeps a balanced default.
    
    Alternatively, open the **Advanced transformations** menu and pick your [transformation method](https://docs.maptiler.com/guides/georeferencer/map-transformations/) directly. The default is _Similarity_ for 2 control points, _Affine_ for 3+ control points.
    
5.  **Preview the image on map:** Click the **Overlay** button on the right to see your image placed over the map. If it looks incorrect, go back to the split screen view to fix the points.
    
    ![Georeferenced image as overlay on map](https://docs.maptiler.com/guides/georeferencer/img/georeferencer-overlay-base.webp)
    

## Save and publish

When done, save your control points and then publish the georeferenced image to make it available via our API.

Note

You have **30 days** after publishing to adjust the georeferencing. After that, you’ll need to upload the image again to make new edits.

## Next steps

Your image is now processed into a proper georeferenced set of [raster map tiles](https://docs.maptiler.com/guides/how-maps-work/raster-vector-tiles/). You can find it in your MapTiler account on page [**Tiles**](https://cloud.maptiler.com/tiles/) and use it just like any other raster tileset. 👉 [How to add your georeferenced image to a map](https://docs.maptiler.com/guides/adding-data/use-raster-data/#add-your-image-to-map)
