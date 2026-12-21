# Source: https://docs.maptiler.com/guides/map-design/feature-highlighting/drop-shadow/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Coastline effects | Guides | Map design"
description: "Add a glow or a drop shadow to coastlines."
---

# Coastline effects

Coastline effects make land stand out from the sea. You can add two of them to your map, separately or together:

-   [A glow](#gradient) that slowly fades from the coast into the sea, also called a coastal vignette
-   [A drop shadow](#drop-shadow) that lifts the land above the water

![Glow along the coast of Europe](https://docs.maptiler.com/guides/map-design/feature-highlighting/drop-shadow/coastline-enhancement.webp)

## Use a map that has both effects

The easiest way is to start with the [Landscape](https://cloud.maptiler.com/maps/landscape-v4/) map. It already has the glow and the shadow, and so do its variants [Landscape Dark](https://cloud.maptiler.com/maps/landscape-v4-dark/) and [Landscape Vivid](https://cloud.maptiler.com/maps/landscape-v4-vivid/).

Open it in Map Designer, go to **Layers** (Alt + L), and find the **Land** block. Change the **Land Gradient** layer to adjust the glow and the **Land shadow** layer to adjust the shadow.

## Add a glow

To add the glow to another map, you need two layers: the glow itself, and the land that covers the part of the glow you don’t want to see.

1.  Open your map in Map Designer, go to **Layers** (Alt + L), and [add a new layer](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/) from **Land Gradient**. For dark maps, use **Land Gradient Dark**.
2.  Add another layer from **Land** > `land`. Set its fill to the color of the land in your map. You’ll find this color in the **Background** layer.
3.  Open the **Verticality** tab and [move both layers](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/#layer-order) to the bottom, just above **Background**. **Land** has to be above **Land Gradient**.
4.  Select the **Water** layer, open its **Data** tab, and add a filter by `class`. Click `ocean` to exclude it. The glow now replaces the plain color of the sea, while lakes and rivers stay as they are.

If the land turns blue, check the order of the layers. If you can’t see the glow at all, the sea is still in one of the water layers.

To adjust the glow, select **Land Gradient** and change these properties:

-   **Opacity:** Makes the glow weaker. You can also [change it with the zoom level](https://docs.maptiler.com/guides/map-design/editor/layers/zoom-range/).
-   **Hue shift:** Changes the color.
-   **Saturation shift:** Makes the color more vivid or closer to gray.

![Land Gradient properties with a changed hue](https://docs.maptiler.com/guides/map-design/feature-highlighting/drop-shadow/customize.webp)

## Add a drop shadow

The shadow is an outline of the land, moved slightly to the side and partly hidden under the land itself.

1.  If your map already has the glow, skip this step. Otherwise, add the **Land** layer and exclude `ocean` from the **Water** layer as described in [Add a glow](#gradient), just without **Land Gradient**. Then change the color of **Background** to the color of your water, so that the sea stays blue.
2.  Right-click the **Land** layer and select **Duplicate**. Rename the lower one of the two layers to “Land shadow”.
3.  In the **Style** tab of **Land shadow**, change **Visualization** to **Line** and choose a darker shade of your water color.
4.  In **Layout**, set both values of **Translate** to 1.5. This moves the shadow to the right and down. With a higher number, the land looks higher above the water.

To keep the shadow in balance when people zoom in, style **Translate** by zoom level, for example 1 px at zoom 3 and 1.5 px at zoom 5.

![Land with a drop shadow](https://docs.maptiler.com/guides/map-design/feature-highlighting/drop-shadow/10_shadow.png)
