# Source: https://docs.maptiler.com/guides/geosplats/3d-editor/get-started/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to edit your splat model | Guides"
description: "Georeference, scale, and position splat models in the 3D Editor."
---

# How to edit your splat model

Our visual [3D Editor](https://docs.maptiler.com/guides/geosplats/3d-editor/) helps you prepare your [GeoSplats](https://docs.maptiler.com/guides/geosplats/) for map use. This guide explains how to use the editor to georeference your splat model and fine-tune its position and scale, so that you can add it to a map.

There are two ways to georeference your model:

-   [**Automatically**](#automatic-georeferencing): Let AI find the exact position, rotation, and scale of your model by matching it to a satellite map. Works for outdoor scenes that are visible on satellite imagery, like those captured with a drone. To georeference your model from your own code, use the [Auto georeferencing API](https://docs.maptiler.com/cloud/admin-api/auto_georeference/).
-   [**Manually**](#manual-georeferencing): Place the model on the map yourself, then adjust its position, rotation, and scale. Works for any model.

## File format

As input for the 3D Editor, you need a clean Gaussian splats PLY file. 👉 [Learn how to prepare it](https://docs.maptiler.com/guides/geosplats/3d-editor/prepare-data/)

## Basic controls

-   Left mouse button – pan the map.
-   Right mouse button – rotate and tilt the map.
-   Mouse wheel – zoom in and out.

The editor opens showing a satellite map. To choose a different map for visual reference, use the **Basemap** button in the left menu.

Tip

To help you see where exactly the model sits, use the **transparency** slider.

## Automatic georeferencing

_Available for models uploaded [after 18th November 2026](https://docs.maptiler.com/updates/#autogeoreferencing). To use it with an earlier model, re-upload the model._

How you start depends on whether your splat model contains [location data](https://docs.maptiler.com/guides/geosplats/3d-editor/prepare-data/#location) in its PLY file header:

-   **Model with location data:** When you open a model for the first time, the editor opens at that location and starts georeferencing your model automatically. There’s nothing you need to do.
-   **Model without location data:** Go to the area your model shows (you can use the search box) and click there. When the editor asks whether to georeference your model automatically at this location, confirm with the button. This starting point makes it possible to position your model quickly and accurately.

_Georeferencing may take a while._ When it’s finished, the editor places the model on the map and turns on [terrain blending](#terrain-blending), so that the model’s edges merge with the ground. Before you publish, check the placement in the **top view** and the **3D view**. To adjust it, use the [fine-tuning controls](#fine-tune).

## Manual georeferencing

Go to the location where you want to place the splat model (you can use the search box) and click there. When the editor asks whether to georeference your model automatically, choose to do it manually.

Positioning your model by hand can get tricky. Here’s our tried and tested way to do it as quickly and accurately as possible:

1.  Switch to the **top view** and adjust the model’s horizontal position & scale.
2.  Switch to the **3D view** and adjust the model’s vertical position & tilt.
3.  Adjust rotation and fine-tune the position.
4.  Switch back to the **top view** and check the result.

Each control is described in the sections below.

## Fine-tune position and scale

Whether you georeferenced your 3D model automatically or manually, use the controls described in this section to adjust the model’s position, rotation, and scale. Mind the interaction mode, indicated by the color of the bounding box around your model:

-   **Yellow** – moves the model. To exit this mode and lock the model’s position, click anywhere outside the bounding box.
-   **Blue** – moves the map while keeping the model locked. To return to editing the model, click directly on the model.

![Bounding box around model](https://docs.maptiler.com/guides/geosplats/img/3d-editor-box.webp)

### Move horizontally

Once you’ve placed the model, you can move it around the map to adjust its position. There are two ways to do that:

-   Hover over **Latitude** and **Longitude** and use the slider, or type new values.
-   Click on the model to change its bounding box to **yellow** and move it manually.

### Move vertically

The model’s altitude adjusts as you move it over uneven terrain, but there are options to give you more control over the vertical position:

-   Click **Snap to terrain** to automatically align the model with the ground level.
-   Hover over **Altitude** and use the slider to manually fine-tune the height.

### Move long distance

If you need to move the model to a completely different location, use the **Relocate model** button.

### Scale and rotate

To rotate the model or change its scale (relative size), hover over the respective value in the left panel and use the slider. Currently it’s not possible to adjust these values by manipulating the model directly in the map view.

## Terrain blending

_Available for models uploaded [after 25th August 2026](https://docs.maptiler.com/updates/#terrain-blending)._

Terrain blending reshapes the terrain surface around your model so that the model’s edges naturally merge with the ground. It’s especially useful when you place an asymmetric model onto uneven terrain and don’t want parts of it floating above or disappearing into the ground.

[Automatic georeferencing](#automatic-georeferencing) turns terrain blending on for you. To enable it after manual georeferencing, click the **plus** icon. Two sliders let you fine-tune the result:

-   **Intensity** – how closely the terrain follows the model. At **0**, the terrain stays untouched. At **100**, it’s fully aligned with the model.
-   **Smoothness** – how gradual the transition between the model and the terrain is. Higher values create soft, rounded slopes. Lower values keep the terrain sharper and more defined.

To control terrain blending in your own app, see the GeoSplats SDK example [Blend splat models with 3D terrain](https://docs.maptiler.com/geosplats-sdk/examples/terrain-blending/).

## Detail rendering

The model preview includes an `HD/SD` toggle that allows you to balance rendering quality and performance:

-   **SD** (standard): Optimized for performance. The details adapt dynamically based on zoom level and end user device, so the model loads fast while keeping solid visual fidelity. This is the default for large models.
-   **HD** (high): Optimized for maximum visual quality. The model renders at full detail on all zoom levels. This is the default for smaller models. For large models, we only recommend using this option if you’re sure that end users will view the map on high-performance hardware that can handle dense splat data.

Note

Smaller splat models always render in high detail, because they require fewer system resources and there’s low risk of affecting performance. For this reason, smaller models will likely look and perform the same regardless of the option you select.

## Save and exit

When you’re happy with the result, click **Publish** to save your progress and close the editor. Your model is now **georeferenced** (contains location data) and can be used on a map.

A newly published model is available for map integration via our API, but it’s _not actually visible to anyone yet_. Once you add it to a map application, then it will be truly public – and any edits you make will be shortly propagated to all users of the app.

## Next steps

Your splat model is now ready and hosted in your MapTiler account on page [**Tiles**](https://cloud.maptiler.com/tiles/). Now you can **add your model to a map** using our **[GeoSplats SDK](https://docs.maptiler.com/geosplats-sdk/)**. Start with the basic instructions on the SDK page, or go directly to [all code examples](https://docs.maptiler.com/geosplats-sdk/examples/) to see what you can build.
