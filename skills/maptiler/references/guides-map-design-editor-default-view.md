# Source: https://docs.maptiler.com/guides/map-design/editor/default-view/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Default map view | Guides | Map design"
description: "Set where your map opens: position, zoom, tilt, and rotation."
---

# Default map view

The default view is what people see first when they open your map. MapTiler maps start with the whole world at zoom level 1. If your map is about one city or country, set the view to that place.

## Set the default view

1.  In Map Designer, move the map to the position you want. To tilt or rotate it, hold the right mouse button and drag.
2.  Go to **Settings** (Alt + S).
3.  Next to **Map origin**, click the crosshair icon to use the current view.
4.  Save and [publish the map](https://docs.maptiler.com/guides/map-design/how-to-publish-a-map/).

You can also type the values yourself: the zoom level, the latitude and longitude of the map center, the tilt, and the rotation. To look up the coordinates of a place, use [Coordinate Finder](https://www.maptiler.com/tools/coordinates/).

## Where it applies

The default view is saved in the map style. Applications use it unless they set their own position. For example, if your code sets `center` and `zoom` when it creates the map, those values win.
