# Source: https://docs.maptiler.com/guides/map-design/icons/watermark/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Custom watermark | Guides | Map design"
description: "Add a custom watermark to protect or brand your maps."
---

# Custom watermark

A watermark helps protect your map against misuse, or promotes your brand. In Map Designer, you add it as an image that repeats across the whole map.

## Prepare the image

-   The background must be **transparent**, otherwise the watermark hides the map.
-   The maximum size is **512×512 px**. In the map, the image renders in half of its original size.
-   The image repeats without gaps. To space the watermarks out, leave empty space around your logo or text.

Other requirements are the same as for [raster icons](https://docs.maptiler.com/guides/map-design/icons/prepare-custom-icons/#raster).

## Upload the image

Watermarks are stored in icon sets, together with icons. [Upload your image](https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/#add) to a new set, or to an existing set with raster icons.

**SVG files** must be converted to raster during the upload. To do that, turn off the **Customizable icons (SDF sprite)** option in the upload dialog:

![Turn off customizability for vector icons](https://docs.maptiler.com/guides/map-design/icons/img/customizable-vector-icons.png)

If you leave the option on, the image will look blurry and lose its colors.

## Add the watermark to a map

1.  In **Layers**, right-click the **Background** layer and select **Duplicate**.
    
2.  Switch from **Blocks** to **Verticality** and [move the copy to the top](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/#layer-order). If you used the search to find the layer, clear it first, because layers can’t be moved in a filtered list.
    
    The copy now covers the whole map. This is expected, and the next step fixes it.
    
3.  In the copy, go to the **Fill** section and click the **Pattern** field. Select your icon set in the drop-down and click your watermark.
    
4.  In the **Layer** section, lower the **Opacity** to make the watermark more subtle.
    

To see the watermark on your website or in your app, [save and publish the map](https://docs.maptiler.com/guides/map-design/how-to-publish-a-map/).
