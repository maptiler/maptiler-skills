# Source: https://docs.maptiler.com/guides/georeferencer/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Georeferencer | Guides"
description: "Visually assign geographic locations to digital images and maps."
---

# Georeferencer

To georeference an object means to assign it a precise location on Earth. Our **Georeferencer** tool provides a simple interface to do so, allowing you to visually assign location to your digital imagery like scanned maps, floor plans, or drone photos.

You can georeference your image in three ways:

-   [**Manually in the editor**](https://docs.maptiler.com/guides/georeferencer/get-started/#manual-georeferencing): Set control points against a reference map to define the geographic location (latitude and longitude) and scale of your image. Works for any image, including scanned maps and floor plans.
-   [**Automatically in the editor**](https://docs.maptiler.com/guides/georeferencer/get-started/#automatic-georeferencing): For drone photos and aerial imagery, let AI find the location for you. You see the result on the map and can fine-tune it before you publish.
-   [**Automatically via API**](https://docs.maptiler.com/cloud/admin-api/auto_georeference/): Georeference drone photos and aerial imagery from your own code.

Note

Automatic georeferencing runs entirely on MapTiler infrastructure. Your data never leaves it and isn’t sent to any third-party AI service.

Once georeferenced, the file is automatically tiled into [raster map tiles](https://docs.maptiler.com/guides/how-maps-work/raster-vector-tiles/) and hosted in your account, ready for use in any map or via API.

👉 [**How to georeference your image**](https://docs.maptiler.com/guides/georeferencer/get-started/)

## On-prem georeferencing

If you’re looking for an on-prem rather than cloud-based georeferencing solution, check out [MapTiler Engine](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/getting-started/). It’s a powerful desktop alternative that allows you to process large amounts of data locally. It also provides advanced options like manual fine-tuning of coordinates and cutline, multi-image processing, transformation method selection, and customizable output formats.
