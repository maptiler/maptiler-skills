# Source: https://docs.maptiler.com/guides/map-design/icons/sprites/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Using raster sprites (legacy) | Guides | Map design"
description: "Upload custom icons in the legacy sprite format."
---

# Using raster sprites (legacy)

A sprite is one image with many icons and a JSON file that describes them. If you have a sprite from a tool like Spreet or from an older map, you can upload it as it is instead of adding the icons one by one:

1.  Name the files exactly `sprite@2x.png` and `sprite@2x.json`. You can also put them in a ZIP archive.
2.  [Open your icon sets](https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/#open) and click the plus button to create a new set. _You can upload a sprite only to an empty set._
3.  Click the link for uploading a sprite, confirm, and select the files.

Both raster and SDF sprites work. If the sprite contains both types of icons, it’s split into two sets. After the upload, you can [edit the set](https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/) like any other. The [requirements and size limits](https://docs.maptiler.com/guides/map-design/icons/prepare-custom-icons/) for icons apply here too.

Tip

You can’t change the color of icons from a raster sprite. If you need that, [prepare the icons in vector format](https://docs.maptiler.com/guides/map-design/icons/prepare-custom-icons/#vector) and upload them individually.
