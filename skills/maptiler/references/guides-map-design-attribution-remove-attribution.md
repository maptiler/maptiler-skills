# Source: https://docs.maptiler.com/guides/map-design/attribution/remove-attribution/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Get a map without attribution | Guides | Map design"
description: "Learn when and how to remove map attribution legally."
---

# Get a map without attribution

The [map attribution](https://docs.maptiler.com/guides/map-design/attribution/add-attribution/) must be present on every map, as outlined by our [Terms and Conditions](https://www.maptiler.com/terms/#MapDataAttribution). But what if you need a clean map, for example for use in videos? Removing the attribution is legally possible if you adhere to the rules explained on this page.

## Remove MapTiler attribution

Our map attribution consists of [several parts](https://docs.maptiler.com/guides/map-design/attribution/add-attribution/#parts). The MapTiler-branded parts are the **MapTiler logo** and the **© MapTiler** text with link. Here’s how to remove them:

-   The **logo** is only mandatory for free users. So, to be eligible to remove it, simply upgrade to any of our [paid plans](https://www.maptiler.com/cloud/pricing/). Maps implemented with [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/) detect the license and the logo gets removed from your map automatically.
    
-   The **© MapTiler** link is mandatory for all users. To remove it, you need written permission. Please [contact our Sales team](https://www.maptiler.com/#contact) to arrange it.
    

## Remove OSM attribution

The **© OpenStreetMap** link is another mandatory part of our [map attribution](https://docs.maptiler.com/guides/map-design/attribution/add-attribution/). You can only remove it if your map doesn’t contain any data protected by the [OpenStreetMap (OSM) license](https://www.openstreetmap.org/copyright). The steps below help you update your map to use only non-OSM data.

### 1\. Select a compatible map

Removing the OSM attribution requires you to replace the main map data source, which is OSM-based, with an alternative one. We’ll get to that part in the next step.

However, some maps use more than one data source, and these additional datasets may contain OSM data too. They cannot be replaced, so you need to select a map without them. The following maps are safe to use:

-   [Base](https://cloud.maptiler.com/maps/base-v4/)
-   [Bright](https://cloud.maptiler.com/maps/bright-v2/)
-   [Dataviz](https://cloud.maptiler.com/maps/dataviz-v4/)
-   [Satellite](https://cloud.maptiler.com/maps/satellite-v4/)
-   [Streets](https://cloud.maptiler.com/maps/streets-v4/)
-   [Toner](https://cloud.maptiler.com/maps/toner-v2/)
-   [Topo](https://cloud.maptiler.com/maps/topo-v4/)

You can also use a custom map derived from these map styles. Just make sure the map hasn’t been enriched with any OSM-based content.

### 2\. Replace map data source

All our maps use the same main OSM-based dataset: [MapTiler Planet](https://www.maptiler.com/planet/). We provide another global dataset as an OSM-free alternative: [MapTiler Planet Lite](https://www.maptiler.com/attribution-free-map/). To remove the OSM attribution, you need to switch your map’s main data source from `MapTiler Planet` to `MapTiler Planet Lite`.

Note that MapTiler Planet Lite, as the name suggests, is “light”, meaning it contains much less data. The maximum zoom level is 10 (for MapTiler Planet it’s 15). This is fine for showing global context on the level of countries and larger administrative units, but not for detailed maps.

#### How to switch to Planet Lite

1.  In your MapTiler account, [page **Maps**](https://cloud.maptiler.com/maps/), select one of the compatible maps and click on **Customize**.
    
2.  In the map editor, select **Data sources** in the left menu.
    
3.  Right-click on the **MapTiler Planet** data source and select **Replace**.
    
    ![Replace MapTiler Planet data source](https://docs.maptiler.com/guides/map-design/attribution/remove-attribution/data-source-replace.png)
    
4.  In the new window, search for `MapTiler Planet Lite` and select it. You’ll get a comparison of the two data sources for your current map view. MapTiler Planet Lite contains less detail, which is visible on higher zoom levels, so you may need to zoom in to your area of interest to see any difference. The screenshot below shows an example on zoom level 11.
    
    ![Compare data sources](https://docs.maptiler.com/guides/map-design/attribution/remove-attribution/replace-planet-compare.png)
    
5.  In most maps, you’ll get a warning that the replacement will affect some style layers in your map, because the new data source doesn’t contain data for them. This is expected, so confirm the replacement and then proceed to **Delete** these layers.
    
    ![Remove layers with missing data](https://docs.maptiler.com/guides/map-design/attribution/remove-attribution/replace-planet-layers.png)
    
6.  **Save** and **Publish** the map under a name of your choice.
    

Your map now contains no OSM data, and you’re eligible to use it without the © **OpenStreetMap** attribution in videos, print, on the web, or in games. If you’re using [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/) to implement the map, the SDK detects the source dataset and removes the OSM attribution automatically.
