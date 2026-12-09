# Source: https://docs.maptiler.com/schema/cadastre/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Cadastre (`cadastre` — vector)

Tileset containing cadastral layers, parcel information, buildings, etc.

## Tileset Metadata

- **Layer Count:** 7

## Layers

### `address`

Building access name or number layer attributes.

- Geometry: `Geometry`

**Fields:**

- **`id`**: Building ID defined by the responsible party.
- **`name`**: Housenumber.
- **`address`**: Address of the building if it's provided.
- **`source`**: Source of data from the responsible party.

### `building`

Building polygon on the parcel layer attributes.

- Geometry: `Polygon`

**Fields:**

- **`id`**: Building ID defined by the responsible party.
- **`area`**: The indicative area of the polygon is in square meters. If it is not specified in the source data then it is computed in the original projection.
- **`type`**: Usage of the parcel that is specified by the provider.
- **`type_code`**: Code of the type defined by the responsible party.
- **`source`**: Source of data from the responsible party.
- **`created`**: Date of data creation.
- **`updated`**: Date of data update.

### `landuse`

Landuse and human usage layer attributes.

- Geometry: `Polygon`

**Fields:**

- **`id`**: ID defined by the responsible party.
- **`type`**: Usage of the area that is specified by the provider. In English. Values: `building`, `street`, `pavement`, `trafic_island`, `train`, `aerodrome`, `water`, `other_building`, `field`, `vines`, `intensive_culture`, `garden`, `large_fen`, `other_land`, `water_standing`, `water_flowing`, `water_reed_belt`, `forest`, `pasture_dense`, `pasture_open`, `other_pasture`, `rock`, `glacier`, `sand`, `landfill`, `other_barren_land`, `wall`, `underground_building`, `other_part_of_the_building`, `culverted_public_water_course` *(+42 more)*
- **`type_code`**: Code of the type defined by the responsible party. Values: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`, `26`, `27`, `28`, `29` *(+28 more)*
- **`source`**: Source of data from the responsible party.
- **`created`**: Date of data creation.
- **`updated`**: Date of data update.

### `parcel`

Cadastral map parcel areas and owners attributes.

- Geometry: `Polygon`

**Fields:**

- **`id`**: Parcel ID defined by the responsible party.
- **`number`**: A parcel name is often just a number defined by the responsible party.
- **`area`**: Indicative area of the polygon in square meters. If it is not specified in source data than it is computed in the original projection.
- **`landuse`**: Usage of the parcel that is specified by the provider (e.g. in Austria, Czechia).
- **`source`**: Source of data from the responsible party.
- **`created`**: Date of data creation.
- **`updated`**: Date of data update.
- **`zone`**: Referal of the area in the zone layer.

### `parcel_name`

Parcel name or number layer attributes.

- Geometry: `Geometry`

**Fields:**

- **`number`**: A parcel name is often just a number defined by the responsible party.
- **`rank`**: The difference in parcel name number meaning. Values: `1 - Parcel number`, `2 - Permanent right`, `3 - Building (object) parcel number`, `4 - Name of the building`

### `survey_point`

Fixed and border survey points layer attributes.

- Geometry: `Point`

**Fields:**

- **`number`**: A point number (name) is often just a number defined by the responsible party.
- **`category`**: Category of fix points. LFP1 - Points of the National Survey LV95 LFP2 - Points of the cantonal triangulation LFP3 - Points of the parcel survey HFP1 - Points of the national levelling LN02 HFP2 - Points of the cantonal levelling HFP3 - Points of communal levelling border - Border points indicate the course of borders and boundaries. Values: `LFP1`, `LFP2`, `LFP3`, `HFP1`, `HFP2`, `HFP3`, `border`
- **`mark`**: Type of physical object.
- **`height`**: Height of the point in meters and defined by the responsible party.
- **`coord1`**: Coordinate the point in the local reference system and defined by the responsible party.
- **`coord2`**: Coordinate the point in the local reference system and defined by the responsible party.
- **`updated`**: Date of data update.
- **`created`**: Date of data creation.
- **`source`**: Source of data from the responsible party.

### `zone`

Cadastral territory zones layer attributes.

- Geometry: `Polygon`

**Fields:**

- **`code`**: Is defined by the responsible party.
- **`level`**: The hierarchy level number of cadaster units in the country.
- **`level_name`**: The local name of the level is defined and used by the responsible party.
- **`source`**: Source of data from the responsible party.
- **`area`**: The indicative area of the polygon is in square meters. If it is not specified in the source data then it is computed in the original projection.
