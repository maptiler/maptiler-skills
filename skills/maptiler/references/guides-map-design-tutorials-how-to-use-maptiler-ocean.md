# Source: https://docs.maptiler.com/guides/map-design/tutorials/how-to-use-maptiler-ocean/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Customize an ocean map | Guides | Map design"
description: "Build your own maritime map with detailed ocean depth data."
---

# Customize an ocean map

Most web maps show the ocean as a flat blue area. Our [Ocean map](https://cloud.maptiler.com/maps/ocean-v4/) shows the whole sea floor, with depth contours, labels, and shaded relief. In this tutorial, you’ll learn how to turn it into your own maritime map.

To follow along, open the map in Map Designer:

[Open Ocean map in editor](https://cloud.maptiler.com/maps/editor?map=ocean-v4)

Note

This tutorial uses the current Ocean map. If you have a map based on the older version, you’ll find the depth layers in the **Water** block, and there are no grid lines. [Which version is my map?](https://docs.maptiler.com/updates/deprecated/#map-version)

## Change the look of the sea floor

Go to **Layers** → **Ocean** and click the **Ocean RGB** layer. Its **Visualization** offers two options:

-   **Hillshade** draws light and shadows, so the sea floor looks three-dimensional. You can adjust the light, colors, and opacity. See the [hillshading guide](https://docs.maptiler.com/guides/map-design/terrain/hillshading/).
-   **Color relief** colors the sea floor by depth. Choose one of the presets in **Color ramp**, or create your own. See the [color relief guide](https://docs.maptiler.com/guides/map-design/terrain/color-relief/).

![Adjusting the Ocean map's color ramp](https://docs.maptiler.com/guides/map-design/tutorials/how-to-use-maptiler-ocean/ocean-color-ramp.webp)

## Change the depth colors and labels

The blue shades come from separate layers in the **Ocean** block, one for each range of depth: from the lightest for `-25m to -50m` to the darkest for `-9500m to -12000m`. Click a layer to change its color. To change the shade of all of them at once, click the **Ocean** block and use the color sliders.

The numbers on the contour lines are in the **Depth labels** layer. They’re lighter in deep water to stay readable on the dark background. If you change the depth colors, check the labels too.

![Ocean depth labels styling](https://docs.maptiler.com/guides/map-design/tutorials/how-to-use-maptiler-ocean/ocean-depth-labels.webp)

## Change or hide the grid

The **Grid** block contains meridians, parallels, the tropics, and their labels. Click the block to change the colors and fonts of the whole grid, or expand it to work with individual lines. To remove the grid, click the eye icon next to the block.

![Adjusting the grid lines](https://docs.maptiler.com/guides/map-design/tutorials/how-to-use-maptiler-ocean/ocean-grid.webp)

## Add country borders

The Ocean map has no country borders, but you can add them from [MapTiler Planet](https://docs.maptiler.com/schema/planet-v4/):

1.  In **Layers**, click the plus button and select **Layer**.
    
2.  Search for `country_border`, select it, and click **Continue**.
    
3.  Scroll to **Filter maritime** and click `True` to exclude it. This removes the borders that countries have at sea, so you’ll only see the borders on land.
    
4.  Click **Continue**, and then **Add layer**.
    
5.  Adjust the color and width of the line.
    

To show the names of the countries, add the `country_label` layer in the same way.

![Adding country borders to Ocean map](https://docs.maptiler.com/guides/map-design/tutorials/how-to-use-maptiler-ocean/ocean-country-borders.webp)

## Use your map

When done, you can [publish](https://docs.maptiler.com/guides/map-design/how-to-publish-a-map/) your custom map and share it with the world. The options are the same as when [using a ready-made map](https://docs.maptiler.com/guides/using-map/).

Tip

The easiest way is to add the map to your website [as an iFrame](https://docs.maptiler.com/guides/using-map/iframe/).
