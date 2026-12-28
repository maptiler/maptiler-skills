# Source: https://docs.maptiler.com/guides/map-design/terrain/hillshading/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Style hillshading | Guides | Map design"
description: "Add hillshading to your map and adjust its light."
---

# Style hillshading

**Hillshading** adds shadows to mountains, valleys, and the ocean floor, as if the sun was shining on them. It makes the shape of the terrain easy to read, for example in hiking or ski maps.

![Map with and without hillshade](https://docs.maptiler.com/guides/map-design/terrain/hillshading/hillshade-compare.webp)

_Our [Topo](https://cloud.maptiler.com/maps/topo-v4/) map with hillshade (left) and without (right)_

## Choose a terrain style

You can style terrain in three ways, and also combine them:

| Style | What it looks like | Good to know |
| --- | --- | --- |
| **Hillshade** (this page) | Shadows with your own light and colors | Works at all zoom levels |
| [**Hand-drawn hillshade**](https://docs.maptiler.com/guides/map-design/terrain/hand-drawn-hillshading/) | Soft, artistic shadows | Best up to zoom level 12 |
| [**Color relief**](https://docs.maptiler.com/guides/map-design/terrain/color-relief/) | Colors that change with elevation | No shadows |

If you don’t need custom colors, start with a map that already has hillshading: [Backdrop](https://cloud.maptiler.com/maps/backdrop-v4/), [Topo](https://cloud.maptiler.com/maps/topo-v4/), [Outdoor](https://cloud.maptiler.com/maps/outdoor-v4/), [Winter](https://cloud.maptiler.com/maps/winter-v4/), [Landscape](https://cloud.maptiler.com/maps/landscape-v4/) (also contains the hand-drawn hillshade), or [Ocean](https://cloud.maptiler.com/maps/ocean-v4/) (land and sea floor).

## Customize the hillshade

1.  In your MapTiler account, go to [**Maps**](https://cloud.maptiler.com/maps/) and click the map you want to use. It can be any map, including a custom one.
    
2.  Under the map preview, click **Customize**. This opens the map in [Map Designer](https://docs.maptiler.com/guides/map-design/editor/).
    
3.  Go to **Layers** → **Terrain** and click the **Hillshade** layer.
    
    If your map doesn’t have this layer, [add a new layer](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/) from the `Terrain RGB` dataset.
    
4.  Adjust the light, colors, opacity, and method. Hover over a setting to see what it does.
    

![Hillshade customization](https://docs.maptiler.com/guides/map-design/terrain/hillshading/hillshade-settings.webp)

A few tips for a good result:

-   **Shadow color:** Match it to the colors of your map. For example, use deep blue in dark maps or soft ochre for a vintage look.
-   **Light altitude:** This is how high the “sun” is in the sky. A low sun creates longer, more dramatic shadows. This setting has no effect with the `Standard` and `Igor` methods.

Warning

Methods other than `Standard` need MapTiler SDK JS 3.3 or later, or MapLibre GL JS 5.5 or later. If your website or app uses an older version, update it first, or your map might stop working.

If you use the map as [raster tiles](https://docs.maptiler.com/guides/how-maps-work/raster-vector-tiles/) or static images, check the result at several zoom levels before you publish it. Not all methods and settings are available in raster output.

## Use multiple lights and colors

The **Multidirectional** method lights the terrain from several directions, each with its own color. It reveals details that are hidden in the shadow of a single light, which is useful in geological maps or for an artistic look.

![Example of multidirectional hillshade](https://docs.maptiler.com/guides/map-design/terrain/hillshading/hillshading-color-example.webp)

_Multidirectional hillshading with several colors_

To use it, set **Method** to `Multidirectional`. Then turn on the light directions you need and adjust each light:

![Multidirectional hillshading method](https://docs.maptiler.com/guides/map-design/terrain/hillshading/hillshade-settings-multidirectional.webp)

The panel has four directions. If you need more, [edit the layer’s JSON](https://docs.maptiler.com/guides/map-design/editor/json/) and add values to the arrays. For all properties, see the [hillshade layer reference](https://docs.maptiler.com/gl-style-specification/layers/#hillshade).

## Elevation data

Hillshading is calculated from [Terrain RGB](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/), our dataset that stores elevation as colors. To use your own elevation data instead, [change the data source](https://docs.maptiler.com/guides/map-design/editor/data-sources/) of the layer.
