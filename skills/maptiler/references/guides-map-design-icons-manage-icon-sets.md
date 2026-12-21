# Source: https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Manage icon sets | Guides | Map design"
description: "Create, edit, and swap entire map icon sets."
---

# Manage icon sets

Icons are stored in **icon sets**. There are three types:

-   **Catalog sets** contain our default map icons. You can’t add, remove, or replace icons in them, but you can [style the icons](https://docs.maptiler.com/guides/map-design/icons/#style-icons) in your maps and copy them to your own sets.
-   **Custom sets** are sets that you create and fill with your own icons.
-   [**Migrated sets**](https://docs.maptiler.com/guides/map-design/icons/migrated-sets/) are only present if you uploaded any icons before we introduced individual icon management.

## Open your icon sets

1.  Open any map in [Map Designer](https://cloud.maptiler.com/maps/editor).
    
2.  Open the menu in the upper-right corner and click **Icon sets**.
    
    ![Open icon set management](https://docs.maptiler.com/guides/map-design/icons/img/settings-icons.png)
    

Warning

Icon sets are shared across all your maps. When you edit a set, the change affects every map that uses it, not just the one you have open.

## Add icons

You can only add icons to custom sets:

1.  In **Icon sets**, click the plus button to create a new empty set, or select an existing custom set.
    
2.  Click **Add icons**. (Alternatively, you can [upload an entire sprite](https://docs.maptiler.com/guides/map-design/icons/sprites/).)
    
3.  Upload individual icon files or a ZIP archive:
    
    -   **Vector icons (SVG)** must be monochrome. You’ll be able to change their color, outline, and other properties in your maps.
    -   **Multi-color vector icons** keep their colors only if you turn off the **Customizable icons (SDF sprite)** option in the upload dialog. You can change this option only when the set is empty.
    -   **Raster icons (PNG)** keep their colors and render in half of their original size in the map.
    
    ![Turn off customizability for vector icons](https://docs.maptiler.com/guides/map-design/icons/img/customizable-vector-icons.png)
    

Not sure which format to use? See 👉 [how to prepare custom icons](https://docs.maptiler.com/guides/map-design/icons/prepare-custom-icons/#format).

### Combine vector and raster icons

The first icon you add decides the type of the set: **customizable** (vector) or **not customizable** (raster). You can’t change the type later, and it limits which icons you can upload or copy to the set:

| Icon | Customizable set | Non-customizable set |
| --- | --- | --- |
| **Vector** | ✅ | ✅ Converted to raster, can’t be styled |
| **Raster** | ❌ | ✅ |

If you upload both types to a customizable set at once, you can split them: vector icons go to the current set and raster icons to a new one.

## Swap icon sets

Swapping replaces one set with another in all layers of the map that use it. It’s useful when you have a new design of the same icons.

Icons are matched by name, so the new set must contain **all icon names from the old set**. Extra icons don’t matter. If an icon is missing from the new set, it disappears from the map.

1.  Open **Quick edits** and scroll to the **Map icons** section. It lists all icon sets used in the map.
2.  Click the set you want to replace, and then click the new set.

If some icons are missing from the new set, you’ll get a warning before the swap. Some icons only appear at certain zoom levels or places, so check the map thoroughly if you decide to continue.

Note

Many maps use several icon sets, for example separate ones for transportation and subway. To replace all icons, swap each set.

## Edit icons and sets

To rename, duplicate, or delete a custom set or an icon in it, right-click it. You can also replace an icon with a new file or copy it to another set.

### Rename an icon

Maps find icons by their name. If you rename an icon that is used in a map, _it disappears from the map_ until you [select it again](https://docs.maptiler.com/guides/map-design/icons/#replace-icon) in every layer that uses it. To be safe, only rename icons in sets that aren’t used in any map.

Renaming an entire icon set is safe.

### Delete icons and sets

You can’t delete a set that is used in a map. To see where it’s used, select the set and check the **Maps using this set** section in the right panel. [Swap the set](#swap) in those maps first, and then delete it.

You can delete individual icons at any time, but there’s no way to check whether a specific icon is in use. If the set is used in a map, the deleted icon might disappear from it.
