# Source: https://docs.maptiler.com/guides/maps-apis/maps-platform/use-maps-interactively-with-javascript/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Get custom map code examples | Guides | Maps apis | Maps platform"
description: "Find code examples for integrating interactive maps with JavaScript."
---

# Get custom map code examples

The fastest way to integrate a map is by using the pre-configured code examples available in your MapTiler account. You can get these snippets for any map including custom.

## Find your code examples

1.  Log in to your [MapTiler account](https://cloud.maptiler.com/maps/).
2.  Click on your desired map style.
3.  Scroll down for code snippets for various libraries and frameworks.
4.  Select which of your [API keys](https://docs.maptiler.com/guides/credentials/api-key/) should be used in the code.
5.  Copy the source code directly into your project.

Warning

Newly created API keys are not secured, so they’re only suitable for internal testing. Before deploying the code to production, make sure to [protect your API key](https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-protect-your-map-key/).

## Choose implementation method

### Vector style

Vector tiles are rendered on the client side using WebGL. They’re a fast, lightweight modern technology that delivers smooth zooming and panning experience to end users.

To display a map with vector tiles, the API calls the **style JSON** of the map. The style JSON conforms to the schema described in the [GL style specification](https://docs.maptiler.com/gl-style-specification/). See an [example of a style JSON](https://api.maptiler.com/maps/streets-v4/style.json?key=mNLmXyaTH4gRlwJHSYWp).

We’ve prepared ready-made code examples to use vector tiles with multiple JavaScript libraries, frameworks, and mobile SDKs. We recommend implementing a vector style map with [**MapTiler SDK JS**](https://docs.maptiler.com/sdk-js/) which is optimized for MapTiler and services. It supports 3D terrain, globe projection, and automatically handles HiDPI (Retina) displays.

### Raster tiles

Raster tiles are pre-rendered images (256x256 or 512x512 pixels). This older technology is typically used in legacy software or in environments with limited hardware resources where WebGL is unavailable. In MapTiler, raster tiles are generally available on [paid plans](https://www.maptiler.com/cloud/pricing/).

For HiDPI/Retina displays, use the `(@2x)` suffix. Example:

[https://api.maptiler.com/maps/streets-v4/256/3/4/2@2x.png?key=mNLmXyaTH4gRlwJHSYWp](https://api.maptiler.com/maps/streets-v4/256/3/4/2@2x.png?key=mNLmXyaTH4gRlwJHSYWp)

### Other options

If a JavaScript library is not required, use these standard integration methods:

-   [Embeddable viewer (iFrame)](https://docs.maptiler.com/guides/using-map/iframe/): For simple map displays without custom coding.
-   [Web Map Tile Service (WMTS)](https://docs.maptiler.com/guides/maps-apis/maps-platform/wmts/) and [OGC Tiles API](https://docs.maptiler.com/guides/maps-apis/maps-platform/ogc-api-tiles/): For integration with GIS software or standardized mapping clients.
-   [Static maps](https://docs.maptiler.com/guides/maps-apis/static-maps/static-maps-for-your-web/): To show non-interactive map images.
-   [Tableau](https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-add-maps-to-tableau/): To add MapTiler layers as background maps in Tableau.
