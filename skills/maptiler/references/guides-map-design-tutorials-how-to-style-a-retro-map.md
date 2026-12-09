# Source: https://docs.maptiler.com/guides/map-design/tutorials/how-to-style-a-retro-map/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to make a retro map | Guides | Map design"
description: "Create maps with vintage and retro aesthetics."
---

# How to make a retro map

In this tutorial, you’ll learn how to create this **retro map** using our visual map editor [Map Designer](https://docs.maptiler.com/guides/map-design/editor/):

Warning

Please note that this tutorial uses an [older generation of MapTiler maps](https://docs.maptiler.com/guides/updates/#2025-11-new-generation-of-maptiler-maps) and the described workflows **might not be accurate anymore**. We recommend to use this guide as a **source of design tips and tricks** from our cartographers rather than relying on detailed step-by-step instructions.

## Source files

To create this exact map, you’ll need these files:

-   [retro\_icons.zip](https://docs.maptiler.com/guides/map-design/tutorials/how-to-style-a-retro-map/retro_icons.zip)

## Color palette

For a vintage-feel map, you need to select the right colors, fonts, and features. Choice of colors is key as retro maps typically use **pastel colors**: variations of brown, beige, and dusty pink to imitate the aged and worn feeling.

Start from deeper zoom levels and then adjust as you go up. This example starts from the [Bright](https://cloud.maptiler.com/maps/editor?map=bright-v2) map style, zoomed in so that the buildings are visible.

![color\_palette.jpg](https://docs.maptiler.com/guides/map-design/tutorials/how-to-style-a-retro-map/19950465261713_5303affb08.webp)

To create additional colors in the same style, use different opacity or lightness values.

## Map features

The next step is the selection of features that should be included in the map. The Bright map style is quite rich, so remove a few layers:

-   Sand
-   Water offset
-   River tunnel
-   Tunnel path
-   Ferry
-   Ferry labels
-   Oneway road
-   Highway shields
-   Building top
-   Transport
-   Shopping
-   Sport
-   Food
-   Drink
-   Other POI

To reduce the number of POIs further, go to the Amenity Data tab and include only the bank, cemetery, library, park, post, and town\_hall classes. Then remove all icons except for the star in Capital City labels and the circle in City labels.

## Fonts and labels

Old-looking maps typically use **Serif fonts** that imitate traditional typefaces. In MapTiler Map Designer, you can choose from multiple Serif font families: Cinzel, Libre Baskerville, Merriweather, Noto Serif, PT Serif, and Vollkorn. 

Next, use different font types to **differentiate between labels** or to create a hierarchy. For more important features, use Bold types; for emphasizing a difference, use Italic. 

This example uses the following Merriweather types for label layers:

-   Bold: Continent, Country, and Capital city labels
-   Regular: City, Island, Town, and Road labels
-   Italic: State, Place, Lake, Sea, and Ocean labels
-   Light: Village labels
-   Light Italic: River labels

For POI layers, use Light Italic up to Zoom 16, then from Zoom 16 a classic Italic so that the labels are readable on top of the Buildings.

To differentiate between kinds of labels, adjust the **letter spacing**.

-   0em (none): Town, Village labels
-   0.1em: Lake, Sea, Lakeline, River, Island, Airport labels, and all POI layers
-   0.2em: Capital city, State, and City labels
-   0.3em: Continent and Country labels
-   0.4em: Road labels

You can also transform some of the labels to **uppercase**, for example Continent, Country, Capital city, State, Island, and Place labels.

![retro\_fonts.png](https://docs.maptiler.com/guides/map-design/tutorials/how-to-style-a-retro-map/19945326971665_3d321ab2e1.webp)

For better readability, add a halo to all labels, using #F9F1DC color, 80% opacity, width ranging from 1 to 1.5px, and a bit of blur.

## Patterns and icons

Old maps often show an imperfect paper texture and patina. You can mimic this by creating an **SVG** **seamless dot pattern** designed in graphic software such as Inkscape. 

The key here is not to make all the dots the same. You can start from perfectly symmetrical dots and then distort them randomly. The background needs to be transparent.

![retro\_pattern.png](https://docs.maptiler.com/guides/map-design/tutorials/how-to-style-a-retro-map/19945326979473_3de4db8d1a.png)

Keep icons simple, as vintage maps usually don’t have many. This example uses only **star** and **circle** icons for Capital cities and Cities, around 15x15 px in size.

![retro\_icons.png](https://docs.maptiler.com/guides/map-design/tutorials/how-to-style-a-retro-map/19950977592337_053499cb79.png)

Compress all files into one ZIP and upload it to your map. The **Icons** upload is available in the menu in the top-right corner. Toggle off the **Convert to customizable icons (SDF sprite)** option to have the icons rasterized. 

![icons-upload.png](https://docs.maptiler.com/guides/map-design/tutorials/how-to-style-a-retro-map/28481481906449_22d5cdb7a1.webp)

For the pattern styling, create two additional layers: a background pattern on top of the Background layer and a water pattern on top of the Water layer. Set their opacity to 5%.

![retro\_pattern\_styling.png](https://docs.maptiler.com/guides/map-design/tutorials/how-to-style-a-retro-map/19946541518097_71357dd1f5.webp)

## Use your map

When done, you can [publish](https://docs.maptiler.com/guides/map-design/how-to-publish-a-map/) your custom map and share it with the world. The options are the same as when [using a ready-made map](https://docs.maptiler.com/guides/using-map/).

Tip

The easiest way is to add the map to your website [as an iFrame](https://docs.maptiler.com/guides/using-map/iframe/).
