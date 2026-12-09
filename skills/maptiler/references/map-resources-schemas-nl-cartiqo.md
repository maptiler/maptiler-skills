# Source: https://docs.maptiler.com/schema/nl-cartiqo/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# NL Cartiqo (`nl-cartiqo` — vector)

Tileset containing open source geo data of the Netherlands.

## Tileset Metadata

- **Layer Count:** 12

## Layers

### `agricultural`

Polygons for agricultural areas including pastures and greenhouses.

- Geometry: `Polygon`

**Fields:**

- **`originalID`**:
- **`type`**: The main type of the feature. Values: `agriculture`, `arboriculture`, `pasture`, `greenhouse`, `fallow`
- **`subtype`**:  Values: `agriculture`, `arboriculture`, `pasture`, `greenhouse`, `fallow`

### `boundaries`

Administrative boundary lines for countries, provinces, and municipalities.

- Geometry: `LineString`

**Fields:**

- **`originalID`**:
- **`name`**:
- **`type`**: The main type of the feature. Values: `country`, `province`, `municipality`
- **`subtype`**:  Values: `country`, `province`, `municipality`

### `infrastructure`

Non-road infrastructure areas like parking lots and runways.

- Geometry: `Geometry`

**Fields:**

- **`originalID`**:
- **`name`**:
- **`type`**: The main type of the feature. Values: `parking`, `road`, `railway`, `jetty`, `tunnel`, `bridge`, `runway`, `pavement`
- **`subtype`**:  Values: `parking`, `road`, `railway`, `jetty`, `tunnel`, `bridge`, `runway`, `pavement`

### `labels`

Area names, administrative labels, and address numbers for mapping.

- Geometry: `Geometry`

**Fields:**

- **`originalID`**:
- **`name`**:
- **`type`**:  Values: `place`, `admin`, `water`, `nature`, `adress`, `junction`, `milestone`, `street`
- **`subtype`**:  Values: `place`, `admin`, `water`, `nature`, `address`, `junction`, `milestone`, `street`
- **`hierarchy`**: Place label hierarchy. Based on capitals, population size, category and geometry type. e.g. polygons have a higher hierarchy then points. For a detailed overview see the document [Label_hierarchy.ods](https://github.com/webmapper/cartiqo-documentation/blob/master/Label_hierarchy.ods) Values: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`
- **`rotation`**: Rotation of address numbers in degrees. Only for type == address. Possible values from -90 to 90.

### `natural`

Natural vegetation polygons including forests, grass, and bare soil.

- Geometry: `Polygon`

**Fields:**

- **`originalID`**:
- **`type`**: The main type of the feature. Values: `high`, `low`, `bare`
- **`subtype`**: The subtype of the feature describes the type in even more detail and can be used to make more distinction in the map styling. Values: `high`, `low`, `bare`

### `obstructions`

Lines representing physical obstructions like fences, hedges, and walls.

- Geometry: `LineString`

**Fields:**

- **`originalID`**:
- **`type`**: The main type of the feature.  - `fence` - `hedge` - `railing` - `wall` Values: `fence`, `hedge`, `railing`, `wall`

### `pois`

Points of interest including public buildings, transport, and commerce.

- Geometry: `Point`

**Fields:**

- **`originalID`**:
- **`name`**:
- **`type`**:  Values: `food_drink`, `public_building`, `public_space`, `public_transport`, `commercial`
- **`subtype`**:  Values: `food_drink`, `public_building`, `public_space`, `public_transport`, `commercial`
- **`subsubtype`**: The `subsubtype` of a POI feature is the original description from source data the POI is derived from. (mainly OSM)
- **`hierarchy`**: The label hierarchy or size/importance per POI category. Top10NL data is considered priority. Then Polygon sources and larger areas. Then POINTS Most features must contain a name to be considered in the data. Except for the Parking places. Which are hierarchical ordered according to having a name or not. Parks are also hierarchical ordered to name and area size. See [POIs_decision.ods for](https://github.com/webmapper/cartiqo-documentation/blob/master/POIs_decision.ods) a complete overview of the decisions made. Values: `1`, `2`, `3`, `4`, `5`, `6`, `10`

### `railways`

Lines representing railway infrastructure, including trams and metros.

- Geometry: `LineString`

**Fields:**

- **`originalID`**:
- **`type`**: The main type of the feature. Values: `rail`, `tram`, `metro`, `industrial`, `touristic`, `light_rail`
- **`tunnel`**: If line feature is tunnel or not. Values: `true`, `false`

### `roads`

Lines representing road network infrastructure, including highways and paths.

- Geometry: `LineString`

**Fields:**

- **`originalID`**:
- **`name`**:
- **`type`**: The main type of the feature. Values: `highway`, `motorway`, `main`, `secondary`, `local`, `bike`, `path`, `ferry`
- **`tunnel`**: If line feature is tunnel or not. Values: `true`, `false`
- **`oneway`**:  Values: `-1`, `0`, `1`
- **`road_number`**: Dutch road number classification if available. Like A roads and N road numbers. These roads often contain a name and a number, so this can be used for double labeling.

### `water`

Water area polygons representing oceans, seas, lakes, and rivers.

- Geometry: `Polygon`

**Fields:**

- **`originalID`**:
- **`name`**:
- **`type`**: The main type of the feature. Values: `sea`, `tidal_flat`, `lake`, `water_way`

### `waterline`

Polygons representing urban built-up areas, building blocks, and structures.

- Geometry: `Polygon`

**Fields:**

- **`originalID`**:
- **`name`**:
- **`type`**: The main type of the feature. Values: `area`, `building`, `wall`
- **`subtype`**:  Values: `area`, `building`, `wall`

### `waterline`

Lines representing smaller water streams and ditches in mapping.

- Geometry: `LineString`

**Fields:**

- **`originalID`**:
- **`name`**:
- **`type`**: The type of water line is the width given by the source data. Values: `3m`, `6m`, `12m`, `50m`, `125m`
