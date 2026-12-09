# Source: https://docs.maptiler.com/guides/vector-data-editor/modify-vector-data/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Modify your vector features | Guides"
description: "Modify geometries, transform, and move your vector map features."
---

# Modify your vector features

After you [upload an existing dataset](https://docs.maptiler.com/guides/vector-data-editor/prepare-data-file/) or [add new vector features](https://docs.maptiler.com/guides/vector-data-editor/add-vector-data/), you can modify the features. This page explains how to change their geometry (shape or position). To modify properties, see [editing properties](https://docs.maptiler.com/guides/vector-data-editor/edit-properties/).

## Zoom to feature

To be able to edit a feature, first you need to find it on the map, which gets challenging in a large dataset with many features. Here’s how to make it easier:

1.  In the left menu, open **Features**.
    
2.  In the list, select the feature you want to edit. _Note that search in the menu is for searching the map, not your list of features._
    
3.  Under Geometry, click **Zoom to feature**. The map will smoothly move and zoom into the right place. (Alternatively, right-click on a feature and select **Zoom to feature** from the context menu.)
    

![Zoom to feature](https://docs.maptiler.com/guides/vector-data-editor/img/VDE-zoom.webp)

## Select feature or nodes

To select one or more features:

1.  Open the **Features** list.
    
2.  Right-click on a feature to show the context menu and click **Select in map**. For multiple features, first hold down `Shift` or `Ctrl` to select them in the list and then use the right-click.
    

To select specific nodes in a line or polygon:

1.  In the tools panel on the right, activate the **Select** mode.
    
2.  Click on the desired nodes in the feature. Hold down `Shift` to select consecutive nodes or `Ctrl` to cherry-pick nodes.
    

## Move features

Moving features is by default turned off, so first you need to enable it:

1.  In the left menu, open **Settings**.
    
2.  In the **Draw** section, enable **Dragging**. _Note that if there are many properties, the Draw section will be at the bottom._
    
    ![Switch on dragging](https://docs.maptiler.com/guides/vector-data-editor/img/VDE-dragging.png)
    
3.  [Select](#select) the feature or individual nodes you want to move, and drag them to a new position.
    

Warning

Note that when you move a geometry with [elevation](https://docs.maptiler.com/guides/vector-data-editor/edit-properties/#calculate-elevation) filled in, the elevation value is lost.

## Duplicate features

1.  In the left menu, open **Features**.
    
2.  Right-click on a feature to show the context menu and click **Duplicate**.
    

## Transform features

The editor also offers advanced methods to transform your lines and polygons:

1.  [Select](#select) the features or individual nodes you want to transform and click **Transform geometry**.
    
    ![Transform geometry](https://docs.maptiler.com/guides/vector-data-editor/img/VDE-transform.png)
    
2.  Select the transformation method: **Simplify** or **Smoothen**.
    

### Simplify

Simplification removes points (nodes) from a feature. This is handy if the feature is too detailed, for example if the points are created by a GPS tracking device. Adjust the **tolerance** to see how many points there will be in the simplified result.

Simplification works best for shapes with many excessive nodes that don’t improve precision. Removing these nodes makes no visible difference and the feature is easier to work with. Also, you need fewer API requests to [calculate elevation](https://docs.maptiler.com/guides/vector-data-editor/edit-properties/#calculate-elevation). However, keep in mind that horizontally straight lines aren’t necessarily flat vertically, and simplification might reduce accuracy that’s critical for elevation profiles and terrain analysis. Consider your needs and keep enough nodes to preserve meaningful detail in your data.

### Smoothen

Smoothening adds points (nodes) to a feature. This method is helpful when you’ve created your lines or polygons by hand and want to change their pointy edges into smooth curves for a more polished look.

-   Smoothening **lines** provides better results if applied to specific nodes rather than a whole line. **Sharpness** determines how round the edges will be.
    
-   Smoothening **polygons** adds new nodes evenly between existing nodes. **Levels** determine how many nodes will be added per edge, with each level doubling the count.
    

## Delete features

1.  In the tools panel on the right, activate the **Select mode**.
    
2.  [Select](#select) the feature or individual nodes you want to delete.
    
3.  Use the **Delete feature** button. It appears under the tools panel on the right side when a feature is selected. Alternatively, you can use a keyboard shortcut.
    

## Keyboard shortcuts

When working with Vector Data Editor frequently, you can be more efficient with keyboard shortcuts. Click **Help** in the bottom left corner of the editor and select **Keyboard shortcuts** to see what’s available.

## What’s next?

When you’re happy with the feature geometries, review and [edit their properties](https://docs.maptiler.com/guides/vector-data-editor/edit-properties/).

If you consider the dataset final, go ahead and [add the features to your map](https://docs.maptiler.com/guides/vector-data-editor/use-vector-data/).
