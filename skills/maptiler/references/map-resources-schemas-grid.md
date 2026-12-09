# Source: https://docs.maptiler.com/schema/grid/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Grid (`grid` — vector)

Tileset contains graticule (parallels and meridians) and timezone layers

## Tileset Metadata

- **Layer Count:** 7

## Layers

### `dateline`

Schema definition for the International Date Line boundary.

- Geometry: `LineString` · Zoom: `0-14` · Unique ID: `True`

**Fields:**

- **`name`**: Name of the dateline.  Value: - `International Date Line` Values: `International Date Line`
- **`name:{code}`**: Localized name of the International Date Line in a specific language.  `{code}` represents `ISO 639 language code`

### `grid_wgs_84`

Schema definition for geographic grid lines and major circles.

- Geometry: `LineString` · Zoom: `0-14` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category to distinguish between meridians and parallels. Values: `meridian`, `parallel`
- **`degree`**: Value of latitude (for parallels) or longitude (for meridians).  Min/max Values: `-180`, `180`
- **`latitude`**: Classification category to distinguish between northern and southern hemisphere. Values: `North`, `South`
- **`longitude`**: Classification category to distinguish between western and eastern hemisphere. Values: `West`, `East`
- **`name`**: Name of major circles of latitudes or prime meridians. Values: `Antarctic Circle`, `Arctic Circle`, `Athens`, `Bern`, `Bogota`, `Brussels`, `Copenhagen`, `Equator`, `Ferro`, `Greenwich`, `Jakarta`, `Lisbon`, `Madrid`, `Oslo`, `Paris`, `Rome`, `Stockholm`, `Tropic of Cancer`, `Tropic of Capricorn`
- **`name:{code}`**: Localized name of the major circles of latitudes or prime meridians in a specific language.  `{code}` represents `ISO 639 language code`
- **`nth_line`**: Specifies the order of a geographic line. Values: `1`, `5`, `15`, `30`

### `timezone`

Schema definition for timezone boundaries based on IANA database.

- Geometry: `Geometry` · Zoom: `0-14` · Unique ID: `True`

### `timezone_label`

Schema definition for labeling timezone zones on a map.

- Geometry: `Point` · Zoom: `0-14` · Unique ID: `True`

### `utc_offset_zone_dst`

Schema definition for UTC timezone daylight saving time polygons.

- Geometry: `Polygon` · Zoom: `0-14` · Unique ID: `True`

### `utc_offset_zone_label`

Schema definition for UTC timezone standard time offset labels.

- Geometry: `Point` · Zoom: `0-14` · Unique ID: `True`

### `utc_offset_zone_sdt`

Schema definition for UTC timezone standard time polygons.

- Geometry: `Polygon` · Zoom: `0-14` · Unique ID: `True`
