# Source: https://docs.maptiler.com/schema/ocean/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Ocean (`ocean` — vector)

Tileset containing isolines and areas of equal depths of world oceans and seas.

## Tileset Metadata

- **Layer Count:** 4

## Layers

### `contour`

Polygons mapping ocean and sea depths with depth values.

- Geometry: `Polygon`

**Fields:**

- **`depth`**: Minimal depth value (a negative number). Values: `0`, `-12000`

### `contour_line`

Lines mapping ocean and sea depths with depth values.

- Geometry: `LineString`

**Fields:**

- **`depth`**: Minimal depth value (a negative number). Values: `0`, `-12000`

### `landform`

Topographic earth features including canyons, hills, and ocean ridges.

- Geometry: `Geometry`

**Fields:**

- **`name`**: The name of landform entity.
- **`class`**: The type of landform entity. Values: `Bank`, `Caldera`, `Canyon`, `Deep`, `Guyot`, `Hill`, `Knoll`, `Reef`, `Ridge`, `Seamount`, `Shoal`, `Valley`, `Sea Valley`

### `water_name`

Named ocean and sea polygons for water body labeling.

- Geometry: `Polygon`

**Fields:**

- **`name`**: The name value of the water body.
- **`class`**: Distinguish between `ocean` and `sea`. Values: `sea`, `ocean`
