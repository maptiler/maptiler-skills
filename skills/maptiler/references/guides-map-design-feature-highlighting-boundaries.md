# Source: https://docs.maptiler.com/guides/map-design/feature-highlighting/boundaries/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Highlight a country | Guides | Map design"
description: "Fill, outline, or mask a country on your map."
---

# Highlight a country

You can highlight a country in three ways:

-   [Fill it with a color](#fill)
-   [Outline its border](#outline)
-   [Cover all other countries](#mask), so that only the selected one stands out

All three use the [Countries dataset](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/maptiler-countries-dataset/) from Catalog, so they work with any map, including your custom ones.

## Fill a country with a color

1.  Open your map in Map Designer and go to **Layers** (Alt + L).
2.  Click the plus button and select **Layer**. Search for “countries”, open **Countries**, and select `administrative`.
3.  Filter the data to a single country:
    -   In **Filter iso\_a2**, type the two-letter country code, such as `CA` for Canada, and press Enter. Then hover over the code and click the circle to select only this value. You can look up the code in the [ISO 3166 list](https://www.iso.org/obp/ui/#search).
    -   In **Filter level**, select only `0`. This is the country as a whole. Other levels are its regions.
4.  Name the layer, for example “Canada”, and add it to the map.
5.  Change the fill color of the layer. To keep roads and other details visible, lower the opacity.
6.  Open the **Verticality** tab and [move the layer down](https://docs.maptiler.com/guides/map-design/editor/layers/new-layer/#layer-order), at least below the labels. The new layer is on top and covers everything else.

![Canada filled with a color in the Dataviz map](https://docs.maptiler.com/guides/map-design/feature-highlighting/boundaries/17594976863377_8e5d39233f.webp)

To highlight more countries in the same color, add their codes to the same filter.

Before you [publish the map](https://docs.maptiler.com/guides/map-design/how-to-publish-a-map/), set its [default view](https://docs.maptiler.com/guides/map-design/editor/default-view/) to the highlighted country. Otherwise, it opens with the whole world.

## Outline a country

1.  Add a layer with the selected country as described in [Fill a country with a color](#fill). If you already have one, right-click it and select **Duplicate**.
2.  In the **Style** tab, change **Visualization** to **Line**.
3.  Set the color and width. A line that looks good in a close view is often too thick when the map is zoomed out, so consider [styling the width by zoom level](https://docs.maptiler.com/guides/map-design/editor/layers/zoom-range/).

The line follows the whole country, including its coast and islands.

## Cover other countries

This way you keep the map details of one country and fade out the rest of the world.

1.  Add a new layer with **Countries** > `administrative`, the same way as in [Fill a country with a color](#fill).
2.  Set the filters to everything except your country:
    -   In **Filter iso\_a2**, add the country code and click it, so that it turns red. Leave **All other values** green.
    -   In **Filter level**, select only `0`.
3.  Set the fill color to white and the opacity to about 65%. For satellite imagery or dark maps, try black.
4.  Move the layer below the labels.

To make the border more visible, also [outline the country](#outline).

![France highlighted on satellite imagery, with other countries covered](https://docs.maptiler.com/guides/map-design/feature-highlighting/boundaries/17735292837137_00ffcf963d.webp)

### Hide labels in other countries

Labels stay visible in the covered countries. To keep only the labels in your country, go through the label layers, such as **City labels** and **Country labels**. In the **Data** tab of each one, add a filter by `iso_a2` and select only your country code.

In [v3 maps](https://docs.maptiler.com/updates/deprecated/#map-version), only country labels have the `iso_a2` attribute. For cities and other places, you need the `within` expression in the [JSON editor](https://docs.maptiler.com/guides/map-design/editor/json/). It keeps only the labels inside a polygon that you provide as GeoJSON. Add it to the conditions in the layer’s `filter`:

```json
[
  "within",
  {
    "type": "Polygon",
    "coordinates": [
      [
        [-5.2, 48.5],
        [2.5, 51.2],
        [8.3, 49.0],
        [7.6, 43.7],
        [3.0, 42.4],
        [-1.8, 43.4],
        [-5.2, 48.5]
      ]
    ]
  }
]
```

Use a simplified shape of the country. A polygon with too much detail makes the map slower.
