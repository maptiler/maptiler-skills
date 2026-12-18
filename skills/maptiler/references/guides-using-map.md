# Source: https://docs.maptiler.com/guides/using-map/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Use a ready-made map | Guides"
description: "Fastest ways to display MapTiler maps on your website."
---

# Use a ready-made map

The fastest way to show a map on your website is to [select one of our maps](https://cloud.maptiler.com/maps/) and add it in one of the ways described below.

Key

You’ll need a **MapTiler API key** to use our maps, otherwise they won’t work. If you’re not familiar with API keys, learn [what’s an API key and how to get one](https://docs.maptiler.com/guides/developer/credentials/api-key/). Each use case below explains where to put it.

You can also explore prepared [ready-to-use code examples](https://docs.maptiler.com/guides/maps-apis/maps-platform/use-maps-interactively-with-javascript/) that are available in your MapTiler account and customized for each map.

## Link to map

A simple link to your map [like this](https://api.maptiler.com/maps/bright-v2/?key=mNLmXyaTH4gRlwJHSYWp#6.2/46/8.5/15/60) allows you to specify the initial map location and zoom, bearing (map orientation), and pitch (visual tilt). 👉 [How to configure a link to map](https://docs.maptiler.com/guides/using-map/link/)

## Embed map as iFrame

For the easiest way to embed a map on your website, you need to wrap the link to your map in an iFrame. The possibilities are the same as for a link (described above). 👉 [How to embed map with iFrame code](https://docs.maptiler.com/guides/using-map/iframe/)

## Use a static map image

A static map loads as a simple cut-out image, so it’s not interactive or zoomable. However, it uses the latest map data whenever it loads, so it doesn’t get outdated like a screenshot would. In addition to custom initial position and view, a static map allows you to add one or more colored **markers** (pins), **lines** (paths), or **polygons** (areas). 👉 [How to use a static map image](https://docs.maptiler.com/guides/maps-apis/static-maps/static-maps-for-your-web/)

## Add map with our SDK

To create map experiences with _rich interactivity_ and _advanced visual effects_, you’ll need developer tools. Using [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/) gives you many options: You can add markers or trails to your map, highlight certain areas, add controls for users to adjust the map view to their needs, add 3D effects, animations, and much more.

-   See the collection of MapTiler SDK JS [code examples and tutorials](https://docs.maptiler.com/sdk-js/examples/)
-   Start with your favorite JS framework: [React](https://docs.maptiler.com/react/) • [Angular](https://docs.maptiler.com/angular/) • [Svelte](https://docs.maptiler.com/svelte/) • [Vue.js](https://docs.maptiler.com/vuejs/) • [Vite](https://docs.maptiler.com/vite/)

If you prefer another mapping library or need a mobile SDK or game engine instructions, you’ll find it all under [Developer resources](https://docs.maptiler.com/guides/developer/).

## Other options

Of course, you can use our maps in more ways than just showing them on a website. For example:

-   You can use your map [with a desktop GIS application](https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-load-maps-to-desktop-gis/).
-   You can use your map [with Tableau](https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-add-maps-to-tableau/).
-   You can use your map [in ATAK](https://docs.maptiler.com/guides/using-map/atak-maps/).
-   You can print your map.

## What’s next?

With a basemap selected and working, you’ll probably want to [add some custom data to it](https://docs.maptiler.com/guides/adding-data/) so that it shows whatever you want to share with the world.

Optionally, you can also [adjust the map design](https://docs.maptiler.com/guides/map-design/editor/) to use your brand colors, custom icons, fonts and so on. All our maps are fully customizable!
