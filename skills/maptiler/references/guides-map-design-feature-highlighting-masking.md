# Source: https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Highlight a country with masking | Guides | Map design"
description: "Highlight specific countries by masking other vector features."
---

# Highlight a country with masking

Masking vector features on the map is a common cartography task. This page explains step by step how to highlight a particular country by masking others using the MapTiler Map Designer and the Countries tileset.

## Add the Satellite and Countries data sources

Create a new empty map from your MapTiler account, and select the Satellite tileset in the data sources window. Add the Countries tileset data source the same way as Satellite.

![countries\_mask\_1.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735307505937_1e251ef5ca.webp)

## Add the layers

Add the **satellite** (Satellite data source with layer _Satellite_) and **countries** (Countries data source with layer _administrative_) layers.

![countries\_mask\_3.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735307506833_20644e6830.webp)

![countries\_mask\_4.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735307507729_462d327340.webp)

In the Style tab, it appears black by default, as shown below. You’ll style it in the next step.

![countries\_mask\_5.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735307508369_9fe0a22d4a.webp)

## Style countries with an expression

In the **countries** layer, in the Data tab, set the filters _iso\_a2 != FR_ and _level = 0_

![countries\_mask\_6.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735307508881_9040a0a615.webp)

Set the color of the **countries** layer (in the Style tab) to white (#FFFFFF) and opacity to 65%. All countries except France will appear as semi-transparent white. You can, of course, select another country of interest using a different country code (use the Data tab to find out) and adjust colors as desired.

![countries\_mask\_7.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735261253009_7117e3bea2.webp)

## Highlight the selected country

It is possible to highlight France a bit further using the Countries tileset again. Right-click on the **countries** layer and select Duplicate. Rename (right-click on, for now, **countries copy**) the new layer to the **France border**. Adjust filter to _iso\_a2 = FR_.

![countries\_mask\_8.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735261254033_5e997fc5c1.webp)

In the Style tab, switch the Visualization value to Line. Set the Width to 2px and Blur to 3px.

![countries\_mask\_9.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735307511441_a3153e9660.webp)

The country name label may also be overlayed using MapTiler Planet data source and _place_ layer with filter _iso\_a2 = FR_.

![countries\_mask\_11.png](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735307511953_d760624619.webp)

Set up Visualization on Symbol, Fill Color on #FFFFFF and Outline Color on #000000.

![](https://docs.maptiler.com/guides/map-design/feature-highlighting/masking/17735292837137_00ffcf963d.webp)

## Text label masking (experimental)

It is possible to add more labels to the map, let’s say for every French city, and to mask them according to the shape of the country. From a new symbol layer, use a filter with an `within` expression including the GeoJSON description of the country polygon. The latter will render labels only for points being inside that polygon, so that would mask all labels outside France in our example.

```json
"filter": [
      "all",
      ["==", ["geometry-type"], "Point"],
      ["==", ["get", "class"], "city"],
      [
        "within",
        {
          "type": "Feature",
          "geometry": {
            "type": "Polygon",
            "coordinates": [[
            [x,y],
            [x,y],
            [x,y],
            .....
            ]]
          },
          "properties": {}
        }
    ]
]
```

The more the GeoJSON describes a complex shape, the more the map performance decreases.
