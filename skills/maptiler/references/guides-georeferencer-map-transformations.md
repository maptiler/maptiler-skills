# Source: https://docs.maptiler.com/guides/georeferencer/map-transformations/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Map transformation methods | Guides | Map tiling hosting | Data processing"
description: "Overview of map transformation methods available in MapTiler products."
---

# Map transformation methods

Map transformation determines how your image is reshaped to fit the geographic coordinates you’ve assigned during georeferencing. Understanding these methods helps you pick the best one for your needs, whether you’re georeferencing your image using our online [Georeferencer](https://docs.maptiler.com/guides/georeferencer/) or the on-prem [MapTiler Engine](https://docs.maptiler.com/guides/on-prem/engine/).

**What is map transformation?**

When you georeference an image, you pick points on a “flat” picture and link them to “curved” Earth coordinates. Transformation mathematically describes the adjustments needed to make your image sit correctly on the map.

## Available methods

Selecting the right transformation method is a trade-off: Either match your image to real-world coordinates at the cost of some visual distortion, or keep the image in its original shape but accept that some parts of it won’t be placed 100% accurately.

Pick your method based on what you prefer.

### Scaled

_Only available in MapTiler Engine_

Scaled transformation combines moving and scaling. It doesn’t rotate the image or change angles and shapes in any way.

-   **How it works**: It moves and resizes the image to match your points but does not rotate it. No distortion.
-   **Best for**: Images that are already aligned with cardinal directions, like a digital export from a GIS tool, where you only need to match the scale and location.

![Scaled transformation method](https://docs.maptiler.com/guides/georeferencer/map-transformations/file_55f0e7502b.png)

### Similarity

Like _Scaled_, but adds the ability to rotate the image, preserving its proportions.

-   **How it works**: This method can scale, move, and rotate the image (flipping is not supported). It won’t change its shape or aspect ratio.
-   **Best for**: Floor plans or site maps that need to be scaled and rotated to match the street grid, but you want to strictly preserve the shape and any included text without distorting it.

![Similarity transformation method](https://docs.maptiler.com/guides/georeferencer/map-transformations/file_186595fb97.png)

### Affine

This is the balanced default suitable for most georeferencing tasks. It preserves the overall structure and straight lines, but may slant your image.

-   **How it works**: It scales, rotates, and _shears_ the image, meaning that any parallel lines in your original image will remain parallel after transformation. Distance ratios of the image are kept, but angles and absolute distances may change.
-   **Best for**: Architectural plans where you prefer straight lines and readable text over geolocation accuracy (text might get slanted). High-quality digital imagery like drone photos where the internal geometry is already accurate.

![Affine transformation method](https://docs.maptiler.com/guides/georeferencer/map-transformations/file_a2c59a4d1c.png)

### Polynomial

Polynomial methods allow the image to “bend” to match the coordinates.

-   **How it works**: The method stretches and bends the entire image over all its control points to create a curve copying the Earth surface.
-   **Best for**: Drone imagery where you want the georeferencing to be accurate to match the roads. This method can also be used for correcting global distortions that affect the whole image uniformly, like scanned paper maps and nautical charts that may have slightly warped over time, or images taken with cameras that have noticeable lens “barrel” distortion. _Make sure to place the control points in different parts of the image, not in one line._

![Polynomial transformation method](https://docs.maptiler.com/guides/georeferencer/map-transformations/file_52f3a1d0d6.png)

### TPS (Thin Plate Spline)

TPS is a non-linear method, often referred to as “rubber-sheeting”, because it makes the image stretch in all directions like rubber.

-   **How it works**: Unlike _Affine_ or _Polynomial_, which apply one formula to the whole image, TPS ensures the image fits every control point exactly. The areas between points get stretched and distorted, but georeferencing is very accurate.
-   **Best for**: Large-area aerial imagery where you prefer accurate geolocation over preserving the original image shape, or images that have various local distortions, like historical maps. _For best results, we recommend to add many control points (10+) in different parts of the image._

![TPS transformation method](https://docs.maptiler.com/guides/georeferencer/map-transformations/file_135233849c.png)

## Choosing the right method

Use this table to determine which method fits your image:

| Method | Min. points | Best for… | Result |
| --- | --- | --- | --- |
| **Scaled** | 2 | GIS exports and other images that are overall accurate and already face North. | Changes size and position only. |
| **Similarity** | 2 | Floor plans where you prefer zero distortion over georeferencing accuracy. | Changes size, position, and rotation. |
| **Affine** | 3 | CAD drawings where you want to keep the distance ratios and straight lines. | Preserves parallels. May slant image. No local warping. |
| **Polynomial** | 6 | Drone photos that need to match the real world at the cost of slight distortion. | Bends the image over all control points. |
| **TPS** | 4 | Drone photos that need to match coordinates as accurately as possible. Historical maps. | Stretches image like rubber to fit each control point. |

### Change the default?

The default transformation method is _Affine_, which is a good compromise if you want a balanced result, or if unsure what to pick. [Automatic georeferencing](https://docs.maptiler.com/guides/georeferencer/get-started/#automatic-georeferencing) sets _TPS_ instead, so the image fits all points the AI adds exactly.

-   **Switch to Similarity** if you want to ensure that the shape of your image and any included text doesn’t get distorted at all, at the expense of not fitting the image to map accurately.
    
-   **Switch to Polynomial or TPS** if your drone imagery looks correct near control points but “bulges” in other areas, or doesn’t match the basemap exactly (roads don’t fit etc.). We recommend trying both of these advanced methods to see which one produces better results for you.
    

To change the method in our online [Georeferencer](https://docs.maptiler.com/guides/georeferencer/get-started/), go to **Settings** in the left panel of the editor.

In [MapTiler Engine](https://docs.maptiler.com/guides/on-prem/engine/), you can change the method during [visual georeferencing](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/getting-started/#georeference). Click the gear icon (top right) to access the method selection.

![How to change transformation method in MapTiler Engine](https://docs.maptiler.com/guides/georeferencer/map-transformations/10414656878097_acf6c0fcc6.webp)
