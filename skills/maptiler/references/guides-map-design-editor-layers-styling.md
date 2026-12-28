# Source: https://docs.maptiler.com/guides/map-design/editor/layers/styling/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Style layers | Guides | Map design"
description: "Change colors, lines, labels, and other layer styles in maps."
---

# Style layers

Change colors, line widths, labels, and other properties of each layer in your map. To change the look of the whole map at once, use [Quick edits](https://docs.maptiler.com/guides/map-design/editor/) instead.

## Style a layer

1.  In Map Designer, go to **Layers** (Alt + L) and select a layer.
2.  In the **Style** tab, click a color to open the color picker, or change any other property.

![Color picker open for the fill color of a water layer](https://docs.maptiler.com/guides/map-design/editor/layers/styling/17414968501009_f677981e01.webp)

The properties you can change depend on how the layer is drawn. You’ll see it in **Visualization**.

### Polygons

Areas such as water, forests, or buildings have a **Fill** and an **Outline**. Instead of a plain color, you can also fill them with a [pattern](https://docs.maptiler.com/guides/map-design/icons/patterns/).

### Lines

Lines such as roads and borders have no fill. You change them with the **Outline** properties: color, opacity, and width.

For a dashed line, choose one of the presets in **Style**. If none of them fits, open **Advanced outline properties** and set your own **Dasharray**. The first number is the length of the dash, the second is the gap. For example, `2, 1` draws dashes twice as long as the gaps. Both are multiples of the line width.

![Dasharray property in the advanced outline properties of a border layer](https://docs.maptiler.com/guides/map-design/editor/layers/styling/17414985484817_b31ad1d145.webp)

### Labels and icons

Symbol layers can have a text, an icon, or both, and you style each one separately. **Fill** sets the color, **Outline** adds a halo that keeps the text readable on a busy background.

To move labels or control how they overlap, scroll down to **Layout**. To use your own icons, see [Custom icons](https://docs.maptiler.com/guides/map-design/icons/).

### Raster styling

For images such as satellite imagery, you can adjust contrast, hue, saturation, and brightness of the whole layer.

![Raster properties of the Satellite layer](https://docs.maptiler.com/guides/map-design/editor/layers/styling/17414968520849_9b0ebe6808.webp)

### Terrain

Terrain layers have their own guides: [Hillshading](https://docs.maptiler.com/guides/map-design/terrain/hillshading/) and [Color relief](https://docs.maptiler.com/guides/map-design/terrain/color-relief/).

## Style multiple layers at once

You can style several layers together if they have the same visualization, for example all label layers.

1.  Select the first layer, then hold Shift and click the last one to select everything between them. To pick individual layers, hold Ctrl (Cmd on Mac) instead.
2.  Properties with different values show **Mixed**. Click one to reset it, then set a new value for all selected layers.

## Style by zoom level

You can give a property different values at different zoom levels, such as thinner borders when the map is zoomed out. See [Style by zoom range](https://docs.maptiler.com/guides/map-design/editor/layers/zoom-range/).
