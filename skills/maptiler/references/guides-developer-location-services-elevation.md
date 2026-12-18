# Source: https://docs.maptiler.com/guides/developer/location-services/elevation/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Use elevation | Guides"
description: "Access global elevation data and generate terrain profiles easily."
---

# Use elevation

Elevation data adds a vertical dimension to your maps and applications. Whether it’s planning hiking routes or analyzing terrain, our elevation service provides accurate **height** (altitude above sea level) for any location on Earth.

## How it works

Elevation data can be stored and integrated as part of common formats that hold other information as well, like GeoTIFF. We provide pure elevation data for any use case as a high-resolution _digital elevation model (DEM)_ that covers the entire planet. To dive deeper and learn how exactly it works, see the documentation of our [Terrain RGB (raster-DEM) dataset](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/rgb-terrain-by-maptiler/).

## How to integrate

Our elevation data is available via the [**Elevation API**](https://docs.maptiler.com/cloud/api/elevation/). The API page explains how to get elevation programmatically and which libraries you can use to query it, and provides complete API reference.

If you’re looking for a no-code way to enrich your custom map features (points, lines, polygons) with elevation values, you can do that in our [**Vector Data Editor**](https://docs.maptiler.com/guides/vector-data-editor/edit-properties/#calculate-elevation).

## Use cases

Check out the [code examples](https://docs.maptiler.com/sdk-js/examples/?q=elevation) to see how to build apps using elevation. Here are the most popular scenarios:

### Show elevation on click

A popular option to use elevation is to simply show the value when users interact with your map. This is perfect for hiking apps, real estate sites, or any application where terrain height matters. 👉 [How to show elevation on click](https://docs.maptiler.com/sdk-js/examples/elevation-at/)

### Create elevation profile

Elevation profiles help users understand the difficulty of a route by visualizing climbs and descents. You can add a control to your map that creates a detailed terrain profile along the selected route. 👉 [How to add elevation profile control to your app](https://docs.maptiler.com/sdk-js/examples/elevation-profile-control-simple/)

## Links

-   [SDK JS – code examples](https://docs.maptiler.com/sdk-js/examples/?q=elevation)
-   [SDK JS – elevation profile control](https://docs.maptiler.com/sdk-js/modules/elevation-profile/)
-   [Elevation API – reference](https://docs.maptiler.com/cloud/api/elevation/)
-   [Elevation API – Client JS](https://docs.maptiler.com/client-js/#%EF%B8%8F-elevation)
