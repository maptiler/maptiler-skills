# Source: https://docs.maptiler.com/schema/landform/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Landform (`landform` — vector)

A global vector tileset representing prominent topographic features.

## Tileset Metadata

- **Layer Count:** 11

## Layers

### `cliff`

Lines representing vertical or near-vertical natural drop in terrain topography.

- Geometry: `LineString` · Zoom: `13-14` · Unique ID: `True`

### `cliff_area`

Polygons representing vertical or near-vertical natural drop in terrain topography.

- Geometry: `Polygon` · Zoom: `9-14` · Unique ID: `False`

### `cliff_label`

Lines with names representing vertical or near-vertical natural drop in terrain topography.

- Geometry: `Point` · Zoom: `13-14` · Unique ID: `True`

### `mountain_range_centroid`

Layer containing point labels for named mountain ranges.

- Geometry: `Point` · Zoom: `0-14` · Unique ID: `True`

**Fields:**

- **`name`**: Primary (local or official) name of the mountain range. Values: `Alps`, `Himalayas`, `Rocky Mountains`
- **`name:{code}`**: Localized name of the mountain range in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the mountain range. Continental mountain range and more known mountain ranges have lower rank. Values: `10`, `20`, `30`

### `mountain_range_label`

Layer containing labels representing the mountain ranges.

- Geometry: `Point` · Zoom: `0-14` · Unique ID: `True`

**Fields:**

- **`name`**: Primary (local or official) name of the mountain range. Values: `Alps`, `Himalayas`, `Rocky Mountains`
- **`name:{code}`**: Localized name of the mountain range in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the mountain range. Continental mountain range and more known mountain ranges have lower rank. Values: `10`, `20`, `30`

### `peak`

Layer containing points representing the tops (summits) of hills or mountain.

- Geometry: `Point` · Zoom: `7-14` · Unique ID: `True`

**Fields:**

- **`customary_units`**: Indicates the customary unit used to display a peak elevation in its country. Values: `ft`, `m`
- **`ele`**: Elevation in meters. Values: `-1090`, `8849`
- **`ele_ft`**: Elevation in feet. Values: `-3576`, `29032`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the peak. Values: `Matterhorn`, `Mount Saint Elias`, `Zugspitze`
- **`name:{code}`**: Localized name of the peak in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the peak. Higher peaks and peaks with name have lower rank. Values: `1`, `231`
- **`worldview`**: Defines the geopolitical perspective from which a feature is represented. More geopolitical world views are listed in `Worldviews` Values: `worldview:ch=recognized -> name=Denali`, `worldview:us=recognized -> name=Mount McKinley`, `recognized`, `unrecognized`

### `ridge`

Lines representing a hill or mountain landform with a continuous elevated crest.

- Geometry: `LineString` · Zoom: `13-14` · Unique ID: `True`

**Fields:**

- **`class`**: Distinguishes between a `ridge` and an `arête`. The term `arête` refers specifically to a sharp, narrow, rocky ridge. Values: `arete`, `ridge`

### `ridge_label`

Lines with names representing a hill or mountain landform with a continuous elevated crest.

- Geometry: `Point` · Zoom: `13-14` · Unique ID: `True`

**Fields:**

- **`class`**: Distinguishes between a `ridge` and an `arête`. The term `arête` refers specifically to a sharp, narrow, rocky ridge. Values: `arete`, `ridge`
- **`name`**: Primary (local or official) name of the ridge or arête. Values: `Filo Noroeste`, `Kozí chrbát`, `Tschingelgrat`
- **`name:{code}`**: Localized name of the ridge or arête in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `saddle`

Points representing the lowest point along a ridge or between two mountain tops.

- Geometry: `Point` · Zoom: `7-14` · Unique ID: `True`

**Fields:**

- **`class`**: Distinguishes between a `mountain_pass`, which is the highest point of a road, railway, or path crossing a mountain crest, and a `saddle`, which refers to a topographic depression between two peaks. Values: `mountain_pass`, `saddle`
- **`customary_units`**: Indicates the customary unit used to display a saddle elevation in its country. Values: `ft`, `m`
- **`ele`**: Elevation in meters. Values: `-670`, `7907`
- **`ele_ft`**: Elevation in feet. Values: `-2198`, `25942`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the mountain pass or saddle. Values: `Col du Grand Saint-Bernard`, `Newfound Gap`, `Thorong La`
- **`name:{code}`**: Localized name of the mountain pass or saddle in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the saddle. Higher saddles and saddles with name have lower rank. Values: `1`, `70`

### `valley_label`

Layer containing labels representing the vallyes.

- Geometry: `Point` · Zoom: `7-14` · Unique ID: `True`

**Fields:**

- **`name`**: Primary (local or official) name of the valley. Values: `Altmühltal`, `Bald Eagle Valley`, `Reppischtal`
- **`name:{code}`**: Localized name of the valley in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `volcano`

Points representing tops (summits) of a volcano.

- Geometry: `Point` · Zoom: `7-14` · Unique ID: `True`

**Fields:**

- **`customary_units`**: Indicates the customary unit used to display a volcano elevation in its country. Values: `ft`, `m`
- **`ele`**: Elevation in meters. Values: `-3800`, `6891`
- **`ele_ft`**: Elevation in feet. Values: `-12467`, `22608`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the volcano. Values: `Etna`, `Mount Saint Helens`, `富士山`
- **`name:{code}`**: Localized name of the volcano in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the volcano. Higher volcanoes and volcanoes with name have lower rank. Values: `1`, `19`
- **`status`**: Status of the volcano. Values: `active`, `dormant`, `extinct`, `inactive`, `unknown`
- **`submarine`**: Indicates whether the volcano is located underwater. Values: `False`, `True`
