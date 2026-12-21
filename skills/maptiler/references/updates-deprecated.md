# Source: https://docs.maptiler.com/updates/deprecated/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Deprecated maps and datasets | Guides"
description: "How deprecated maps and datasets affect your projects."
---

# Deprecated maps and datasets

In your MapTiler account, older resources now have a `deprecated` label. A resource can be either a [**map** (style)](https://docs.maptiler.com/guides/how-maps-work/#map-style) or a [**dataset** (tileset)](https://docs.maptiler.com/guides/how-maps-work/maptiler-datasets/).

Deprecation means that the map or dataset has become legacy and we have replaced it with a newer version. For example, the [3rd generation](https://docs.maptiler.com/schema/planet/) of our main dataset MapTiler Planet has been deprecated and replaced with the [4th generation](https://docs.maptiler.com/schema/planet-v4/).

Note that some deprecated maps and datasets may no longer be listed in your MapTiler account at all, as their use in new projects is not recommended.

## How it affects your maps

We don’t remove deprecated maps and datasets. We just stop active development to focus on the latest versions, so there won’t be any further maintenance of the deprecated resources except for critical bug fixes.

Note

Existing projects built with deprecated resources **continue to work** normally. Your map applications or websites don’t break. They just **won’t receive updates** anymore.

-   **API endpoints:** Existing API endpoints, TileJSON URLs, `style.json` URLs, and XYZ raster tile requests continue to serve data.
-   **Data updates:** Deprecated vector and raster tilesets don’t receive updates. New roads, changed points of interest (POIs), or modified political boundaries won’t show up.
    -   _Exception: The MapTiler Planet v3 tileset will continue to receive data updates for a limited transition period of a few months._
-   **Map updates:** Deprecated map styles don’t receive design updates, typography tweaks, or new map layer additions.
-   **Maintenance:** We don’t patch technical issues, rendering artifacts, or data anomalies discovered in deprecated versions.
    -   _Exception: We’ll fix critical bugs that could cause your projects to stop working._

## Check your map’s version

Most of our maps are built on **MapTiler Planet**, our main dataset. When these docs say “v3 map” or “v4 map”, they mean _the version of Planet that the map uses_. This isn’t always the same number as in the map’s name or ID (visible in the map’s URL), because maps and datasets are versioned separately and some map versions were skipped.

| Map | Example of map ID | Dataset it uses | In the docs |
| --- | --- | --- | --- |
| Current catalog maps | `streets-v4` | [MapTiler Planet v4](https://docs.maptiler.com/schema/planet-v4/) | v4 map |
| Older catalog maps | `streets-v2` | [MapTiler Planet v3](https://docs.maptiler.com/schema/planet/) | v3 map |

Note

Some special maps might not have been upgraded to v4, for example Toner.

**Custom maps** keep the version of the map you started from. For example, if you customized `streets-v2`, you have a v3 map. To check it, open the map in Map Designer and look for MapTiler Planet in the **Data sources** panel.

The version matters when you edit the map’s design, because Planet v3 and v4 use different layers and attributes. For example, country borders are in the `boundary` layer in v3, but in the `country_border` layer in v4.

## Use latest resources

For all new projects, we strongly recommend using the latest datasets and map styles, labeled `new` in your MapTiler account. These resources get maintenance, improvements, and features unavailable in previous versions. The main benefits of using new resources include:

-   Continuous global data updates
-   Better performance thanks to optimized data schemas
-   Better customization experience in [Map Designer](https://docs.maptiler.com/guides/getting-started/map-design/)
-   New rendering features: 3D buildings, dynamic terrain, localization, etc.

## Migrate existing projects

The steps to replace deprecated resources in your existing projects depend on the project implementation:

### Catalog maps

If you’re using one of our older catalog maps _without any design customization_, upgrade it to a new map style by updating the `map_id` or the `style.json` URL in your map initialization code.

**Example**

This iFrame code uses the older [Outdoor v2](https://cloud.maptiler.com/maps/outdoor-v2/) map:

`<iframe width="500" height="300" src="https://api.maptiler.com/maps/outdoor-v2/?key=YOUR_MAPTILER_API_KEY#2.5/49.34892/15.26930/"></iframe>`

To update the code to use the new [Outdoor v4](https://cloud.maptiler.com/maps/outdoor-v4/) map instead, replace the map style ID `outdoor-v2` with `outdoor-v4`.

Note

In map applications implemented with [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/), you don’t have to update anything – the latest built-in map styles are used automatically. See the [complete list of supported styles](https://docs.maptiler.com/sdk-js/api/map-styles/#mapstylelist). If you specifically want to keep using the previous map style, add the `_V2` suffix.

### Custom maps

Upgrading a deprecated custom map is more complex because different product generations use different internal data structures, so older maps are incompatible with newer datasets and vice versa. For example, the [Streets v2](https://cloud.maptiler.com/maps/streets-v2/) map uses [MapTiler Planet v3](https://cloud.maptiler.com/tiles/v3/) as its main data source, and it cannot be switched to [MapTiler Planet v4](https://cloud.maptiler.com/tiles/v4/).

This means that if you have a custom map based on an older catalog map like [Streets v2](https://cloud.maptiler.com/maps/streets-v2/), you can’t simply replace the underlying data source to get the latest data updates. In this case, you have two options:

-   Re-create your custom map design using the new map style, or
-   Keep the old design which continues to work, but without data updates.

### Tilesets

If your map project is consuming raw vector tiles, please review the [schema documentation](https://docs.maptiler.com/schema/) for the new generation, as schema modifications may have introduced breaking changes to data parsing.
