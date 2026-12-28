# Source: https://docs.maptiler.com/guides/map-design/worldview/units/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Worldview | Guides | Map design"
description: "Adapt your map: language, units, and disputed borders."
---

# Worldview

The **Worldview** settings adapt your map to the people who will use it. You can change the language of the labels, the units of elevation, and the way disputed borders are drawn.

In [Map Designer](https://docs.maptiler.com/guides/map-design/editor/), open **Settings** (Alt + S). **Worldview** is the first section.

![Worldview settings in the Settings panel](https://docs.maptiler.com/guides/map-design/worldview/units/21513603860113_b40fd72b12.webp)

## Language and translation

**Language** changes the labels in the whole map, and **Translation** adds a second language under the first one. See [how to change the map language](https://docs.maptiler.com/guides/map-design/worldview/language/).

## Units

**Units** switches elevation labels between meters and feet, both for mountain peaks and contour lines. You’ll only see this setting if your map contains elevation, such as [Outdoor](https://cloud.maptiler.com/maps/outdoor-v4/), [Winter](https://cloud.maptiler.com/maps/winter-v4/), [Topo](https://cloud.maptiler.com/maps/topo-v4/), or [Ocean](https://cloud.maptiler.com/maps/ocean-v4/).

If the setting shows `Mixed`, some layers in the map use meters and others use feet. Select one of the units to use it everywhere.

To show elevation in a map that doesn’t have it, [add a new layer](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/) from the [Contours](https://docs.maptiler.com/schema/contours/) dataset.

## Borders

**Borders** draws disputed borders from the point of view of a selected country. See [how to show disputed borders](https://docs.maptiler.com/guides/map-design/worldview/borders/).
