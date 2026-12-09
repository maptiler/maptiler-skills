# Source: https://docs.maptiler.com/schema/outdoor/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Outdoor (`outdoor` — vector)

Tileset containing general layers to maps for outdoor life.

## Tileset Metadata

- **Layer Count:** 3

## Layers

### `outdoor_poi`

Point features for outdoor tourism, campsites, and recreational amenities.

- Geometry: `Point`

**Fields:**

- **`name`**: The OSM [`name`](https://wiki.openstreetmap.org/wiki/Key:name) value of the POI.
- **`class`**: Selected values of the [`information`](https://wiki.openstreetmap.org/wiki/Key:information), [`tower:type`](https://wiki.openstreetmap.org/wiki/Key:tower:type), [`shelter_type`](https://wiki.openstreetmap.org/wiki/Key:shelter_type), [`tourism`](https://wiki.openstreetmap.org/wiki/Key:tourism), [`amenity`](https://wiki.openstreetmap.org/wiki/Key:amenity), [`leisure`](https://wiki.openstreetmap.org/wiki/Key:leisure), [`fireplace`](https://wiki.openstreetmap.org/wiki/Key:fireplace), [`natural`](https://wiki.openstreetmap.org/wiki/Key:natural), [`waterway`](https://wiki.openstreetmap.org/wiki/Key:waterway), [`historic`](https://wiki.openstreetmap.org/wiki/Key:historic), [`castle_type`](https://wiki.openstreetmap.org/wiki/Key:castle_type), [`sport`](https://wiki.openstreetmap.org/wiki/Key:sport), [`man_made`](https://wiki.openstreetmap.org/wiki/Key:man_made) and [`rental`](https://wiki.openstreetmap.org/wiki/Key:rental) tags. Values: `board`, `map`, `info_office`, `guidepost`, `observation_tower`, `shelter`, `hut`, `camp_site`, `picnic_site`, `viewpoint`, `waterfall`, `cave_entrance`, `spring`, `drinking_water`, `bench`, `fireplace`, `mountain_rescue`, `first_aid`, `ski_school`, `rental`, `ice_rink`, `ski_playground`, `snow_cannon`, `biathlon`, `bobsleigh`, `curling`, `ice_hockey`, `ice_skating`, `skiing`, `ski_jumping` *(+5 more)*
- **`subclass`**: Subclasses for shelters, huts, springs, rental and sport according to values of the [`shelter_type`](https://wiki.openstreetmap.org/wiki/Key:shelter_type), [`tourism`](https://wiki.openstreetmap.org/wiki/Key:tourism), [`natural`](https://wiki.openstreetmap.org/wiki/Key:natural), or [`rental`](https://wiki.openstreetmap.org/wiki/Key:rental) tag. Values: `shelter_lean_to`, `picnic_shelter`, `rock_shelter`, `weather_shelter`, `basic_hut`, `alpine_hut`, `wilderness_hut`, `spring`, `mineral_spring`, `ski`, `sled`, `skates`

### `ski`

Schema for ski pistes, lifts, and winter sport resort features.

- Geometry: `Geometry`

**Fields:**

- **`class`**: For point features there is choice of ski_resort, station or pylon. Class also distinguish lift and avalanche features from other winter sport categories, see values. Values: `ski_resort`, `station`, `pylon`, `lift`, `avalanche`, `downhill`, `nordic`, `skitour`, `playground`, `snow_park`, `ski_jump`, `ski_jump_landing`, `hike`, `sled`, `sleigh`, `ice_skate`, `fatbike`, `snowkite`, `connection`, `snowshoe`
- **`subclass`**: Classification of class=lift and class=avalanche features. Values: `avalanche_protection`, `avalanche_dam`, `fence`, `net`, `tunnel`, `chair_lift`, `drag_lift`, `j-bar`, `magic_carpet`, `mixed_lift`, `platter`, `rope_tow`, `t-bar`, `funicular`, `incline`
- **`name`**: The OSM [`name`](https://wiki.openstreetmap.org/wiki/Key:name) value.
- **`ref`**: Original value of the [`ref`](https://wiki.openstreetmap.org/wiki/Key:ref) tag.
- **`difficulty`**: Original value of the [`piste:difficulty`](https://wiki.openstreetmap.org/wiki/Key:piste:difficulty) tag. Values: `novice`, `easy`, `intermediate`, `advanced`, `expert`, `freeride`, `extreme`
- **`grooming`**: Original value of the [`piste:grooming`](https://wiki.openstreetmap.org/wiki/Key:piste:grooming) tag. Values: `classic`, `backcountry`, `mogul`, `skating`, `scooter`
- **`symbol`**: Original value of the [`osmc:symbol`](https://wiki.openstreetmap.org/wiki/Key:osmc:symbol) tag.
- **`color`**: Derived from symbol (for nordic) or assigned according to [`piste:difficulty`](https://wiki.openstreetmap.org/wiki/Key:piste:difficulty) for downhill. Values: `red`, `blue`, `green`, `yellow`, `brown`, `orange`, `purple`, `black`, `bunny hill`, `green circle`, `blue square`, `black diamond`, `double black diamond`, `orange oval`, `double-black`

### `trail`

Schema for hiking, cycling, and multi-modal outdoor trail routes.

- Geometry: `LineString`

**Fields:**

- **`class`**: Distinguish between route values. Class is derived from the value of the [`route`](https://wiki.openstreetmap.org/wiki/Relation:route) tag and [`highway`](https://wiki.openstreetmap.org/wiki/Key:highway). Values: `foot`, `hiking`, `via_ferrata`, `bicycle`, `horse`, `wheelchair`
- **`name`**: The OSM [`name`](https://wiki.openstreetmap.org/wiki/Key:name) value of the trail.
- **`ref`**: Original value of the [`ref`](https://wiki.openstreetmap.org/wiki/Key:ref) tag.
- **`operator`**: Original value of the [`operator`](https://wiki.openstreetmap.org/wiki/Key:operator) tag.
- **`symbol`**: Original value of the [`osmc:symbol`](https://wiki.openstreetmap.org/wiki/Key:osmc:symbol) tag.
- **`color`**: Derived from symbol. Values: `red`, `blue`, `green`, `yellow`, `brown`, `orange`, `purple`, `black`
- **`network`**: Original value of the [`network`](https://wiki.openstreetmap.org/wiki/Key:network) tag.
- **`scale`**: Original value of the [`mtb:scale`](https://wiki.openstreetmap.org/wiki/Key:mtb:scale) tag for bicycle tracks, value of the [`via_ferrata_scale`](https://wiki.openstreetmap.org/wiki/Key:via_ferrata_scale) tag for via_ferrata value of the [`sac_scale`](https://wiki.openstreetmap.org/wiki/Key:sac_scale) tag for hiking trails.
