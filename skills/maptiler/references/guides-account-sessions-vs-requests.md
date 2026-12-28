# Source: https://docs.maptiler.com/guides/account/sessions-vs-requests/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Map usage: Sessions vs requests | Guides | Maps apis | Maps platform"
description: "Understanding the difference between map sessions and tile requests."
---

# Map usage: Sessions vs requests

MapTiler offers two models of measuring map traffic and other service usage: **sessions** and **requests**. Each [pricing plan](https://www.maptiler.com/cloud/pricing/), including the free one, defines a monthly limit on sessions and requests. When you hit either of these two limits, you get charged extra (on a paid plan) or your maps get suspended for the rest of the month (on a free plan).

Tip

To see which plan you’re on and how many sessions and requests you get, go to your [Account settings](https://cloud.maptiler.com/account/settings). To check how many you’ve used up, see the [Analytics](https://cloud.maptiler.com/account/analytics) page.

## Requests

A **request** (or **API request**, more specifically) is a single call to our [API services](https://docs.maptiler.com/cloud/api/reference/). These APIs are the mechanism that makes all our online services work: they display your maps, make it possible to search places, send coordinates, calculate elevation, or show weather animations.

In case of **map usage**, requests counts each individual API request for [map tiles](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/) (pieces of the map). When the user is moving around the map and zooming in and out, the map application needs to load more tiles to show the required areas or details. This happens by requesting new tiles via an API call, and each of these API calls counts as a tile request.

Some of our services don’t necessarily involve a map. **Geocoding** makes it possible to search a place by its name or coordinates in any application, be it a map or a delivery form. The number of requests depends on configuration; for example, in case of predictive search where each key stroke gives the user new place suggestions, each key stroke also means a new API request to our API to get those suggestions.

Request types and how they're counted

This table lists all types of API requests, including tile requests, geocoding and other types, and how they're counted against [your API quota](https://cloud.maptiler.com/account/).

The request numbers in the table are for **tracking and billing purposes**. The number of requests that \*technically\* happen might be different.

| **Type** | **Requests** |
| --- | --- |
| TileJSONs, Style JSONs, Fonts, Viewers, XMLs | Free |
| Vector tile | 1 per tile |
| Rendered raster 512x512px tile including HiDPI/Retina | 4 per tile |
| Rendered raster 256x256px tile including HiDPI/Retina | 1 per tile |
| Single tile served from .mbtiles | 1 per tile |
| [Static maps API](https://docs.maptiler.com/cloud/api/static-maps/) image | 15 per image |
| Vector data (GeoJSON) | 1 per file |
| [Geocoding](https://docs.maptiler.com/guides/developer/location-services/geocoding-search/) (place search)  
_Batch geocoding: per each query in a batch_ \* | 1 per request |
| Elevation  
_Batch elevation retrieval: per each query in a batch_ \* | 1 per request |
| Coordinates conversion  
_Batch conversion: per each query in a batch_ \* | 1 per request |
| [Routing](https://docs.maptiler.com/guides/developer/location-services/routing/) (directions) | 8 per request |
| [Export](https://docs.maptiler.com/guides/account/export-multiplier/) | 50 per exported tile |

\* _If a single API request contains multiple queries, each counts separately. For example, a batch of 20 queries counts as 20 requests, even though it’s technically one API call._

## Sessions

A **session**, sometimes also called **map load**, starts when a user opens a webpage with the map. Then they can freely interact with the map and it counts as a single map session. Similarly, in case of [geocoding](https://docs.maptiler.com/guides/developer/location-services/geocoding-search/), a session includes all interactions with a search field in one sitting.

For billing purposes, a new session starts when:

-   User reloads the browser tab (with F5, Ctrl+R, Reload button),
-   A single continuous session duration exceeds **6 hours**,
-   The session reaches a total of **10,000 requests**.

Sessions are generally much easier to estimate. One session equals one page view, so it’s easy to check your web analytics and predict traffic or usage costs. Sessions also tend to be more cost-effective than requests, because a single session typically includes many API requests: a few tile requests to load the initial map view, then requesting additional tiles as the user interacts with the map, or requesting place search results as the user types in the search field.

### Session types

-   **Map session:** Interacting with a standard map (zooming, panning, changing map themes) or loading vector, raster, and 3D terrain tiles.
-   **Geocoding session:** Search box interactions, including text search queries and autocomplete suggestions.
-   **Weather session:** Visualizing weather conditions such as temperature, precipitation, and wind layers.
-   **3D session:** Interacting with 3D models implemented using [GeoSplats](https://docs.maptiler.com/guides/geosplats/) technology. Includes the underlying basemap.

All these session types are tracked independently. For example, a web application displaying a map with a search box and weather animation generates one map session, one geocoding session, and one weather session.

Map and weather sessions share the same usage pool. While tracked separately, both count against the same total quota limit. Geocoding and 3D sessions each have their own separate quotas.

3D sessions automatically include the basemap. Loading a 3D model on a basemap counts as a single 3D session, with no additional map session.

## Comparison

|   | **Sessions** | **Requests** |
| --- | --- | --- |
| **What’s measured** | (Re)load of a web page with a map, place search, or 3D model | Each individual API call for a map tile or a place search query (3D models don’t support individual requests) |
| **Duration** | Until page refresh (F5, Ctrl+R) or up to 6 hours/10k requests | N/A (usage is per request) |
| **Availability** | Only with MapTiler SDK JS or MapTiler plugin for Leaflet | General availability with MapTiler API |
| **Benefits** | Much easier to predict (1 session = 1 user visit), reduced costs for heavy user interaction, protection from usage spikes | More granular, works with all tools and libraries |
| **Best use case** | Applications with heavy user interaction per map view | Many map page views with little user interaction |

## Are you using sessions or requests?

Each of your map apps can be measured differently, per session or per request; there’s no global setting for the model used. So which one applies? That depends on implementation:

-   If your map app is implemented with [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/) (or the [MapTiler plugin for the Leaflet library](https://github.com/maptiler/leaflet-maptilersdk) which also uses the MapTiler SDK), then the usage is by default tracked **by session**. For special use cases where it makes sense, you can optionally [switch to requests](#switch).
    
-   If you built your map app using [MapTiler API](https://docs.maptiler.com/cloud/api/reference/) combined with 3rd party clients and libraries, then the traffic is tracked **by request**. Switching to sessions is not technically possible in this case.
    
-   If your map app includes a **3D model** implemented with the [GeoSplats SDK](https://docs.maptiler.com/geosplats-sdk/), loading and interacting with the model is tracked **by session**. Individual API requests are not supported due to the high data density and rendering complexity of splat models.
    

## Switching to requests in MapTiler SDK

If you’re using [**MapTiler SDK JS**](https://docs.maptiler.com/sdk-js/), you’re by default using sessions but can optionally switch to requests. This might be the preferred way to track your map usage in special cases where you expect many map views with little interaction. For example, you’re building a holiday booking app in which users browse many pages to see available options, but they don’t interact with the maps on those pages.

Switching from sessions to requests is done per map. Use the map config option [session](https://docs.maptiler.com/sdk-js/api/config/#session) and add this line to the code of each map which you want tracked per request: `maptilersdk.config.session = false`

See where it fits in the code

Here are some examples of a map configured to use requests instead of sessions. We've included just the body part of a fullscreen web app code to show you where the config belongs.

A map implemented with [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/):

```html
<body>
          <div id="map"></div>
          <script>
            maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
            maptilersdk.config.session = false;
            const map = new maptilersdk.Map({
              container: 'map', 
              style: maptilersdk.MapStyle.STREETS,
              center: [16.62662018, 49.2125578],
              zoom: 14 
            });
          </script>
          </body>
```

A map implemented with [MapTiler plugin for the Leaflet library](https://github.com/maptiler/leaflet-maptilersdk):

```html
<body>
          <script>
              const key = 'key';
              maptilersdk.config.session = false;
              const map = L.map('map').setView([0, 0], 1); 
              const mtLayer = L.maptiler.maptilerLayer({
                apiKey: key,
                style: L.maptiler.MapStyle.STREETS, 
              }).addTo(map);
          </script>
          </body>
```
