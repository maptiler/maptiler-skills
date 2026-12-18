# Source: https://docs.maptiler.com/schema/buildings/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Buildings (`buildings` — vector)

Tileset providing an additional building-related layers with enhanced details, including building entrances, names, and classification attributes.

> **Notice:** Notice: Both MapTiler Planet v4 and the MapTiler Buildings tileset use 'height' and 'height_min' for 3D building elevations (migrated from legacy OpenMapTiles 'render_height' and 'render_min_height'). The specialized Buildings tileset additionally provides 'facade_color', 'roof_color', 'roof_shape', and interactive unique IDs.

## Tileset Metadata

- **Layer Count:** 3

## Layers

### `building`

Building polygons and footprints layer attributes.

- Geometry: `Polygon` · Zoom: `12-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`class & subclass`**: Classification categories. Corresponds to `class & subclass` in the [building_label]( Values: `agricultural`, `barn`, `cowshed`, `farm`, `farm_auxiliary`, `glasshouse`, `greenhouse`, `silo`, `stable`, `sty`, `civic`, `fire_station`, `government`, `public`, `commercial`, `hotel`, `kiosk`, `office`, `retail`, `supermarket`, `warehouse`, `college`, `kindergarten`, `school`, `university`, `grandstand`, `pavilion`, `sports_centre`, `sports_hall`, `stadium` *(+57 more)*
- **`facade_color`**: Hexadecimal color code representing the building façade. Values: `#778899`, `#947A58`, `#FF0000`
- **`group_id`**: ID of a parent building, present only for parts of buildings
- **`height`**: Approximate height (in meters), derived from building levels or height attributes (or building part). Values: `1`, `850`
- **`height_min`**: Approximate base height (in meters), derived from minimum levels or minimum height attributes of the building or its parts. Values: `0`, `583`
- **`roof_color`**: Hexadecimal color code of building roof. Values: `#008000`, `#778899`, `#8B4513`
- **`roof_shape`**: Shape of the roof. Values: `dome`, `flat`, `gabled`, `gambrel`, `half_hipped`, `hipped`, `mansard`, `onion`, `pyramidal`, `round`, `saltbox`, `sawtooth`, `skillion`, `spherical`
- **`underground`**: Indicates whether the building is underground. Values: `True`

### `building_entrance`

Points of building entrances layer attributes.

- Geometry: `Point` · Zoom: `15-15` · Block: `builtup` · Unique ID: `False`

### `building_label`

Point labels for named buildings layer attributes.

- Geometry: `Point` · Zoom: `15-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`class & subclass`**: Classification categories. Corresponds to `class & subclass` in the [building]( Values: `agricultural`, `barn`, `cowshed`, `farm`, `farm_auxiliary`, `glasshouse`, `greenhouse`, `silo`, `stable`, `sty`, `civic`, `fire_station`, `government`, `public`, `commercial`, `hotel`, `kiosk`, `office`, `retail`, `supermarket`, `warehouse`, `college`, `kindergarten`, `school`, `university`, `grandstand`, `pavilion`, `sports_centre`, `sports_hall`, `stadium` *(+57 more)*
- **`name`**: Primary (local or official) name of the building. Values: `Casa Milà`, `Empire State Building`, `برج خليف`
- **`name:{code}`**: Localized name of the building in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the building. Lower values indicate greater importance. Values: `1`, `6893`
