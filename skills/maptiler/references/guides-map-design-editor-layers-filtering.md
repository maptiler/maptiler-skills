# Source: https://docs.maptiler.com/guides/map-design/editor/layers/filtering/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Filter layers | Guides | Map design"
description: "Choose which map features a layer shows in Map Designer."
---

# Filter layers

Filters decide which features a layer shows. Use them to keep only what you need, for example lakes without rivers, or one country instead of all.

## Filter a layer

1.  In Map Designer, go to **Layers** (Alt + L), select a layer, and open its **Data** tab. The map switches to an inspect view: features in green are in the layer, features in red aren’t.
2.  Click the plus button next to **Filter** and choose an attribute.
3.  Click the values to include or exclude them. To keep just one value, hover over it and click the circle on the right.

![Water layer filtered to a single class, with the Select only this value button](https://docs.maptiler.com/guides/map-design/editor/layers/filtering/17328873889937_47731b1da6.webp)

The most common attribute in MapTiler data is `class`, which sorts features by type. For example, the `water` layer has classes such as `lake`, `ocean`, and `river`. Other attributes depend on the layer. You can look them up in the [MapTiler Planet schema](https://docs.maptiler.com/schema/planet-v4/).

Note

Older [v3 maps](https://docs.maptiler.com/updates/deprecated/#map-version) have different layer names, attributes, and values. Look them up in the [Planet v3 schema](https://docs.maptiler.com/schema/planet/).

## Find out what to filter by

If you don’t know which attribute to use, click a feature on the map while the **Data** tab is open. You’ll see all its attributes and whether the layer includes it. Click a value to copy it, then paste it into a filter.

![Attributes of a water feature shown on the map](https://docs.maptiler.com/guides/map-design/editor/layers/filtering/17327075915281_9adf1e5d88.webp)

## Filter by values that aren’t listed

Attributes with many different values, such as names or country codes, show only **All values** and **No value**. To filter by a specific value:

1.  Type the value into **Add values** and press Enter. The value has to match the data exactly, including uppercase and lowercase letters.
2.  Hover over the value you added and click the circle to select only this value.

**No value** stands for features that don’t have the attribute at all. Exclude it when you filter labels by name, so that features without a name don’t stay in the layer.

## Combine filters

When a layer has two or more filters, **Filter logic** sets how they work together:

-   **All:** A feature has to match every filter. For example, `iso_a2` is `CA` and `level` is `0` gives you the outline of Canada without its provinces.
-   **Any:** One matching filter is enough. For example, use it to select borders that have a country on either their left or right side.

If you need more complex conditions, write the filter in the [JSON editor](https://docs.maptiler.com/guides/map-design/editor/json/).

## Filter data without attribute details

For some of your own datasets, Map Designer doesn’t know which attributes they contain, so there’s no list to choose from. In that case, type the attribute, the condition, and the value yourself.
