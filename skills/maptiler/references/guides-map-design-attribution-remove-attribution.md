# Source: https://docs.maptiler.com/guides/map-design/attribution/remove-attribution/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Get a map without attribution | Guides | Map design"
description: "Remove map attribution legally, without breaking any license."
---

# Get a map without attribution

The [map attribution](https://docs.maptiler.com/guides/map-design/attribution/add-attribution/) must be present on every map, as required by our [Terms and Conditions](https://www.maptiler.com/terms/#MapDataAttribution). If you need a clean map, for example for a video, you can remove parts of the attribution under the conditions explained on this page.

## Remove MapTiler attribution

-   The **MapTiler logo** is only mandatory for free accounts. With any of our [paid plans](https://www.maptiler.com/cloud/pricing/), you can remove it. Maps made with [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/) detect the plan and remove the logo automatically.
    
-   The **© MapTiler** text with a link is mandatory for everyone. To remove it, you need our written permission. [Contact our Sales team](https://www.maptiler.com/#contact) to arrange it.
    

## Remove OSM attribution

You can remove the **© OpenStreetMap contributors** link only if your map doesn’t contain any data protected by the [OpenStreetMap (OSM) license](https://www.openstreetmap.org/copyright).

Our maps are built on [MapTiler Planet](https://www.maptiler.com/planet/), which contains OSM data. To get a map without it, replace this dataset with [MapTiler Planet Lite](https://www.maptiler.com/attribution-free-map/). Planet Lite contains much less detail and its maximum zoom level is 10, so it’s good for maps of countries and regions, but not for maps of cities.

### 1\. Select a compatible map

Planet Lite only works with older [v3 maps](https://docs.maptiler.com/updates/deprecated/#map-version). In the latest version of our maps, the replacement isn’t possible. The map also can’t contain any other datasets with OSM data. You can use:

-   [Basic v2](https://cloud.maptiler.com/maps/basic-v2/)
-   [Dataviz](https://cloud.maptiler.com/maps/dataviz/)
-   [Satellite](https://cloud.maptiler.com/maps/satellite/)
-   [Streets v2](https://cloud.maptiler.com/maps/streets-v2/)
-   [Toner v2](https://cloud.maptiler.com/maps/toner-v2/)
-   [Topo v2](https://cloud.maptiler.com/maps/topo-v2/)

You can also use your own map based on one of these, if you haven’t added any OSM data to it.

### 2\. Replace the dataset

1.  Open one of the compatible maps and click **Customize**.
    
2.  In the map editor, select **Data sources** in the left menu.
    
3.  Right-click **MapTiler Planet v3** and select **Replace**.
    
    ![Replace MapTiler Planet data source](https://docs.maptiler.com/guides/map-design/attribution/remove-attribution/data-source-replace.png)
    
4.  Search for `planet lite` and select **MapTiler Planet Lite v3**. The preview compares both datasets. Zoom in to your area to see whether Planet Lite has enough detail for you.
    
    ![Compare data sources](https://docs.maptiler.com/guides/map-design/attribution/remove-attribution/replace-planet-compare.webp)
    
5.  Click **Continue** and confirm the replacement.
    
    If you’re asked what to do with layers that don’t exist in Planet Lite, select **Delete**. Preserved layers would keep the OSM data in your map.
    
6.  Check the attribution in the lower-right corner. If it only says **© MapTiler**, your map no longer contains OSM data.
    
7.  **Save** and **Publish** the map.
    

You can now use the map without the OSM attribution on the web, in videos, in games, or in print. Maps made with [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/) remove it automatically.
