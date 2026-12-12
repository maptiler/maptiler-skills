# Source: https://docs.maptiler.com/guides/how-maps-work/map-resolution/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Map resolution and zoom | Guides"
description: "Detailed explanation of map resolution and zoom level scales."
---

# Map resolution and zoom

Map **resolution** defines the level of detail visible on a map at a specific **zoom level**. MapTiler uses a tiling system based on the Spherical Mercator projection (EPSG:3857), where the world is divided into a [pyramid of tiles](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/) across different zoom levels. As you increase the zoom level, the resolution also increases, providing more detail for a smaller geographic area.

## Zoom levels explained

As resolution is directly tied to zoom level, it’s necessary to understand what are the zoom levels, what’s visible on each, and also how they behave depending on data type:

-   **Raster tiles**: Pre-rendered images with a fixed resolution per tile. If you zoom beyond the maximum available tile zoom, the map will appear pixelated as the device stretches the existing pixels.
-   **Vector tiles**: Contain mathematical points and lines, making them resolution-independent. Labels and features remain sharp at any scale, though the _density of data_ is managed by the zoom level to maintain readability and performance.

The table below lists the zoom levels with clickable examples for both types of data.

| Zoom | View | What’s visible | Raster map | Vector map |
| --- | --- | --- | --- | --- |
| **0–3** | Global | Entire Earth, continents, and oceans. | [![Satellite 0-3](https://docs.maptiler.com/guides/how-maps-work/map-resolution/0-3-satellite.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/0-3-satellite.webp) | [![Vector 0-3](https://docs.maptiler.com/guides/how-maps-work/map-resolution/0-3-vector.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/0-3-vector.webp) |
| **4–5** | Continental | Large-scale geographical features and broad weather patterns. | [![Satellite 4-5](https://docs.maptiler.com/guides/how-maps-work/map-resolution/4-5-satellite.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/4-5-satellite.webp) | [![Vector 4-5](https://docs.maptiler.com/guides/how-maps-work/map-resolution/4-5-vector.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/4-5-vector.webp) |
| **6–9** | Regional | Extensive river systems, mountain ranges, and large metropolitan areas. | [![Satellite 6-9](https://docs.maptiler.com/guides/how-maps-work/map-resolution/6-9-satellite.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/6-9-satellite.webp) | [![Vector 6-9](https://docs.maptiler.com/guides/how-maps-work/map-resolution/6-9-vector.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/6-9-vector.webp) |
| **10–14** | City view | City layouts, major highways, and significant urban features. | [![Satellite 10-14](https://docs.maptiler.com/guides/how-maps-work/map-resolution/10-14-satellite.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/10-14-satellite.webp) | [![Vector 10-14](https://docs.maptiler.com/guides/how-maps-work/map-resolution/10-14-vector.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/10-14-vector.webp) |
| **15–16** | Streets | Neighborhood views where individual buildings become recognizable. | [![Satellite 15-16](https://docs.maptiler.com/guides/how-maps-work/map-resolution/15-16-satellite.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/15-16-satellite.webp) | [![Vector 15-16](https://docs.maptiler.com/guides/how-maps-work/map-resolution/15-16-vector.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/15-16-vector.webp) |
| **17–18** | Street blocks | Highly detailed views of street layouts, parking lots, and vehicles. | [![Satellite 17-18](https://docs.maptiler.com/guides/how-maps-work/map-resolution/17-18-satellite.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/17-18-satellite.webp) | [![Vector 17-18](https://docs.maptiler.com/guides/how-maps-work/map-resolution/17-18-vector.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/17-18-vector.webp) |
| **19–20** | Buildings | Building features, roof structures, and architectural details. | [![Satellite 19-20](https://docs.maptiler.com/guides/how-maps-work/map-resolution/19-20-satellite.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/19-20-satellite.webp) | [![Vector 19-20](https://docs.maptiler.com/guides/how-maps-work/map-resolution/19-20-vector.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/19-20-vector.webp) |
| **21+** | Details | Fine details such as street furniture. Typically only available for areas of particular interest. | [![Satellite 19-20](https://docs.maptiler.com/guides/how-maps-work/map-resolution/21-satellite.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/21-satellite.webp) | [![Vector 19-20](https://docs.maptiler.com/guides/how-maps-work/map-resolution/21-vector.webp)](https://docs.maptiler.com/guides/how-maps-work/map-resolution/21-vector.webp) |

**Note:** At zoom levels 15–16, aerial imagery typically replaces satellite imagery to provide higher clarity. Extreme zoom levels (21+) often use drone imagery.

## Resolution and tile size

The resolution (meters per pixel) depends on the zoom level and the tile size. MapTiler uses 512 px tiles as the standard for both vector and raster maps, while the legacy industry standard is 256 px. A 512 px tile covers the same area as four 256 px tiles, so at the same zoom level, MapTiler maps show one level more detail.

To choose between 512 px, 256 px, and HiDPI raster tiles, see [Raster tile sizes: 512 vs 256 px and HiDPI](https://docs.maptiler.com/guides/map-reference/raster-tile-sizes/).

## Resolution and scales

The values below represent the resolution at the equator for our **standard 512 px tiles**. Note that for the 512 px tiles, the resolution at a given zoom level is equivalent to the next zoom level in the 256 px standard. To explore map tiles at different resolutions and zoom levels, [see our interactive demo](https://labs.maptiler.com/showcase/tiles-map-demo/).

256×256 px  512×512 px

| Zoom level | Resolution (meters/pixel) | Map scale at 96 DPI/PPI | Map width and height (pixels) |
| --- | --- | --- | --- |
