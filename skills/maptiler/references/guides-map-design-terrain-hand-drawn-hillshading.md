# Source: https://docs.maptiler.com/guides/map-design/terrain/hand-drawn-hillshading/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Use hand-drawn hillshading | Guides | Map design"
description: "Add soft, artistic hillshading to the mountains in your map."
---

# Use hand-drawn hillshading

**Hand-drawn hillshading** gives mountains a soft, artistic look with smooth transitions between light and shadow. It imitates the manual shading technique of the Swiss cartographer Eduard Imhof.

![Landscape map with hillshading](https://docs.maptiler.com/guides/map-design/terrain/hand-drawn-hillshading/landscape-hillshade.webp)

_Our [Landscape](https://cloud.maptiler.com/maps/landscape-v4/) map with hand-drawn hillshading_

Unlike [standard hillshading](https://docs.maptiler.com/guides/map-design/terrain/hillshading/), the hand-drawn version is a set of finished images. You can change its opacity, brightness, and contrast, but not the direction of the light. It’s detailed up to **zoom level 12**.

## Add it to your map

The easiest way is to start with a map that already contains it: [Landscape](https://cloud.maptiler.com/maps/landscape-v4/), [Landscape Dark](https://cloud.maptiler.com/maps/landscape-v4-dark/), or [Landscape Vivid](https://cloud.maptiler.com/maps/landscape-v4-vivid/).

To add it to a different map:

1.  In [Map Designer](https://docs.maptiler.com/guides/map-design/editor/), [add a new layer](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/). Search for `hand drawn` and select the **Hand drawn hillshading** dataset.
    
2.  Switch from **Blocks** to **Verticality** and [move the layer down](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/#layer-order). Place it above the land and water layers, but below forests, grass, and glaciers, so that their colors cover the shading slightly.
    
3.  Adjust the look of the layer:
    
    -   **Opacity** makes the shading stronger or more subtle.
    -   **Contrast shift** makes the difference between light and shadow more visible.
    -   **Maximum brightness** and **Minimum brightness** make the shading darker or lighter, which is useful in dark maps.

## Combine it with standard hillshading

If people zoom in past level 12, the hand-drawn shading gets blurry. In the Landscape map, we solve this with two layers: the hand-drawn one fades out and the [standard hillshade](https://docs.maptiler.com/guides/map-design/terrain/hillshading/) fades in. To do the same in your map, set different opacity for different zoom levels in both layers. See [how to style by zoom range](https://docs.maptiler.com/guides/map-design/editor/layers/zoom-range/).
