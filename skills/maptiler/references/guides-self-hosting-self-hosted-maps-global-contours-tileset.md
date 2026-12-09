# Source: https://docs.maptiler.com/guides/self-hosting/self-hosted-maps/global-contours-tileset/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Global Contours tileset | Guides | Self hosting | Self hosted maps"
description: "How to use MapTiler Global Contours tileset in meters/feet."
---

# Global Contours tileset

The Global Contour lines tileset by MapTiler contains contour lines in both imperial (feet) and metric  (meters) system. This articles describes how to work with both of them.

![vrstevnice.png](https://docs.maptiler.com/guides/self-hosting/self-hosted-maps/global-contours-tileset/15105682273169_4e87199cee.webp)

[Topo style | Maps | MapTiler](https://www.maptiler.com/maps/#style=topo&mode=2d&position=13.55/46.95406/10.90823)

## Technical parameters

Contour lines are generated between zoom levels 9 and 14 in the PBF vector format. The tileset contains two layers: **_\-deactivate_** and **_contour\_ft_**. Each LineString segment contains attributes: 

-   **_height_** - representing elevation
-   **_nth\_line_** - marking every 1st, 2nd, 5th and 10th line
-   **_glacier_** - indicating, whether the segment intersects with the glacier or not

The interval between contour lines is

-   10 meters
-   20 feet

See the [MapTiler Contours schema](https://docs.maptiler.com/schema/contours/) section for more technical details.

## How to change Meters to Feet in the map using style.json

In the style.json of your map, you have to change the source-layer attribute from contour to cotour\_ft:

**Using contours in meters**

```json
{
  "id": "contour",
  "type": "line",
  "source": "contours",
  "source-layer": "contour",
  "minzoom": 11,
  "paint": {
  "line-color": "hsl(36, 39%, 49%)",
  "line-width": 0.8
  },
  ...
}
```

**Using contours in feet**

```json
{
  "id": "contour",
  "type": "line",
  "source": "contours",
  "source-layer": "contour_ft",
  "minzoom": 11,
  "paint": {
  "line-color": "hsl(36, 39%, 49%)",
  "line-width": 0.8
  },
  ...
}
```

You can switch the unit system in the Advanced Style editor:

![image-20230424-123852.png](https://docs.maptiler.com/guides/self-hosting/self-hosted-maps/global-contours-tileset/15105775429521_c1f6b76b2c.webp)

## Switch between meters and feet using MapTiler SDK

When switching the layer source, the layer must be removed and added back.

```js
const changeLayerSource = function (layer_id, source) {
  // get layer definition, remove layer, add layer
  const oldLayers = map.getStyle().layers;
  const layerIndex = oldLayers.findIndex((l) => l.id === layer_id);
  const contourDef = oldLayers[layerIndex];
  const before = oldLayers[layerIndex + 1] && oldLayers[layerIndex + 1].id;
  contourDef["source-layer"] = source;
  map.removeLayer(layer_id);
  map.addLayer(contourDef, before);
};
```

Example: [https://docs.maptiler.com/sdk-js/examples/contour-meter-feet/](https://docs.maptiler.com/sdk-js/examples/contour-meter-feet/)

## Generalization

The geometry of the contour lines is generalized on zoom levels 9 to 11. From zoom level 12 best line geometry is used. But not all contour lines are included in the data source on every zoom level. From zoom ZL9 to ZL14, contour lines are gradually added in increments of 500 and 10.

## License conditions

With the use of this tileset, you must visibly credit these attributions:

[© MapTiler](https://www.maptiler.com/copyright/)

## Usage in MapTiler

The [Contours tileset](https://cloud.maptiler.com/tiles/contours/) is available for all users of the [MapTiler](https://cloud.maptiler.com/) platform in the [Tiles](https://cloud.maptiler.com/tiles/) section. Contour tileset is already part of pre-defined map styles:

-   [Outdoor](https://www.maptiler.com/maps/#style=outdoor-v4&mode=2d&position=14.86/46.81031/10.26298)
-   [Winter](https://www.maptiler.com/maps/#style=winter-v4&mode=2d&position=14.86/46.81031/10.26298)
-   [Topo](https://cloud.maptiler.com/maps/topo-v4/)

See the documentation article about the practical usage of the Contour tileset:

-   [Improve terrain visualization in glacial regions](https://docs.maptiler.com/guides/map-design/editor/)
-   [Contours and mountain peaks in feet](https://docs.maptiler.com/guides/map-design/worldview/units/)

## Self-hosting via MapTiler data

The tileset is also available for download for self-hosted with [MapTiler Server](https://www.maptiler.com/server/) through the [MapTiler data](https://www.maptiler.com/on-prem-datasets/dataset/contours/) platform.

## Useful links

[MapTiler Contours schema](https://docs.maptiler.com/schema/contours/)
