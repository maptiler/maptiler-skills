# Source: https://docs.maptiler.com/guides/map-reference/raster-tile-sizes/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Raster tile sizes: 512 vs 256 px | Guides | Map reference"
description: "Choose between 512 px, 256 px, and high-resolution raster tiles."
---

# Raster tile sizes: 512 vs 256 px

MapTiler maps are vector maps, but you can also request them as raster tiles that are rendered on the fly – for software that can’t display vector maps, or for compatibility reasons. Two options in the request URL change how the raster tile is rendered: the **tile size** (512 or 256 px) and the **HiDPI** version (`@2x`).

This only applies to maps rendered on the fly by the [Maps API](https://docs.maptiler.com/cloud/api/maps/) and MapTiler Server. Pre-generated raster tilesets don’t have these options.

Tip

If your app can display vector maps, use them instead. Vector maps are rendered on the device, so they stay sharp on every screen. See [raster vs vector tiles](https://docs.maptiler.com/guides/how-maps-work/raster-vector-tiles/).

## Tile size: 512 vs 256 px

By default, MapTiler renders each raster tile as a 512×512 px image. To get a 256×256 px image instead, add `256/` before the zoom level in the URL:

```text
https://api.maptiler.com/maps/streets-v4/{z}/{x}/{y}.png        # 512 px
https://api.maptiler.com/maps/streets-v4/256/{z}/{x}/{y}.png    # 256 px
```

Both sizes show labels and lines at **the same size**. The only difference is the area that one tile covers: a 512 px tile covers the area of four 256 px tiles.

-   **512 px** – the MapTiler standard. Use it whenever your viewer supports it: it needs fewer requests to fill the screen, so the map loads faster.
-   **256 px** – the legacy industry standard. Use it only if your app can’t handle larger tiles.

Map styles number their zoom levels for 512 px tiles. If you use 256 px tiles, shift the zoom level by one to get the same look. Learn more about [map resolution and zoom](https://docs.maptiler.com/guides/how-maps-work/map-resolution/).

## HiDPI/Retina tiles (@2x)

To get a HiDPI (also called “Retina”) tile, add `@2x` before the file extension:

```text
https://api.maptiler.com/maps/streets-v4/{z}/{x}/{y}@2x.png
```

A HiDPI tile shows **the same area and content** as the standard tile, but with twice the pixels in each direction. Lines and labels look sharper on screens with very fine pixels, such as phones and high-resolution laptops.

How many pixels a screen needs to show content at the intended size is called the _device pixel ratio_. `@2x` tiles match a ratio of 2. Screens with other ratios, such as 1.5 or 3, scale the tiles, so they don’t look perfectly sharp – another reason to prefer vector maps.

`@2x` also works for images from the [Static Maps API](https://docs.maptiler.com/cloud/api/static-maps/).

## Visual comparison

![The same area of France rendered as 256 px, 512 px, 256 px @2x, and 512 px @2x tiles. The 512 px tiles cover a larger area; the @2x tiles show the same area with bigger labels.](https://docs.maptiler.com/guides/map-reference/raster-tile-sizes/tile-sizes-comparison.webp)

## Set up your viewer for 512 px tiles

If you switch from 256 px to 512 px tiles, tell your map viewer the new tile size too. Otherwise, the viewer squeezes each 512 px tile into a 256 px slot.

You can spot it by the labels: if they’re tiny and hard to read, the viewer isn’t set up for 512 px tiles. A wrongly set viewer also sends up to 4× more requests than needed.

![Map of Zurich with 512 px tiles. Left: viewer set up incorrectly, with tiny labels. Right: viewer set up correctly, with readable labels.](https://docs.maptiler.com/guides/map-reference/raster-tile-sizes/512px-tiles-incorrect-vs-correct.webp)

To fix it, set the tile size in your viewer:

-   **Leaflet:** `tileSize: 512` and `zoomOffset: -1` in the tile layer options. See the [Leaflet example](https://docs.maptiler.com/leaflet/examples/raster-tiles-in-leaflet-js/).
-   **OpenLayers:** `tileSize: 512` in the XYZ source. See the [OpenLayers example](https://docs.maptiler.com/openlayers/examples/raster-tiles-in-openlayers/).
-   **MapLibre GL JS:** raster sources use 512 px by default, so remove any `tileSize: 256` setting.
-   **Other software:** look for a tile size setting. If there isn’t one, use 256 px tiles instead.

## Which one to use

1.  **Vector maps**, whenever your app can display them.
2.  **512 px raster tiles**, if you need raster. This is the best choice in most cases.
3.  **256 px raster tiles**, only for older software that can’t use larger tiles.
4.  **`@2x` tiles** on top of either size, if you want a sharper map on high-resolution screens and your viewer supports them.

The [TileJSON](https://docs.maptiler.com/guides/maps-apis/maps-platform/tilejson-for-map-tiles/) for each map is available for both tile sizes, so viewers that read TileJSON set up the tile URLs for you.
