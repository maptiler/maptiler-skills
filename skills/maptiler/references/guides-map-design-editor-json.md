# Source: https://docs.maptiler.com/guides/map-design/editor/json/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Edit style JSON | Guides | Map design"
description: "Edit the JSON of a map layer and fix expressions."
---

# Edit style JSON

Every layer in your map is defined in JSON. The JSON editor in Map Designer lets you change what the visual controls can’t, such as complex expressions.

## Open the JSON editor

Select a layer and press Alt + E, or click **{ }** at the bottom of the layer panel. The editor shows only the layers you selected. Your changes appear on the map right away.

If the code has an error, it’s marked in red. Hover over it to see what’s wrong.

The JSON follows the [GL Style Specification](https://docs.maptiler.com/gl-style-specification/layers/). To edit the whole style at once, download it from the menu in the top bar.

## Properties set by expression

Some properties show **Set by expression** instead of a value. It means their value is calculated, for example from the data or from the zoom level, in a way the visual controls can’t display. Click it to open the code of that property in the JSON editor.

![Text field and size of a label layer set by expression](https://docs.maptiler.com/guides/map-design/editor/json/17141988230673_edb75ebbc6.webp)

To learn how to write them, see [Expressions](https://docs.maptiler.com/gl-style-specification/expressions/).

## Find your way in long code

-   **Focus** shows only one part of the layer: `layout`, `paint`, or `filter`.
-   **Search** (the magnifier icon) finds text in the code. In its options, you can switch to find and replace, or use regular expressions.
