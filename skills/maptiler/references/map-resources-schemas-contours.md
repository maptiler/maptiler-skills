# Source: https://docs.maptiler.com/schema/contours/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Contours (`contours` — vector)

Tileset containing isolines of equal elevation.

## Tileset Metadata

- **Layer Count:** 3

## Layers

### `contour`

Schema definition for contour lines in meters.

- Geometry: `LineString`

**Fields:**

- **`height`**: Elevation in meters (10 m resolution globally, 5 m resolution in specific areas - please see the ``high-res section``https://docs.maptiler.com/schema/contours/
- **`nth_line`**: Specifies the order of a contour line. Convenient for index line marking. Values: `0`, `1`, `2`, `5`, `10`
- **`glacier`**: Marks whether a line intersects a glacier.

### `contour_ft`

Schema definition for contour lines in feet.

- Geometry: `LineString`

**Fields:**

- **`height`**: Elevation in feet.
- **`nth_line`**: Specifies the order of a contour line. Convenient for index line marking. Values: `1`, `2`, `5`, `10`
- **`glacier`**: Marks whether a line intersects a glacier.

### `high-res`

List of areas with high-resolution contour data.

- Geometry: `LineString`
