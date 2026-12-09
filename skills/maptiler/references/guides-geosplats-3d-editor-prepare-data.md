# Source: https://docs.maptiler.com/guides/geosplats/3d-editor/prepare-data/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to prepare your splat model | Guides"
description: "How to prepare your splats and upload it to the 3D Editor."
---

# How to prepare your splat model

To get your own map application with 3D [GeoSplats](https://docs.maptiler.com/guides/geosplats/), you must first upload a raw splats file supported by our [3D Editor](https://docs.maptiler.com/guides/geosplats/3d-editor/). This guide explains the correct format and advises where to get the data and what to do with it before upload.

## Generate splats

To get your own splat model of a 3D scene, you need data for the scene and a 3rd party application that uses the data to generate a splat model. Here’s what you can use for the job:

-   **Video or photo collections:** Visual data capturing the scene with high overlap (70–80 %) and minimal motion blur. To collect the data, you can use one of these devices and even combine their output for best results:
    
    -   **Drone:** Ideal for large-scale outdoor scenes. For detailed instructions, see 👉 [How to capture drone data](https://docs.maptiler.com/guides/geosplats/drone-capture/).
    -   **Smartphone:** Easiest entry point. There are integrated mobile apps that support both capturing and processing the scene into splats.
    -   **360 camera:** Specialized models that capture a full sphere, ensuring complete coverage. This is perfect for walkthroughs.
    -   **DSLR or mirrorless camera:** For professional-grade, ultra-high-fidelity splats. Raw photos are typically processed in desktop software.
-   **Photogrammetry and LiDAR:** Existing 3D reconstructions, textured meshes, or point clouds can be used as a foundation to generate high-fidelity Gaussian splats using specialized software.
    

The special software uses the data to “train” the splat model and produce a Gaussian splats PLY file which is accepted by our 3D Editor. Commercial and open-source options for this step include for example [PIX4Dmatic](https://www.pix4d.com/product/pix4dmatic-large-scale-photogrammetry-software/), [LichtFeld Studio](https://lichtfeld.io/), [DJI Terra](https://enterprise.dji.com/dji-terra), and [Lixel CyberColor](https://www.xgrids.com/intl/lcc).

Tip

**Pro tip for blending color differences:** Your splat model colors can mismatch the default satellite basemap, for example due to seasonal changes. You can prevent this through a separate map-preparation workflow: When shooting drone images for the model itself, capture also a wider surrounding area. Use this imagery to create a [custom image overlay](https://docs.maptiler.com/guides/adding-data/use-raster-data/) over the satellite basemap, then place your splat model on top of this updated basemap for a smooth visual transition.

## Crop the splats

Before uploading, you need to **crop and clean** the model, again using a 3rd party software such as **SuperSplat**, as our 3D Editor doesn’t have this capability yet.

Uncropped outdoor 3D scene typically has a lot of noise such as extra objects, vegetation, clouds and other floating “blobs”. As a result, it looks messy and sometimes completely obfuscates the main object you want to show. Remove any unwanted objects to declutter the scene and make the important parts nicely visible.

![Uncropped vs cropped splat model](https://docs.maptiler.com/guides/geosplats/img/splats-uncropped.webp)

_Splat model of a water reservoir bank before cropping and cleaning (left) and after_

For best results, we recommend to crop the scene:

-   **In flat areas.** This helps your main object stand out and ensure that any included 3D objects are complete and not visually cut in half.
-   **Along roads or paths.** This makes it easier to place the model by aligning the roads in the model and on the map.

## Add location

If your splats PLY file says where the model is, the 3D Editor opens right at that location and [georeferences the model automatically](https://docs.maptiler.com/guides/geosplats/3d-editor/get-started/#automatic-georeferencing), with no need for you to find the place on the map. The same location is used when you georeference the model with the [Auto georeferencing API](https://docs.maptiler.com/cloud/admin-api/auto_georeference/).

To add the location, put these comments in the PLY file header, after the `format` line:

```text
ply
format binary_little_endian 1.0
comment epsg 32629
comment offsetx 594441.002
comment offsety 5772209.526
comment offsetz 3.234
comment source ExampleSoftware
element vertex 921348
...
```

-   `epsg` – EPSG code of the projected coordinate system your coordinates are in, for example `32629` for UTM zone 29N.
-   `offsetx`, `offsety` – easting and northing of the model’s origin in that coordinate system.
-   `offsetz` – height of the model’s origin. Optional.
-   `source` – name of the software that created the file. Optional.

The `epsg`, `offsetx`, and `offsety` comments are required to read the location. The vertex coordinates in the file stay local, relative to the offset: the absolute position of each point is its local coordinates plus the offset. The offset doesn’t need to be the exact center of your model, but `offsetx` and `offsety` must point somewhere inside the area the model covers for automatic georeferencing to work.

Some reconstruction software can write these comments for you. If you crop the model in another tool afterwards, check that the exported file still contains them.

## Next steps

When you have your splats PLY file ready, [**upload it here**](https://cloud.maptiler.com/tiles/new) and proceed to [locate and edit your splat model](https://docs.maptiler.com/guides/geosplats/3d-editor/get-started/) in the 3D Editor.
