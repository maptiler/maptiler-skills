# Source: https://docs.maptiler.com/schema/planet-lite/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Planet Lite (`planet-lite` — vector)

Tileset containing general layers with topographic information for an attribtution free map.

## Tileset Metadata

- **Layer Count:** 14

## Layers

### `aerodrome_label`

Lite schema for aerodrome labels including names and IATA codes.

- Geometry: `Point`

**Fields:**

- **`name`**: Name of the aerodrome.
- **`class`**: Distinguish between more and less important aerodromes. Values: `spaceport`, `regional`, `military`, `national`, `international`
- **`iata`**: 3-character code issued by the IATA.

### `boundary`

Lite schema for administrative boundaries including country and state levels.

- Geometry: `Geometry`

**Fields:**

- **`admin_level`**: Admin_level indicating the level of importance of this boundary. Values: `2`, `4`, `6`
- **`adm0_l`**: State name on the left of the border. For country boundaries only (`admin_level = 2`) from z4.
- **`adm0_r`**: State name on the right of the border. For country boundaries only (`admin_level = 2`) from z4.
- **`disputed`**: Mark with `1` if the border is disputed. Values: `0`, `1`
- **`disputed_name`**: Field containing name of the disputed area. For country boundaries only (`admin_level = 2`).
- **`maritime`**: Mark with 1 if it is a maritime border. Values: `0`, `1`

### `globallandcover`

Lite schema for generalized global landcover polygons and their classes.

- Geometry: `Polygon`

**Fields:**

- **`class`**: An attribute o assign natural colors for globallandcover. Values: `crop`, `grass`, `scrub`, `tree`, `forest`, `snow`

### `landcover`

Lite schema for basic landcover classes like ice and glaciers.

- Geometry: `Polygon`

**Fields:**

- **`class`**: Use the **class** to assign natural colors for **landcover**. Values: `ice`
- **`subclass`**: Use **subclass** to do more precise styling. Values: `glacier`, `ice_shelf`

### `landuse`

Lite schema for human land use areas such as residential.

- Geometry: `Polygon`

**Fields:**

- **`class`**: Use the **class** to assign special colors to areas. Values: `residential`

### `mountain_peak`

Lite schema for natural mountain peaks and their elevation attributes.

- Geometry: `Geometry`

**Fields:**

- **`name`**: Name of the peak.
- **`class`**:  Values: `mountain`
- **`ele`**: Elevation (`ele`) in meters.
- **`ele_ft`**: Elevation (`ele`) in feets.
- **`customary_ft`**: Value 1 for peaks in location where feet is used as customary unit (USA). Values: `1`
- **`rank`**: Rank of the peak within one tile (starting at 1 that is the most important peak).

### `park`

Lite schema for national parks and protected areas in US.

- Geometry: `Geometry`

**Fields:**

- **`class`**:  Values: `national_park`, `nature_reserve`, `protected_area`
- **`name`**: Name of the park (point features only).
- **`rank`**: Rank of the park within one tile, starting at 1 that is the most important park (point features only).

### `place`

Lite schema for places including continents, countries, states, and cities.

- Geometry: `Geometry`

**Fields:**

- **`id`**: ID of the place name. When available, the ID is Wikidata ID, then GeoNames, or generic.
- **`name`**: The name of the unit.
- **`capital`**: The **capital** field marks the place is a capital of. Values: `2`, `4`
- **`class`**: Distinguish between continents, countries, states and places like settlements or smaller entities. Use **class** to separately style the different places and build a text hierarchy according to their importance. Values: `continent`, `country`, `state`, `province`, `city`
- **`iso_a2`**: Two-letter country code ISO alpha-2.
- **`rank`**: Countries, states and the most important cities all have a **rank** to boost their importance on the map.

### `poi`

Lite schema for points of interest including ports and capes.

- Geometry: `Point`

**Fields:**

- **`name`**: The name value of the POI.
- **`class`**:  Values: `harbor`, `natural`
- **`rank`**: Values of importance.

### `transportation`

Lite schema for primary transportation networks like roads and railways.

- Geometry: `Geometry`

**Fields:**

- **`class`**: Distinguish between more and less important roads or railways and roads under construction. Values: `ferry`, `motorway`, `primary`, `secondary`, `tertiary`, `minor`, `track`, `motorway_construction`, `rail`
- **`network`**: See more info about [`us-*`](https://wiki.openstreetmap.org/wiki/Road_signs_in_the_United_States), [`ca-transcanada`](https://en.wikipedia.org/wiki/Trans-Canada_Highway), or ``gb-*``https://wiki.openstreetmap.org/wiki/United_Kingdom_Tagging_Guidelines Values: `ca-transcanada`, `gb-motorway`, `gb-trunk`, `us-highway`, `us-interstate`, `us-state`

### `transportation_name`

This is the layer for labelling the highways. Only highways that are named `name=*` and are long enough
to place text upon appear. The roads are stitched together if they contain the same name
to have better label placement than having many small linestrings.
For motorways you should use the `ref` field to label them while for other roads you should use `name`.

- Geometry: `LineString`

**Fields:**

- **`name`**: The name of the highway or road.
- **`ref`**: Name value of the motorway or its network.
- **`ref_length`**: Length of the `ref` field. Useful for having a shield icon as background for labeling motorways.
- **`network`**: See more info about [`us-*`](https://wiki.openstreetmap.org/wiki/Road_signs_in_the_United_States), [`ca-transcanada`](https://en.wikipedia.org/wiki/Trans-Canada_Highway), or ``gb-*``https://wiki.openstreetmap.org/wiki/United_Kingdom_Tagging_Guidelines Values: `ca-transcanada`, `gb-motorway`, `gb-trunk`, `us-highway`, `us-interstate`, `us-state`, `road`
- **`class`**: Distinguish between more and less important roads and roads under construction. Values: `motorway`, `primary`, `secondary`, `tertiary`, `minor`, `track`, `motorway_construction`, `rail`, `ferry`
- **`route_1`**: 1st route concurrency.
- **`route_2`**: 2nd route concurrency.
- **`route_3`**: 3rd route concurrency.
- **`route_4`**: 4th route concurrency. Values: `E442`, `E70`, `E761`, `E85`

### `water`

Water polygons representing oceans and lakes.

- Geometry: `Polygon`

**Fields:**

- **`id`**: ID of the lake. When available, the ID is Wikidata ID (e.g. Lake Geneva - Q6403)
- **`class`**: All water polygons. Values: `ocean`, `lake`

### `water_name`

Labelling of water bodies. See possible values in class.

- Geometry: `Geometry`

**Fields:**

- **`name`**: Name of the water body.
- **`class`**: Distinguish between `lake`, `ocean`, `sea` and others . Values: `lake`, `bay`, `channel`, `fjord`, `gulf`, `inlet`, `lagoon`, `ocean`, `reef`, `river`, `sea`, `sound`, `strait`

### `waterway`

Waterways.

- Geometry: `LineString`

**Fields:**

- **`name`**: Name of the waterway.
- **`class`**:  Values: `canal`, `river`
- **`intermittent`**: Mark with `1` if it is an intermittent waterway. Values: `0`, `1`
