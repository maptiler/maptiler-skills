<!-- Source URI: maptiler://schemas/summary -->
<!-- Synced from maptiler-docs MCP (resource) -->

# MapTiler Vector & Raster Tileset Schemas Summary

Overview of vector tile layer specifications and raster technical properties available via `get_schema`.

## Vector Tilesets

| Tileset ID | Name | Layer Count | Key Layers |
| :--- | :--- | :---: | :--- |
| `planet-v4` | **MapTiler Planet v4** | 78 | aerialway, aerialway_label, archipelago_label, aviation, aviation_line, bridge... |
| `buildings` | **MapTiler Buildings** | 3 | building, building_entrance, building_label |
| `contours` | **MapTiler Contours** | 3 | contour, contour_ft, high-res |
| `outdoor` | **MapTiler Outdoor** | 3 | outdoor_poi, ski, trail |
| `ocean` | **MapTiler Ocean** | 4 | contour, contour_line, landform, water_name |
| `cadastre` | **MapTiler Cadastre** | 7 | address, building, landuse, parcel, parcel_name, survey_point... |
| `landcover` | **MapTiler Landcover** | 1 | globallandcover |
| `omt-planet` | **OpenMapTiles Planet** | 16 | aerodrome_label, aeroway, boundary, building, housenumber, landcover... |
| `planet` | **MapTiler Planet v3** | 17 | aerodrome_label, aeroway, boundary, building, globallandcover, housenumber... |
| `planet-lite` | **MapTiler Planet Lite** | 14 | aerodrome_label, boundary, globallandcover, landcover, landuse, mountain_peak... |
| `countries` | **MapTiler Countries** | 2 | administrative, postal |
| `grid` | **MapTiler Grid** | 7 | dateline, grid_wgs_84, timezone, timezone_label, utc_offset_zone_dst, utc_offset_zone_label... |
| `land` | **MapTiler Land** | 1 | land |
| `landform` | **MapTiler Landform** | 11 | cliff, cliff_area, cliff_label, mountain_range_centroid, mountain_range_label, peak... |
| `ch-swisstopo-lbm` | **CH Swisstopo LeichteBasiskarte** | 20 | aerodrome_label, aeroway, area_name, boundary, building, building_ln... |
| `jp-gsi` | **JP GSI** | 24 | AdmArea, AdmBdry, Anno, BldA, Cntr, Cstline... |
| `jp-gsi-building` | **JP GSI Building** | 1 | gsi_building |
| `fr-cadastre` | **France Cadastre** | 3 | batiments, parcelles, sections |
| `nl-cartiqo` | **NL Cartiqo** | 12 | agricultural, boundaries, infrastructure, labels, natural, obstructions... |
| `uk-openzoomstack` | **UK OS Open Zoomstack** | 18 | airports, boundaries, buildings, contours, etl, foreshore... |

## Raster Tilesets

| Tileset ID | Name | Format | Resolution | Max Zoom |
| :--- | :--- | :---: | :--- | :---: |
| `satellite` | **Satellite** | `jpg` | - **5–50 cm/px** in the most economically active areas (most of Western Europe and the USA); - **1 m/px** across most other densely populated regions (e.g., India, the Middle East, Central America, coastal Australia, South-East Asia); - **2 m/px** elsewhere (including remote areas such as the Amazon, the Sahara, and the Mongolian steppes). For details about your country, visit the [satellite product page](https://www.maptiler.com/satellite/#region-active). | 22 |
| `satellite-night` | **Satellite Night** | `webp` | cca 450 m | 6 |
| `terrain-rgb` | **Terrain RGB** | `webp` | 30 m globally, 5 m in specific areas | 14 |
| `terrain-3d` | **Terrain 3D** | `quantized-mesh-1.0` | Variable | 15 |
| `ocean-rgb` | **Ocean RGB** | `webp` | 300 m | 7 |
| `hand-drawn-hillshading` | **Hand drawn hillshading** | `webp` | 30 m | 9 |
| `land-gradient` | **Land Gradient** | `webp` | Variable | 4 |
| `weather` | **Weather data** | `png/webp` | Variable | - |
