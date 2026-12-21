# Source: https://docs.maptiler.com/guides/map-design/editor/layers/zoom-range/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Style by zoom range | Guides | Map design"
description: "Change colors, widths, and text sizes with the zoom level."
---

# Style by zoom range

A line that looks good in a city view is often too thick on a world map. With zoom range styling, a property such as color, width, or text size changes as people zoom in and out.

## Set up zoom range styling

1.  In Map Designer, go to **Layers** (Alt + L) and select a layer.
2.  Hover over a property, such as **Color** or **Width**, and click the three dots next to it.
3.  Click the plus button next to **Zoom range styling**.
4.  Set a zoom level and a value on each row. Each row is a stop: the point where the property has exactly this value. Click the plus button below the rows to add more.
5.  Choose how the values change between the stops. See [Transitions between stops](#transitions).
6.  Zoom in and out to check the result. The vertical line in the chart shows your current zoom level.

![Width settings with five zoom stops for a country border](https://docs.maptiler.com/guides/map-design/editor/layers/zoom-range/17583042991377_0351e6e76d.webp)

Below the first stop and above the last one, the property keeps the value of the nearest stop.

Not every property can change with zoom. If it can’t, its settings say **Zoom range styling not supported**.

## Transitions between stops

-   **Linear interpolation** changes the value evenly. It’s a good default for colors.
-   **Exponential interpolation** changes the value faster towards the higher stop when the base is above 1. Use it for line widths, because the map scale doubles with each zoom level.
-   **Cubic Bezier interpolation** lets you shape the curve yourself, for example to start slowly and speed up.
-   **Steps** has no transition. The value stays the same and jumps at the next stop.

Some properties, such as patterns or text alignment, have no values in between, so they only offer **Steps**.

For the exact formulas, see [interpolate](https://docs.maptiler.com/gl-style-specification/expressions/#interpolate) in the GL Style Specification.

## Hide a layer at some zoom levels

If you want a layer to disappear at some zoom levels, you don’t need zoom range styling. Drag the ends of the **Visibility** slider at the top of the **Style** tab.
