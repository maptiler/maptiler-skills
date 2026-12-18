# Source: https://docs.maptiler.com/schema/uk-openzoomstack/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# UK OS Open Zoomstack (`uk-openzoomstack` — vector)

Tileset containing data from Ordnance Survey's OS Open Zoomstack.

## Tileset Metadata

- **Layer Count:** 18

## Layers

### `airports`

Centre point for all major airports including a name.

- Geometry: `Point`

**Fields:**

- **`name`**: Name of airport.

### `boundaries`

National boundary lines between England Scotland and England Wales.

- Geometry: `LineString`

**Fields:**

- **`type`**: Type of boundary line. Values: `National`

### `buildings`

Generalised building footprints at both local and district resolutions.

- Geometry: `Polygon`

**Fields:**

- **`uuid`**:

### `contours`

Contour lines with ten metre intervals and elevation values.

- Geometry: `LineString`

**Fields:**

- **`type`**: Type of contour line. Values: `Index`, `Normal`
- **`value`**: Contour line elevation.

### `etl`

Electricity transmission lines features in the UK openzoomstack map.

- Geometry: `LineString`

### `foreshore`

Polygons depicting parts of the shore or beach areas.

- Geometry: `Polygon`

### `greenspaces`

Polygon features representing accessible places like parks sports facilities.

- Geometry: `Polygon`

**Fields:**

- **`type`**:  Values: `Allotments Or Community Growing Spaces`, `Bowling Green`, `Cemetery`, `Golf Course`, `Other Sports Facility`, `Play Space`, `Playing Field`, `Public Park Or Garden`, `Religious Grounds`, `Tennis Court`

### `names`

Point layer used to render contextual labels on maps.

- Geometry: `Point`

**Fields:**

- **`type`**:  Values: `Country`, `Capital`, `National Park`, `City`, `Town`, `Village`, `Hamlet`, `Small Settlements`, `Suburban Area`, `Woodland`, `Landform`, `Landcover`, `Water`, `Greenspace`, `Sites`, `Motorway Junctions`
- **`name1`**: Contains the accepted or English name.
- **`name1language`**: Let you select which names to display. For example, if you want to show all the Welsh language names then you can use these attributes to filter them out and render them on your map. Values: `eng`
- **`name2`**: Contains the Welsh, Gaelic or English name
- **`name2language`**: Let you select which names to display. For example, if you want to show all the Welsh language names then you can use these attributes to filter them out and render them on your map. Values: `cym`, `gla`

### `national_parks`

Polygons depicting the extent of fifteen UK national parks.

- Geometry: `Polygon`

### `rail`

Lines representing the railway network and broken under bridges.

- Geometry: `LineString`

**Fields:**

- **`type`**: Type of rail. Values: `Multi Track`, `type`, `Single Track`, `Narrow Gauge`, `Tunnel`

### `railwaystations`

Layer containing points for all railway stations with names.

- Geometry: `Point`

**Fields:**

- **`type`**: Type of railway station Values: `Light Rapid Transit Station`, `Light Rapid Transit Station And London`, `Underground Station`, `Light Rapid Transit Station And Railway Station`, `London Underground Station`, `Railway Station`, `Railway Station And London Underground Station`
- **`name`**: Name of railway station

### `roads`

Lines representing the road network for vehicles in map.

- Geometry: `LineString`

**Fields:**

- **`type`**: Type of road. Values: `Motorway`, `Primary`, `A Road`, `B Road`, `roads`, `Guided Busway`, `Minor`, `Local`, `Restricted`, `Tunnels`
- **`name`**: Name of road
- **`number`**: Number of road
- **`level`**: Level of road. Values: `0`, `1`, `2`

### `sea`

Layer depicting the sea area around the Great Britain.

- Geometry: `Geometry`

### `sites`

Polygon features representing the area of specific activity sites.

- Geometry: `Polygon`

**Fields:**

- **`type`**: Type of site. Values: `Air Transport`, `Education`, `Medical Care`, `Road Transport`, `Water Transport`

### `surfacewater`

Polygons representing inland water bodies wide enough for areas.

- Geometry: `Polygon`

### `urban_areas`

Generalised polygons representing built up areas at smaller scales.

- Geometry: `Polygon`

### `waterlines`

Lines representing rivers canals drains and linear water bodies.

- Geometry: `LineString`

**Fields:**

- **`type`**: Type of waterline. Values: `National`, `Regional`, `District`, `Local`, `MHW`, `MLW`

### `woodland`

Polygons representing areas of coniferous nonconiferous and mixed trees.

- Geometry: `Polygon`
