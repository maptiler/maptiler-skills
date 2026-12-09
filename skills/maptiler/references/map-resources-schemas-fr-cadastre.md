# Source: https://docs.maptiler.com/schema/fr-cadastre/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# France Cadastre (`fr-cadastre` — vector)

Tileset containing cadastral layers, parcel information, buildings, etc.

## Tileset Metadata

- **Layer Count:** 3

## Layers

### `batiments`

Schema definition for French cadastre building polygons.

- Geometry: `Polygon`

**Fields:**

- **`commune`**: Commune code.
- **`created`**: Date of data creation.
- **`nom`**: Name of the building.
- **`type`**: Type of the building. `01` for `bâtiment dur` , `02` for `bâtiment léger`. Values: `01`, `02`
- **`updated`**: Date of data update.

### `parcelles`

Schema definition for French cadastre parcel areas.

- Geometry: `Geometry`

**Fields:**

- **`id`**: Parcel ID defined by the responsible party.
- **`numero`**: A parcel name is often just a number defined by the responsible party.
- **`arpente`**: Marks whether the parcel has been surveyed. Values: `false`, `true`
- **`commune`**: Commune code.
- **`created`**: Date of data creation.
- **`prefixe`**: Prefix
- **`section`**: Section ID.
- **`updated`**: Date of data update.
- **`contenance`**: Parcel area.

### `sections`

Schema definition for French cadastre map sections.

- Geometry: `Geometry`

**Fields:**

- **`id`**: Section ID defined by the responsible party.
- **`code`**: Code.
- **`commune`**: Commune code.
- **`created`**: Date of data creation.
- **`prefixe`**: Prefix code.
- **`updated`**: Date of data update.
