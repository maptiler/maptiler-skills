# Source: https://docs.maptiler.com/schema/countries/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Countries (`countries` — vector)

Tileset containing boundaries and administrative units of world.

## Tileset Metadata

- **Layer Count:** 2

## Layers

### `administrative`

Schema definition for global administrative division data.

- Geometry: `Polygon` · Zoom: `0-11`

**Fields:**

- **`gid`**: Unique ID for every administrative unit.
- **`level`**: Hiearchy of administrative level (0 - country; 1 - state, kraj, federal state; 2 - county, ORP; 3 - municipalities; 4 - minor civil divisions).
- **`iso_a2`**: ISO A2 code of the country.
- **`code`**: Locally recognized code of the administrative unit.
- **`name`**: Primary (local or official) name of the administrative unit.
- **`name:{code}`**: Localized name of the administrative unit in a specific language.  `{code}` represents `ISO 639 language code`
- **`wikidata`**: Wikidata ID of the administrative unit.
- **`area`**: Area of the administrative unit (square kilometer).
- **`continent`**: The name of the continent in which the country is located.
- **`level_0`**: ISO A2 code of the country.
- **`level_1`**: The name of the 1st hierarchy division of the administrative unit.
- **`level_2`**: The name of the 2st hierarchy division of the administrative unit.
- **`level_3`**: The name of the 3st hierarchy division of the administrative unit.

### `postal`

Schema definition for administrative divisions at zip code level.

- Geometry: `Polygon` · Zoom: `6-11`

**Fields:**

- **`gid`**: Unique ID for every administrative unit.
- **`level`**: Hiearchy of administrative level (0 - grouped zip code; 1 - detailed zip codes).
- **`iso_a2`**: ISO A2 code of the country.
- **`code`**: Locally recognized code of the administrative unit.
- **`name`**: Name of the administrative unit.
- **`area`**: Area of the administrative unit (square kilometer).
- **`level_0`**: ISO A2 code of the country.
- **`level_1`**: The name of the 1st hierarchy division of the administrative unit.
- **`level_2`**: The name of the 2st hierarchy division of the administrative unit.
