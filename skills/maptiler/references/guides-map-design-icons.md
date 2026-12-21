# Source: https://docs.maptiler.com/guides/map-design/icons/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Map icons | Guides | Map design"
description: "Style, replace, and upload the icons in your map."
---

# Map icons

Maps use **icons** to show points of interest (POIs), landmarks, road shields, and other features. In [Map Designer](https://docs.maptiler.com/guides/map-design/editor/), you can restyle the icons that come with the map, swap them for different ones, or upload your own.

![Standard catalog icons in our Winter map (left) vs custom icons](https://docs.maptiler.com/guides/map-design/icons/img/icons-custom.webp)

_[Winter map](https://cloud.maptiler.com/maps/winter-v4/) with standard catalog icons (left) and with custom icons_

## Style existing icons

Our maps come with professionally prepared icon sets. You can change how the icons look without preparing any files:

1.  In your MapTiler account, go to [**Maps**](https://cloud.maptiler.com/maps/) and click the map you want to use. It can be any map, including a custom one.
    
2.  Under the map preview, click **Customize**. This opens the map in [Map Designer](https://docs.maptiler.com/guides/map-design/editor/).
    
3.  Click the icon in the map. You’ll get a list of all layers in that spot, with the icon layer typically at the top. Click the layer to open its settings.
    
    ![Show the icon layer](https://docs.maptiler.com/guides/map-design/icons/img/show-layers.webp)
    
4.  Adjust the icon properties, for example the fill color, outline, opacity, size, or anchor (position of the icon relative to its label).
    

The change applies to all icons in the layer, not just the one you clicked.

Note

Color and outline only work for [vector icons](https://docs.maptiler.com/guides/map-design/icons/prepare-custom-icons/#vector). Raster icons have their colors fixed in the image.

## Change the icon image

You can show a different icon for the same type of place, for example a flower instead of a tree for parks:

1.  Open the layer with the icon you want to replace.
    
2.  In the **Icon** section, click the **Image** field. This opens the icon set that the layer uses.
    
    If the layer shows different icons for different places, such as train and tram stops, you’ll see a list of values first. Click the icon next to the value you want to change.
    
3.  Find the new icon and click it. To pick an icon from a different set, including [your own](https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/#add), switch sets in the drop-down above the search field.
    

![Replace an icon in a map](https://docs.maptiler.com/guides/map-design/icons/img/replace-icon.webp)

## Use your own icons

1.  [Prepare your icons](https://docs.maptiler.com/guides/map-design/icons/prepare-custom-icons/): choose between vector and raster format, and check the size limits.
2.  [Upload them to an icon set](https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/#add). If you already have a sprite, you can [upload it as a whole](https://docs.maptiler.com/guides/map-design/icons/sprites/).
3.  Use the icons in your map: [change the image](#replace-icon) in individual layers, or [swap the entire icon set](https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/#swap).

Uploaded images have two more uses: you can fill areas with a repeating [pattern](https://docs.maptiler.com/guides/map-design/icons/patterns/), or cover the map with a [watermark](https://docs.maptiler.com/guides/map-design/icons/watermark/).

To add icons in your code instead, see the [SDK JS examples with icons](https://docs.maptiler.com/sdk-js/examples/?q=icon).
