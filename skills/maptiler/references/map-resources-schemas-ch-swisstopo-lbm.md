# Source: https://docs.maptiler.com/schema/ch-swisstopo-lbm/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# CH Swisstopo LeichteBasiskarte (`ch-swisstopo-lbm` — vector)

Tileset showcasing all SwissTopo layers.

## Tileset Metadata

- **Layer Count:** 20

## Layers

### `aerodrome_label`

Schema detailing aerodrome labels and their various properties.

- Geometry: `Point`

**Fields:**

- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name
- **`class`**: Distinguish between more and less important aerodromes. Values: `international`, `helipad`, `regional`, `other`
- **`ele`**: elevation in meters, measured in reference system LV95, srid 2056.
- **`ele_ft`**: elevation in feet, measured in reference system LV95, srid 2056.
- **`iata`**: iata-code
- **`icao`**: icao-code

### `aeroway`

Schema describing polygons used for aerial operations and aeroways.

- Geometry: `Polygon`

**Fields:**

- **`class`**: polygon of surfaces used for aerial operations Values: `runway`, `runway_grass`

### `area_name`

Schema defining points and lines for labeling map areas.

- Geometry: `LineString`

**Fields:**

- **`class`**: area names Values: `place`
- **`subclass`**: different classes of areas Values: `massif`, `glacier`
- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name

### `boundary`

Schema covering administrative boundaries and their properties.

- Geometry: `Geometry`

**Fields:**

- **`admin_level`**: ``admin_level``https://wiki.openstreetmap.org/wiki/Tag:boundary%3Dadministrative
- **`adm4_l`**: the name of the administrative unit with admin_level = 4 to the left side of the boundary (canton name) or if it is an enclave (foreign territory) the name of the country. can be used to label boundaries.
- **`adm4_r`**: the name of the administrative unit with admin_level = 4 to the right side of the boundary (canton name) or if it is an enclave (foreign territory) the name of the country. can be used to label boundaries.
- **`disputed`**: wether the boundary is disputed or not
- **`maritime`**: wether the boundary is in the sea or not

### `building`

Schema specifying buildings and their rendering heights.

- Geometry: `Polygon`

**Fields:**

- **`render_height`**: the average height of a building
- **`render_min_height`**: the height of the bottom of the building

### `building_ln`

Schema definition for the LBM building line layer.

- Geometry: `LineString`

**Fields:**

- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name
- **`class`**: Distinguish between classes of geometries. Values: `horse_racing`, `ski_jump`, `toboggan`, `track`, `weir`

### `construct`

Schema definition for manmade structures in LBM layer.

- Geometry: `Geometry`

**Fields:**

- **`class`**: use class to differentiate between different manmade structures. Values: `dam`, `lock`, `platform`

### `contour_line`

Schema definition for contour lines in LBM layer.

- Geometry: `LineString`

**Fields:**

- **`class`**: use class attribute to assign differnt colors for contour_lines. Values: `land`, `ice`, `scree`, `water`
- **`ele`**: elevation in meters, measured in reference system LV95, srid 2056.
- **`ele_ft`**: elevation in feet, measured in reference system LV95, srid 2056.

### `landcover`

Schema definition for physical landcover surface in LBM.

- Geometry: `Polygon`

**Fields:**

- **`class`**: Use the **class** to assign natural colors for **landcover**. Values: `farmland`, `ice`, `wood`, `rock`, `grass`, `wetland`
- **`subclass`**: Use **subclass** to do more precise styling. Values: `allotments`, `forest`, `loose_forest`, `glacier`, `golf_course`, `orchard`, `park`, `plant_nursery`, `scrub`, `swamp`, `vineyard`, `woody_plant`

### `landuse`

Schema definition for human landuse areas in LBM.

- Geometry: `Polygon`

**Fields:**

- **`class`**: Use the **class** to assign special colors to areas. Values: `cemetery`, `landfill`, `parking`, `pitch`, `quarry`

### `mountain_peak`

Schema definition for topographical mountain peaks in LBM.

- Geometry: `Geometry`

**Fields:**

- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name
- **`class`**: Use the **class** to differentiate between different topographic landmarks. Values: `alpine_peak`, `main_peak`, `peak`, `main_hill`, `hill`, `rocky_knoll`, `mountain_pass`, `saddle`
- **`ele`**: elevation in meters, measured in reference system LV95, srid 2056.
- **`ele_ft`**: elevation in feet, measured in reference system LV95, srid 2056.
- **`rank`**: values of 1-5 according to relevance of a peak with more important peaks having lower rank values. can be used to adapt styling and filter mountain_peaks with lower values.

### `park`

Schema definition for national parks and protected areas.

- Geometry: `Geometry`

**Fields:**

- **`class`**: Use the **class** to differentiate between different parks. Values: `national_park`
- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name

### `place`

Schema definition for labelled places in LBM layer.

- Geometry: `Geometry`

**Fields:**

- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name
- **`capital`**: The **capital** field marks the ``admin_level``https://wiki.openstreetmap.org/wiki/Tag:boundary%3Dadministrative Values: `2`, `4`
- **`class`**: distinguish between different size and importance of labelled places. Values: `country`, `city`, `town`, `village`, `hamlet`, `isolated_dwelling`, `neighbourhood`, `suburb`, `island`
- **`iso_a2`**: Two-letter country code [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2).
- **`code`**: Two-letter canton code.
- **`population`**: Approximate number of inhabitants. Can be used to prioritize labelling. Data is not validated and may not be used for analysis!
- **`rank`**: Use **rank** to boost importance of places on the map. Important places have lowar ranks than less important ones. The **rank** field for counries IS `1`.  The **rank** field for cities ranges from `3` to `4`. places gruadually rank higher serially based on the local importance of the place with higher ranks being less important. You can use the **rank** to limit density of labels or improve the text hierarchy.

### `poi`

Schema definition for points of interest in LBM.

- Geometry: `Point`

**Fields:**

- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name
- **`class`**: More general classes of POIs. If there is no more general `class` for the `subclass` this field will contain the same value as `subclass`. Values: `aerialway`, `allotments`, `attraction`, `boundary_stone`, `building`, `bus`, `campsite`, `castle`, `cave`, `cemetery`, `college`, `dam`, `doline`, `elevator`, `ferry_terminal`, `fuel`, `funicular`, `golf`, `hospital`, `lock`, `lodging`, `military`, `monastery`, `monument`, `motorway`, `park`, `pitch`, `place_of_worship`, `power`, `prison` *(+15 more)*
- **`subclass`**: More refined description. Values: `aerialway_station`, `allotments`, `alpine_hut`, `antenna_area`, `attraction`, `boundary_stone`, `building`, `bus_stop`, `cable_car_station`, `camp_site`, `caravan_site`, `car_ferry`, `castle`, `cave`, `cemetery`, `chair_lift_station`, `christian`, `church_tower`, `college`, `communications_tower`, `dam`, `driving_centre`, `elevator`, `entry_exit`, `exit`, `fairground`, `ferry`, `ferry_terminal`, `funicular_stop`, `golf_course` *(+40 more)*
- **`direction`**: can be used to orientate direction for waterfalls

### `spot_elevation`

Schema definition for spot elevation points in LBM.

- Geometry: `Point`

**Fields:**

- **`class`**: class can be used to allow different styling of elevation points. Values: `spot_elevation`, `terrain_spot_elevation`, `lake_elevation`, `sinkhole`, `sinkhole_rock`, `sinkhole_scree`, `sinkhole_ice`, `sinkhole_water`, `doline`
- **`ele`**: elevation in meters, measured in reference system LV95, srid 2056.
- **`ele_ft`**: elevation in feet, measured in reference system LV95, srid 2056.
- **`lake_depth`**: the maximum depth of the lake in meters.
- **`lake_depth_ft`**: the maximum depth of the lake in feet.

### `transportation`

Schema definition for roads, railways, and aerialways.

- Geometry: `Geometry`

**Fields:**

