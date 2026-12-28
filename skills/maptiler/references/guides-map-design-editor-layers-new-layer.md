# Source: https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add a new style layer | Guides | Map design"
description: "Add a new layer to your map in Map Designer."
---

# Add a new style layer

A style layer takes features from a data source, such as countries or house numbers, and draws them on your map. Add one when your map doesn’t show something you need, or when you want to style a part of the data separately, for example a single country.

This guide adds a layer with all countries from the Countries dataset in Catalog. The same steps work for any data source, including [your own data](https://docs.maptiler.com/guides/map-design/editor/data-sources/).

## Add a layer

1.  Open your map in Map Designer and go to **Layers** (Alt + L).
2.  Click the plus button next to the search field and select **Layer**.
3.  Choose the source layer, which is the part of a data source you want to draw. The dialog lists the data sources in your map first, then your own data and Catalog. For this example, search for “countries”, open **Countries**, and select `administrative`.
4.  Choose which features to include:
    -   **Geometry:** Some source layers contain more than one geometry type. Pick the one you want to style. See [Geometry vs visualization](#geometry-vs-visualization).
    -   **Filters:** Features in green are included, features in red aren’t. For countries without their regions, go to **Filter level** and select only `0`. To learn more, see [Filter layers](https://docs.maptiler.com/guides/map-design/editor/layers/filtering/).
5.  Choose a parent block, a visualization, and a name for the layer. The block only organizes the layer list. It doesn’t affect the map.
6.  Click **Add layer**.

![Last step of the Add layer dialog with a parent block, visualization, and layer name](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/17476070641809_03639ceb0f.webp)

The new layer has a default color and covers everything below it, so the next two things to do are usually:

-   [Style the layer](https://docs.maptiler.com/guides/map-design/editor/layers/styling/).
-   Move the layer below the labels and roads. See [Change the layer order](#layer-order).

If you can’t see the new layer, check that you’re looking at a place that has data, and that the filters don’t exclude all features.

## Change the layer order

The order in the **Verticality** tab is the order on the map: the first layer is drawn on top. Select a layer and press Alt + ↓ or Alt + ↑ to move it. You can also right-click the layer and select **Move**.

## Geometry vs visualization

**Geometry** is the shape stored in the data. **Visualization** is how the layer draws that shape. The geometry decides which visualizations you can use:

| **Geometry** | **Visualization** |
| --- | --- |
| Point | Symbol, Point, Heatmap |
| LineString | Line, Symbol, Heatmap |
| Polygon | Polygon, Line, Extrusion, Symbol |
| Terrain | Hillshade, Color relief |
| Raster | Raster |

The same data can look very different depending on this choice. For example, a lake is a polygon in the data. With the Polygon visualization, the layer fills its area. With the Line visualization, it draws only the shoreline.

You can change both later: the visualization in the **Style** tab of the layer, the geometry in the **Data** tab. For details on each visualization, see the [GL Style Specification](https://docs.maptiler.com/gl-style-specification/layers/#type).
