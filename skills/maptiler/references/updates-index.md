# Source: https://docs.maptiler.com/updates/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Platform updates | Guides"
description: "Main updates of MapTiler products, changelogs, and migration guides."
---

# Platform updates

This page lists major updates to our products with focus on technical specs and practical implications. Find out exactly what’s changing, what it means for your projects, and if there are any actions to take. For general news, see our [marketing announcements and blog posts](https://www.maptiler.com/news/).

## 2026-12

### 3D JS v5 {#3d-js-v5}

We’ve released a new major version of the 3D JS module for MapTiler SDK JS. It works with MapTiler SDK JS v5, comes as an ES module build on the CDN, and types the events of 3D items. If you’re upgrading from v4, _please note that there are some breaking changes._ 👉 [Learn how to migrate from v4 to v5](https://docs.maptiler.com/sdk-js/modules/3d/migration-v4-to-v5/)

### Routing release notes

We’ve started publishing release reports for the [Routing API](https://docs.maptiler.com/cloud/api/routing/), the same way we do for Geocoding. Each report lists what changed in the routing data, when it goes to production, and whether any action is needed on your side. 👉 [See the MapTiler Routing updates](https://docs.maptiler.com/updates/routing/)

### Automatic georeferencing

You can now let AI georeference your data automatically, both drone and aerial images in the Georeferencer and splat models in the 3D Editor. To georeference images and splat models from your own code, use the [Auto georeferencing API](https://docs.maptiler.com/cloud/admin-api/auto_georeference/). 👉 Learn how to georeference [images](https://docs.maptiler.com/guides/georeferencer/get-started/#automatic-georeferencing) or [splat models](https://docs.maptiler.com/guides/geosplats/3d-editor/get-started/#automatic-georeferencing) automatically

_On 18th November 2026, we added automatic georeferencing to how we process your splat models, so it works only with models uploaded after that date. To use it with an earlier model, re-upload the model._

## 2026-11

### MapTiler SDK JS v5

We’ve released a new major version of MapTiler SDK JS. It’s built on MapLibre GL JS v6, loads as an ES module, and needs WebGL2. It also comes with a new [marker](https://docs.maptiler.com/sdk-js/api/markers/#marker) that follows the colors of the map style, handles collisions with other markers, and supports animations. If you’re upgrading from v4, _please note that there are some breaking changes._ 👉 [Learn how to migrate from v4 to v5](https://docs.maptiler.com/sdk-js/v4-to-v5-migration-guide/)

### Geocoding control v4

We’ve released a new major version of the Geocoding control module for MapTiler SDK JS. It works with MapTiler SDK JS v5, MapLibre GL JS v6, and Leaflet 2, and uses the new SDK markers. If you’re upgrading from v3, _please note that there are some breaking changes._ 👉 [Learn how to migrate from v3 to v4](https://docs.maptiler.com/sdk-js/modules/geocoding/api/migration-v3-to-v4/)

## 2026-09

### GeoSplats terrain blending

We’ve added the possibility to blend your splat model with terrain for smooth, realistic result. You can use the feature in our 👉 [3D Editor](https://docs.maptiler.com/guides/geosplats/3d-editor/get-started/#terrain-blending).

_On 25th August 2026, we added terrain blending to how we process your splat models, so it works only with models uploaded after that date. To use it with an earlier model, re-upload the model and edit it again. The feature is supported in [GeoSplats SDK](https://docs.maptiler.com/geosplats-sdk/) 1.1.0 and later._

## 2026-08

### EU-based API endpoint

We’ve added a new API endpoint `api.maptiler.eu` for organizations requiring guarantees that their end-users’ requests are processed strictly within the European Union. 👉 [Learn how to use the EU-based API endpoint](https://docs.maptiler.com/guides/developer/api/eu-based-api-endpoint/)

### API key security improvement

We’ve converted all **default API keys** to regular custom keys to improve platform security. Previously, each account had one default key that was special and couldn’t be protected. Now your default key behaves just like a standard API key, and you can apply security restrictions to it too. 👉 [Learn how to protect your API keys](https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-protect-your-map-key)

## 2026-06

### GeoSplats

We’re adding support for a new technology able to build fast photorealistic 3D maps. This includes a new **[3D Editor](https://docs.maptiler.com/guides/geosplats/3d-editor/)** and **[GeoSplats SDK](https://docs.maptiler.com/geosplats-sdk/)**. 👉 [Learn more and get started with GeoSplats](https://docs.maptiler.com/guides/geosplats/)

### Icon sets management

We’ve introduced advanced options to add, style, and replace map icons and other images. You can now add custom icon sets, combine them with our catalog sets, and manage them all in one place. Also, you now have the option to style vector icons together with their label. 👉 [Learn about the new icon sets management](https://docs.maptiler.com/guides/map-design/icons/)

## 2026-05

### MapTiler Server 4.8

This new version of MapTiler Server introduces:

-   A visual [Virtual Tileset Editor](https://docs.maptiler.com/guides/on-prem/server/virtual-tileset/) to easily **combine and color-tone** multiple raster datasets, or to combine vector data from various sets into one.
-   New [macOS installation](https://docs.maptiler.com/guides/on-prem/server/installation/macos/) using a DMG package to install easily via **drag-and-drop**.

## 2026-04

### Geocoding control module v3

We’ve released a new version of the Geocoding control module for the MapTiler SDK JS. The module implements a search box in a map. If you’ve used the previous module version and want to upgrade, _please note that there are some breaking changes._ 👉 [Learn how to migrate from v2 to v3](https://docs.maptiler.com/sdk-js/modules/geocoding/api/migration/)

## 2026-02

### Georeferencing in cloud

We’ve added the ability to georeference images directly in your browser. Previously, files without location metadata required pre-processing with [MapTiler Engine](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/). Now you can manually assign coordinates to any supported raster file and process it into map tiles within your MapTiler account. 👉 [Learn how to georeference your images in cloud](https://docs.maptiler.com/guides/georeferencer/get-started/)

## 2026-01

### Style individual buildings

We’re introducing an easier option to style and highlight individual buildings in your maps. Previously, this required manual style JSON editing; now you can use the visual interface. The functionality is powered by the new [Buildings](https://docs.maptiler.com/schema/buildings/) tileset which includes unique building IDs and metadata, making it possible to filter out specific structures for styling. 👉 [Learn the new method to style buildings](https://docs.maptiler.com/guides/map-design/feature-highlighting/buildings/)

## 2025-11

### New generation of MapTiler maps

We’re releasing [MapTiler Planet v4](https://docs.maptiler.com/schema/planet-v4/) as the new data backbone for our maps, officially replacing [MapTiler Planet v3](https://docs.maptiler.com/schema/planet/). Related to that, we’re introducing new versions of our [maps](https://www.maptiler.com/maps/), built and optimized specifically for Planet v4.

👉 [What deprecated v3 maps mean for your projects](https://docs.maptiler.com/updates/deprecated/) 👉 [More about the v4 generation of MapTiler maps](https://www.maptiler.com/news/2025/10/new-generation-of-maptiler-maps) (blogpost)

## 2025-10

### MapTiler Server 4.7.1

Since this minor version, MapTiler Server fully supports **rasterization on macOS**.

## 2025-07

### MapTiler Server 4.7

The new version of MapTiler Server introduces [on-prem geocoding](https://docs.maptiler.com/guides/on-prem/server/geocoding/). This feature makes it possible to set up a local Geocoding API and implement **offline place search** in your self-hosted maps.
