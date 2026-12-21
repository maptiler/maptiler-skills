# Source: https://docs.maptiler.com/guides/map-design/icons/patterns/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Map patterns | Guides | Map design"
description: "Use ready-made map patterns or upload your own."
---

# Map patterns

Map patterns are repeating images that fill [polygon features](https://docs.maptiler.com/guides/how-maps-work/vector-feature/), such as forests or parks. They help people tell apart areas with similar colors, and they make the map easier to read for people with color blindness.

![Patterns in Toner map](https://docs.maptiler.com/guides/map-design/icons/img/pattern-toner.webp)

_Patterns used in our monochrome [Toner map](https://cloud.maptiler.com/maps/toner-v2/)_

## Prepare your pattern

Use an external pattern library (check its license), or draw your own pattern in a graphic design program. Keep in mind:

-   **Seamless design:** The image must tile perfectly, so that it repeats without visible edges.
-   **Fixed colors:** Patterns are raster images, so you can’t change their colors in the map.
-   **Even dimensions:** Use an even number of pixels (for example 24×24 or 48×48 px) to keep the pattern sharp when it’s scaled down.

Other requirements are the same as for [raster icons](https://docs.maptiler.com/guides/map-design/icons/prepare-custom-icons/#raster).

## Upload your pattern

Patterns are stored in icon sets, together with icons. [Upload your files](https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/#add) to a new set, or to an existing set with raster icons.

**SVG files** must be converted to raster during the upload. To do that, turn off the **Customizable icons (SDF sprite)** option in the upload dialog:

![Turn off customizability for vector icons](https://docs.maptiler.com/guides/map-design/icons/img/customizable-vector-icons.png)

If you leave the option on, the image will look blurry and lose its colors.

## Use a pattern in a map

You can apply a pattern to any layer with **Visualization** set to `Polygon`:

1.  In **Layers**, right-click the layer and select **Duplicate**.
    
    The copy will hold the pattern, while the original layer keeps its fill color underneath. If your pattern has no transparent parts, you can skip this step.
    
2.  In the copy, go to the **Fill** section and click the **Pattern** field.
    
3.  Select your icon set in the drop-down and click your pattern.
    

![Editing a pattern](https://docs.maptiler.com/guides/map-design/icons/img/pattern-edit.webp)

To see the pattern on your website or in your app, [save and publish the map](https://docs.maptiler.com/guides/map-design/how-to-publish-a-map/).
