# Source: https://docs.maptiler.com/guides/map-design/feature-highlighting/buildings/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Style individual buildings | Guides | Map design"
description: "Highlight specific buildings with custom colors or 3D shapes."
---

# Style individual buildings

You can make selected buildings stand out on your map with a custom color or a 3D shape. To do that, add a layer that contains only these buildings and style it separately.

![Buildings of one castle styled in different colors and 3D](https://docs.maptiler.com/guides/map-design/feature-highlighting/buildings/styled-buildings.webp)

## Add a building layer

MapTiler maps already show buildings, but you can’t select individual ones in them. For that, you need the **Buildings** dataset, where each building has its own ID.

1.  In your MapTiler account, go to [**Maps**](https://cloud.maptiler.com/maps/) and click the map you want to use. It can be any map, including a custom one.
    
2.  Under the map preview, click **Customize**. This opens the map in [Map Designer](https://docs.maptiler.com/guides/map-design/editor/).
    
3.  Go to **Layers**, click the plus button, and select **Layer**.
    
4.  Find the **Buildings** dataset and select the `building` layer in it. Add it to your map.
    

## Select your buildings

Your map now has a new layer in the **Built-up** block that shows all buildings. Filter it to keep only those you want to style.

1.  Zoom in to your building. In the layer panel, switch from **Style** to **Data**. Click the building to show its details and click its **id** to copy it.
    
    ![Details of a building with its ID](https://docs.maptiler.com/guides/map-design/feature-highlighting/buildings/copy-id.webp)
    
2.  In the **Filter** section, click the plus button and select **id**.
    
3.  Paste the building ID and press Enter. Then hover over the ID and click the circle to select only this value. All other buildings disappear from the layer.
    
    ![Filter with one building ID selected](https://docs.maptiler.com/guides/map-design/feature-highlighting/buildings/add-ids.webp)
    

To style more buildings in the same way, add their IDs to the same filter.

Large buildings can consist of several parts, each with its own ID. If only a part of the building is selected, add the IDs of the other parts too.

## Change the color

Switch back to **Style** and set the color, opacity, outline, or other properties.

![Building styled with a custom color](https://docs.maptiler.com/guides/map-design/feature-highlighting/buildings/building-color.webp)

## Make buildings 3D

1.  In the **Style** tab, change **Visualization** to **Extrusion**.
2.  Set the **Height** in meters. You can find the approximate height of the building in its details, where you copied the ID.
3.  Hold the right mouse button and drag to tilt the map and check the result.

![Building with a 3D shape](https://docs.maptiler.com/guides/map-design/feature-highlighting/buildings/extrusion.webp)

### Your building is hidden

Some maps, such as Streets, already have a layer with 3D buildings. It can cover your building or show through it. To fix it, remove your building from that layer:

1.  Select the layer, for example **Building 3D**, and switch to **Data**.
2.  Change **Data source** to **Buildings**, because the original data doesn’t have building IDs.
3.  Add a filter by **id**, add the ID of your building, and click it so that it turns red.

If you don’t need other buildings in 3D, hide the whole layer with the eye icon instead.

## Style each building differently

1.  Right-click your building layer and select **Duplicate**. Rename the copy so that you can tell the layers apart.
    
2.  Switch to **Data** and change the filter to another building.
    
3.  Switch to **Style** and adjust the layer. Repeat for all buildings you want to style separately.
    
    ![Several buildings in different colors](https://docs.maptiler.com/guides/map-design/feature-highlighting/buildings/multiple-buildings.webp)
    

When you’re done, set the [default view](https://docs.maptiler.com/guides/map-design/editor/default-view/) to your buildings, so that the map doesn’t open with the whole world. Then [publish the map](https://docs.maptiler.com/guides/map-design/how-to-publish-a-map/) to use it on your website.
