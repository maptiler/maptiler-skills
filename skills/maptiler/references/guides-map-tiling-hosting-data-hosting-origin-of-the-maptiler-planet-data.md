# Source: https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Origin of the MapTiler Planet data | Guides | Map tiling hosting | Data hosting"
description: "Comprehensive overview of data sources powering the MapTiler Planet."
---

# Origin of the MapTiler Planet data

MapTiler Planet is compiled from many data sources. Using local data sources increases the quality of the whole dataset and brings the base maps to their best for our customers.

## Natural Earth

Natural Earth is a public dataset at 1:10 m, 1:50 m, and 1:110 million scales. Due to its small scale, the detail and quality of these vector data are perfect for showing the entire planet up to zoom 6. This dataset contains cultural vector data - such as countries, administrative divisions, urban polygons, or water boundaries - and physical vector data - such as the ocean, rivers, lakes minor islands, or glaciated areas. We always use the latest version of Natural Earth, currently version 5 (2023-12-19).

## OpenStreetMap

[OpenStreetMap data](https://osm.org/) is the main data source of our maps. OSM is a collaborative project to create a free editable map of the world and offers street-scale quality data with regular updates. Every day OSM data receive millions of updates from community contributors.

To avoid having low-quality or even misleading edits and inconsistency in data, we collaborate with our partners and use additional tools and technologies on top of OSM to drive a higher level of detail, quality, and accuracy on the map. Our data from OSM are updated twice a month after they’ve been scanned for vandalism, topology errors, and inconsistency.

![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/4410415506321_f57b6a56d3.webp)![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/4410415506961_5c04846ae8.webp)

## Building footprints

The building footprints are a joint product of [Microsoft Building Footprints](https://www.microsoft.com/en-us/maps/building-footprints), [Esri Community Maps Program](https://communitymaps.arcgis.com/) and [Google Open Buildings](https://sites.research.google/open-buildings/) dataset. They combine the positional accuracy of Microsoft’s footprint data creation and authoritative tags such as name and address provided by authoritative sources in collaboration with Esri. Google Open buildings use a deep learning model that was trained to determine the footprints of buildings from high resolution satellite imagery. This causes one of the biggest steps forward in our maps. Check out the difference between OpenMapTiles and MapTiler Planet in the US, Canada, Australia, parts of Central and South America, as well as parts of Africa and Asia. The building footprint is also updated on bi-weekly basis.

![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/4410415507217_583bd05e72.webp)![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/4410415507729_fd2029af25.webp)

| **Country** | **MT Planet (2023-11-12)** | **OMT Planet (2024-01-01)** |
| --- | --- | --- |
| Argentina | 27 247 549 | 940 478 |
| Australia | 12 198 751 | 2 751 705 |
| Bolivia | 7 373 737 | 361 227 |
| Brazil | 116 340 933 | 9 100 222 |
| Canada | 13 268 539 | 6 352 601 |
| Chile | 10 211 127 | 674 900 |
| Ethiopia | 34 219 748 | 1 051 211 |
| India | 431 933 620 | 12 963 324 |
| Indonesia | 101 919 944 | 39 805 929 |
| Japan | 68 748 109 | 20 742 530 |
| Kenya | 25 617 907 | 5 883 408 |
| Malaysia | 9 104 932 | 1 051 688 |
| Mexico | 65 404 400 | 2 767 762 |
| Nigeria | 62 904 923 | 11 321 420 |
| Philippines | 29 978 166 | 10 342 332 |
| Saudi Arabia | 6 024 823 | 135 271 |
| Tanzania | 29 799 157 | 14 342 154 |
| Thailand | 44 741 203 | 984 362 |
| Uganda | 22 263 584 | 8 086 615 |
| USA | 152 005 530 | 62 577 466 |
| Vietnam | 46 494 678 | 853 076 |
| **Planet** | **2 411 240 973** | **590 279 161** |

## GSI buildings

Thanks to our partnership with a Japanese company [Mierune](https://www.mierune.co.jp/aboutus), we got access to a dataset from The Geospatial Information Authority of Japan (GSI). This means that MapTiler users now can see building footprints even in the tiniest mountain village in Japan. GSI updates its data every three months.

![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/4410407980945_d5214bd11c.webp)

## Global landcover

Global landcover is a derivated product from imagery made by ESA as a part of the ESA Climate Change Initiative and in particular its Land Cover project. ESA Landcover v1.1 is processed and vectorized into a data source which we use in our MapTiler Planet for global landcover from zoom 0 to zoom 9. Data have six classes: crop, forest, grass, scrub, snow, tree.

## USGS landcover

For woodland in the USA, we use a data source produced by The United States Geological Survey (USGS). Land Cover - Woodland is a dataset that gathers woodland datasets from each of the states with irregular updates according to USGS standards. The latest version is from June 2021.

![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/4410407982865_637818e265.webp)

## Canadian landcover

Canadian open data offer the Land Features dataset as part of the CanVec series. The land features of the CanVec series contain landscape features of Canada such as islands, shoreline delineation, wooded areas, saturated soil features, and landform features (esker, sand, etc.). These data are further processed and reclassified to fit in our [schema](https://docs.maptiler.com/schema/planet/). It results in a very detailed land cover, even in the most remote parts of Canada. The currently used dataset was published in March 2019.

![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/4410407983249_233544eaab.webp)![](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/4410415509777_3ed6757d6c.webp)

## Glaciers

For polygons of glaciers we use open data from the GLIMS project. GLIMS (Global Land Ice Measurements from Space) is an initiative designed to monitor the world’s glaciers primarily using data from optical satellite instruments.

![Peek\_2022-11-07\_08-17.gif](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/10446720022545_fbbdfde791.webp)

![Peek\_2022-11-07\_08-10.gif](https://docs.maptiler.com/guides/map-tiling-hosting/data-hosting/origin-of-the-maptiler-planet-data/10446774238865_a8fe3d5ba0.webp)

## Useful links

[**MapTiler Planet Schema**](https://docs.maptiler.com/schema/planet/)

[Natural Earth Data](https://www.naturalearthdata.com/)  
[ArcGIS Community Maps](https://communitymaps.arcgis.com/)  
[Building Footprints](https://www.microsoft.com/en-us/maps/building-footprints)  
[Japan GSI](https://www.gsi.go.jp/ENGLISH/)  
[Open Street Map](https://www.openstreetmap.org)  
[GLIMS](https://www.glims.org/)