- **`class`**: Distinguish between more and less important roads, railways, shipways and aerialways. Values: `motorway`, `trunk`, `primary`, `secondary`, `tertiary`, `minor`, `path`, `footway`, `service`, `track`, `trail`, `transit`, `rail`, `via_ferrata`, `ferry`, `car_ferry`, `cable_car`, `gondola`, `chair_lift`
- **`subclass`**: Distinguish more specific qualities. Values: `avalanche_protector`, `avalanche_protector_bridge`, `covered_bridge`, `steps`, `tram`, `subway`, `funicular`, `rail`, `rack_rail`, `narrow_gauge`
- **`brunnel`**: Mark whether it is a bridge or tunnel or ford. Values: `bridge`, `tunnel`, `ford`
- **`ramp`**: Mark with `1` whether way is a ramp (link or steps) or not with `0`. Values: `0`, `1`
- **`oneway`**: Trafficways that are not oneway are marked with `0`, oneway trafficways are marked with `1` and duplicate road tunnel oneways may be marked with `2` for filtering at lower zoomlevels. Values: `0`, `1`, `2`
- **`layer`**: Used to describe vertical relationships between crossing or overlapping features. Values: `-5`, `-4`, `-3`, `-2`, `-1`, `1`, `2`, `3`, `4`, `5`
- **`surface`**: Used to describe the surface type of roads. Values: `paved`, `unpaved`
- **`sac_scale`**: Different kinds of hiking trails. Values: `mountain_hiking`, `hiking`, `alpine_hiking`
- **`service`**: Mark railways that are dead-ends. Values: `siding`
- **`is_route`**: Mark roads that are important routes (values 5-10) or main railways (value 99). Values: `5`, `6`, `7`, `8`, `10`, `99`

### `transportation_name`

Schema definition for labeling transportation features in LBM.

- Geometry: `Geometry`

**Fields:**

- **`class`**: Distinguish between more and less important roads or railways and roads. Values: `motorway`, `trunk`, `primary`, `secondary`, `tertiary`, `minor`, `path`, `service`, `track`, `trail`, `transit`, `rail`, `via_ferrata`, `ferry`, `car_ferry`, `cable_car`, `gondola`, `chair_lift`
- **`subclass`**: Distinguish more specific qualities. Values: `avalanche_protector_bridge`, `covered_bridge`, `steps`, `tram`, `subway`, `funicular`, `rail`, `rack_rail`, `narrow_gauge`
- **`brunnel`**: Mark whether it is a bridge or tunnel or ford. Values: `bridge`, `tunnel`, `ford`
- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name
- **`ref`**: Route number.
- **`ref_length`**: Length of ref field.
- **`layer`**: Used to describe vertical relationships between crossing or overlapping features. Values: `-5`, `-4`, `-3`, `-2`, `-1`, `1`, `2`, `3`, `4`, `5`
- **`is_route`**: Mark roads that are important routes (values 5-10) or main railways (value 99). Values: `5`, `6`, `7`, `8`, `10`, `99`

### `water`

Schema definition for water bodies and artificial pools.

- Geometry: `Polygon`

**Fields:**

- **`class`**: Water bodies are classified as `lake`, `river` or `pool`. Values: `lake`, `river`, `pool`

### `water_name`

Schema definition for points to label waterbodies.

- Geometry: `Point`

**Fields:**

- **`class`**: used to distinguish entire or parts of waterbodies. Values: `lake`
- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name
- **`direction`**: direction of the lake to rotate label.
- **`size`**: values 1 to 10, can be used for label size.

### `waterway`

Schema definition for linear waterways and water outlines.

- Geometry: `LineString`

**Fields:**

- **`name`**: common name
- **`name:latin`**: common name, latin alphabet
- **`name:de`**: german name, if unavailable uses default name
- **`name:fr`**: french name, if unavailable uses default name
- **`name:it`**: italien name, if unavailable uses default name
- **`name:rm`**: romansh name, if unavailable uses default name
- **`class`**: stream/river are classified by [Strahler-order](https://en.wikipedia.org/wiki/Strahler_number). Upstream rivers are classified as streams,  once they reach a certain Strahler number or if they intersect with a waterbody (polygon), they are classified as rivers. Values: `stream`, `river`, `pressurised`, `drain`
- **`intermittent`**: Mark with `1` if it is an [intermittent](https://wiki.openstreetmap.org/wiki/Key:intermittent) waterway. Values: `0`, `1`
- **`width`**: used to symbolize downstream rivers wider than upstream.
