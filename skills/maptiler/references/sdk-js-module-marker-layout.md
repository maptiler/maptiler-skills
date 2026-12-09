# Source: https://docs.maptiler.com/sdk-js/modules/marker-layout/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "MapTiler Marker Layout for MapTiler SDK | Marker layout | JavaScript maps SDK"
description: "Create non-colliding marker overlays in the MapTiler SDK."
---

# MapTiler Marker Layout for MapTiler SDK

 ![NpmLogo](https://docs.maptiler.com/assets/img/npm.svg) [Get it from npm registry](https://www.npmjs.com/package/@maptiler/marker-layout)  
![GitHubLogo](https://docs.maptiler.com/assets/img/github.svg) [View source code on GitHub](https://github.com/maptiler/maptiler-marker-layout)

The Marker Layout is a helper to create non-colliding marker overlays on top of [MapTiler SDK](https://docs.maptiler.com/sdk-js/). Fed by a vector layer from a tileset or a GeoJSON source, it can be tuned with plenty of options. Thanks to its non-opinionated and logic-only approach, it lets you bind any kind of rendering you wish for your markers: vanilla HTML `div`, React components, floating canvas, animated SVGs or Lotties [1](#fn:1), etc. as it computes the position and size of the markers but lets you handle the rendering part.

The SDK’s own [`Marker`](https://docs.maptiler.com/sdk-js/api/markers/#marker) also handles collisions, but it creates a DOM element for every marker, which gets slow with thousands of points. A symbol layer can show that many points, but you can’t style them with HTML. Marker Layout sits in between: it reads features from vector tiles or GeoJSON, works out which markers fit on screen, and tells your app which ones to create, update, or remove.

## Marker Layout or SDK marker

Both handle collisions between markers. Choose by where your points come from and how many there are.

### Use the SDK marker

-   You create markers in your own code, such as search results, user-added places, or draggable pins.
-   You want built-in shapes, colors that follow the map style, animations, UI states, or altitude, without an extra package.
-   You have dozens to a few hundred points.

### Use Marker Layout

-   Your points come from a vector tileset or a large GeoJSON source, with hundreds or thousands of features.
-   You want to reuse DOM elements. After each update, Marker Layout lists the new, removed, and moved markers, so you can update existing elements instead of recreating them.
-   You want to group several features into one marker, or rank features with your own sorting function.
-   You render markers with UI components, such as React, Svelte, or Vue, or with animations such as Lottie.

## Get started

Check out the [How to create non-colliding marker overlays example](https://docs.maptiler.com/sdk-js/examples/marker-layout-basic/). In this get started we will create a Marker Layout to display the information from the city and town label layers.

## API reference

This [reference](https://docs.maptiler.com/sdk-js/modules/marker-layout/api/) documents every object and method available. Each section describes classes or objects as well as their **properties, parameters, methods**, and associated **events**. Many sections also include inline code examples and related resources.

## Some concepts

The Marker Layout…

-   computes screen-space bounding box logic
-   can be provided the desired marker size and relative anchor point
-   is fed with one or multiple vector layer
-   can only use _point_ features
-   create non-overlapping bounding boxes
-   can filter and sort features based on vector feature properties
-   sorting can be done with a function, so that rank can come from an external source
-   can group multiple vector features into each marker
-   when updated will retrieve three lists of markers relative to the previous state: the new, the removed and the moved markers
-   does not enforce how the actual visual markers (eg. div) should be created, cached, pooled, reused or deleted

## Related examples

 [![Create custom marker overlays using the Marker Layout](https://docs.maptiler.com/assets/img/example-card.png)

### Non filtered Marker Layout

Example

Create custom non-colliding marker overlays on your map using the Marker Layout on top of MapTiler SDK. .](https://docs.maptiler.com/sdk-js/examples/marker-layout-many/)

 [![How to create non-colliding marker overlays](https://docs.maptiler.com/assets/img/example-card.png)

### Filtered Marker Layout

Example

Create non-colliding marker overlays to display the information from the city and town label layers.](https://docs.maptiler.com/sdk-js/examples/marker-layout-basic/)

 [![Weather custom popup](https://docs.maptiler.com/assets/img/example-card.png)

### Weather custom popup

Example

Create highly customizable popups for weather maps using MarkerLayout.](https://docs.maptiler.com/sdk-js/examples/weather-custom-popup/)

 [![Weather map with custom icons, animated SVGs or Lotties via Marker Layout](https://docs.maptiler.com/assets/img/example-card.png)

### Weather icons Marker Layout

Example

Create a weather map using the Marker Layout to show your custom weather markers icons, animated SVGs or Lotties.](https://docs.maptiler.com/sdk-js/examples/marker-layout-weather/)

1.  **Lottie** is a file format for vector graphics animation. They can be scaled without pixelation or loss of quality, just like an SVG file. It is intended as a lighter alternative to animated GIFs and APNG files for use in the web and mobile and desktop applications. Read more about [Lottie file format](https://en.wikipedia.org/wiki/Lottie_\(file_format\)). [↩](#fnref:1)
