# Source: https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Terrain RGB by MapTiler | Guides | Map tiling hosting | Data hosting"
description: "Global digital elevation model tileset for hillshading and terrain analysis."
---

# Terrain RGB by MapTiler

The MapTiler [Terrain RGB](https://cloud.maptiler.com/tiles/terrain-rgb-v2/) is a composite of high-resolution DEMs (Digital Elevation Models) with global coverage, curated and processed by our geodata team. Not only you can use this data to enrich your map styles with hill shade or colored slopes, but you can also use it in applications - such as elevation profiles, microwave link planning, etc. The MapTiler Terrain RGB covers the land, and [MapTiler Ocean RGB](https://cloud.maptiler.com/tiles/ocean/) covers the ocean floor. 

## How it works

MapTiler Terrain RGB tileset is available up to zoom level 14. Elevation data provides height above the sea level in meters for every single place in the world, measured for regions of approximately 30x30 meters. The elevation model is split into tiles and each tile has elevations encoded into standard RGB image format where each pixel color (red, green, blue) can be calculated into elevation.

Splitting DEM into raster tiles has all the advantages of a tiled map. The main one is low traffic for web applications because the browser loads only the tiles in the current view with appropriate resolution, and only downloads additional data when the user zooms in or pans the map.

If you open any tile from the tileset in an image viewer, you would see something like this:

![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/file_c4a29b77aa.webp)

Don’t be confused by the unusual look you will see at first glance: this is not yet a final product meant for direct viewing; it’s a base for adaptation.

## Application

As the data contains the encoded elevation values directly and it’s even possible to manipulate them on the fly, there are many areas of applications. We list the most common examples below, including interactive JavaScript tools.

### Hillshading

By adding the elevation data to your map, you can create a nice visual shaded relief. It’s even possible to change the hill shading colors and light direction, which you can do in our visual map style editor [Map Designer](https://www.maptiler.com/cloud/customize/).

DEM hillshading is already used in our [Outdoor map](https://www.maptiler.com/maps/#style=outdoor&mode=2d&position=5.97/46.09/8.67), which is available for free under [MapTiler maps](https://cloud.maptiler.com/maps/). See our interactive [hillshading example](https://www.maptiler.com/tools/hillshading/#7/46.165/9.459).

[![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/file_57f29c4d15.webp)](https://www.maptiler.com/tools/hillshading/#7/46.165/9.459)

MapTiler also provides the [Hillshading tileset](https://cloud.maptiler.com/tiles/hillshade/). However, you might want to use the RGB terrain tileset because it covers a bigger area of the Earth and allows you to customize the color of the hillshade. 

### Hypsometry

Hypsometry uses the measurement elevation and depth relative to mean sea level. The traditional color model used mostly for the relief model in geographical maps contains green color for lowlands, yellow for highlands, brown for mountains, and a different tone of blue for bathymetry. See our interactive [flood simulator](https://www.maptiler.com/tools/hypsometry/#8/46.16/9.46) as an application example.

![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/file_ce4d6cefd9.webp)

### Terrain profiles

Terrain profiles have a wide range of applications. You can use them for trip planning, terrain analysis, microwave links planning, pipelines, and electric wires planning, etc. You can use MapTiler SDK JS to implement an [elevation profile control](https://docs.maptiler.com/sdk-js/modules/elevation-profile/) like this:

![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/elevation-profile-control.webp)
