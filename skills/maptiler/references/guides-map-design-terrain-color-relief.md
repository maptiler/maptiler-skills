# Source: https://docs.maptiler.com/guides/map-design/terrain/color-relief/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Style color relief | Guides | Map design"
description: "Color the terrain in your map by elevation."
---

# Style color relief

**Color relief** colors the map by elevation, like in a school atlas: for example green lowlands, brown mountains, and white peaks. Unlike [hillshading](https://docs.maptiler.com/guides/map-design/terrain/hillshading/), it doesn’t add any light or shadows.

![Map with and without color relief](https://docs.maptiler.com/guides/map-design/terrain/color-relief/color-relief-compare.webp)

_Our [Topo](https://cloud.maptiler.com/maps/topo-v4/) map with color relief (left) and with hillshading (right)_

Warning

Color relief needs MapTiler SDK JS 3.4 or later, or MapLibre GL JS 5.6 or later. If your website or app uses an older version, update it first, or your map might stop working.

## Add color relief

1.  In your MapTiler account, go to [**Maps**](https://cloud.maptiler.com/maps/) and click the map you want to use. It can be any map, including a custom one.
    
2.  Under the map preview, click **Customize**. This opens the map in [Map Designer](https://docs.maptiler.com/guides/map-design/editor/).
    
3.  Go to **Layers** → **Terrain** and click the **Hillshade** layer. To keep the shadows as well, right-click the layer, select **Duplicate**, and work with the copy.
    
    If your map doesn’t have this layer, [add a new layer](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/) from the `Terrain RGB` dataset.
    
4.  Set **Visualization** to `Color relief`.
    
5.  Click the **Color ramp** field and choose one of the presets.
    

![Color ramp settings](https://docs.maptiler.com/guides/map-design/terrain/color-relief/hillshade-settings-color-relief.webp)

If you can’t see the colors, check the **Visibility** and **Opacity** of the layer. In some maps, such as [Landscape](https://cloud.maptiler.com/maps/landscape-v4/), the layer only appears when you zoom in.

## Customize the colors

To change the colors, create a custom ramp or edit a preset. Each color in the ramp belongs to an elevation, and the colors between them blend together. You can also edit the values in the [layer’s JSON](https://docs.maptiler.com/guides/map-design/editor/json/).

![Custom color ramps](https://docs.maptiler.com/guides/map-design/terrain/color-relief/hillshade-settings-color-relief-custom.webp)

The presets cover the whole world, from sea level to Mount Everest. In a flat region, such as the Netherlands, all places would have almost the same color. To make the differences visible, remove the elevations that aren’t in your region and choose more contrasting colors for the rest:

![Color ramp breakpoints](https://docs.maptiler.com/guides/map-design/terrain/color-relief/hillshade-settings-color-relief-ramps.webp)

## Combine it with shading

Color relief looks flat on its own. To make it look three-dimensional, combine it with one of these layers:

-   [**Hillshade**](https://docs.maptiler.com/guides/map-design/terrain/hillshading/) for sharp, realistic shadows. Place it above the color relief and lower its opacity.
-   [**Hand-drawn hillshade**](https://docs.maptiler.com/guides/map-design/terrain/hand-drawn-hillshading/) for soft, artistic shadows.

![Terrain styling techniques combined](https://docs.maptiler.com/guides/map-design/terrain/color-relief/styling-combined.webp)

_From left to right: color relief, color relief with hand-drawn hillshade, color relief with hillshade_

## Elevation data

Color relief is calculated from [Terrain RGB](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/), our dataset that stores elevation as colors.

The [Ocean](https://cloud.maptiler.com/maps/ocean-v4/) map also uses [Ocean RGB](https://cloud.maptiler.com/tiles/ocean-rgb/), which contains the depth of the sea. In this map, you can set separate colors for the land and for the sea floor.
