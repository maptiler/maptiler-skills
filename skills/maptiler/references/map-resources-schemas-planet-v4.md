# Source: https://docs.maptiler.com/schema/planet-v4/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# MapTiler Planet v4 (`planet-v4` — vector)

Next generation global vector tileset for professional map designers.

> **Notice:** Notice: Planet v4 separates OpenMapTiles 'transportation' into distinct layers: 'road', 'railway', 'aviation', 'ferry', and 'aerialway'.

## Tileset Metadata

- **Layer Count:** 78

## Layers

### `aerialway`

Layer containing aerialway features.

- Geometry: `LineString` · Zoom: `7-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the aerialway is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class`**: Classification category. Values: `cable_car`, `chair_lift`, `drag_lift`, `gondola`, `goods`, `j-bar`, `magic_carpet`, `mixed_lift`, `platter`, `rope_tow`, `t-bar`, `zip_line`
- **`ref`**: Reference code of the aerialway. Values: `17`, `B1`, `K`

### `aerialway_label`

Layer containing line labels for named aerialway features.

- Geometry: `LineString` · Zoom: `7-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the aerialway is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class`**: Classification category. Values: `cable_car`, `chair_lift`, `drag_lift`, `gondola`, `goods`, `j-bar`, `magic_carpet`, `mixed_lift`, `platter`, `rope_tow`, `t-bar`, `zip_line`
- **`name`**: Primary (local or official) name of the aerialway. Values: `Base to Base`, `Heavenly Gondola`, `Panoramic Mont Blanc`
- **`name:{code}`**: Localized name of the aerialway in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`ref`**: Reference code of the aerialway. Values: `17`, `B1`, `K`

### `archipelago_label`

Layer containing line labels for named archipelagos.

- Geometry: `Point` · Zoom: `3-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`name`**: Primary (local or official) name of the archipelago. Values: `Canarias`, `Hawaiian Islands`, `Mariana Islands`
- **`name:{code}`**: Localized name of the archipelago in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the archipelago. Lower values indicate greater importance. Values: `1`, `7`
- **`worldview`**: Defines the geopolitical perspective from which a feature is represented. More geopolitical world views are listed in `Worldviews` Values: `recognized`, `unrecognized`, `worldview:ch=recognized`, `worldview:ch=unrecognized`

### `aviation`

Layer containing polygons of aviation features.

- Geometry: `Polygon` · Zoom: `7-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the aviation facility is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for aviation facility with their subclass values. Values: `airfield`, `airstrip`, `club`, `gliding`, `international`, `military`, `private`, `public`, `regional`, `aerodrome`, `apron`, `helipad`, `heliport`, `landingpad`, `launch_complex`, `launchpad`, `runway`, `spaceport`, `taxiway`
- **`construction`**: Indicates whether the aviation facility is under construction. Values: `True`
- **`faa`**: The Federal Aviation Administration location identifier. Values: `MHV`, `TE43`, `WS35`
- **`iata`**: 3-character code issued by the International Air Transport Association. Values: `LHD`, `ORD`, `ZWU`
- **`icao`**: 4-letter code issued by the International Civil Aviation Organization. Values: `HSSP`, `YGHP`, `YUOF`
- **`ref`**: Reference code of the aviation facility. Values: `H1`, `LSPV`, `PJZ 12.0`

### `aviation_line`

Layer containing lines of aviation features.

- Geometry: `LineString` · Zoom: `7-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the aviation facility is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for aviation facility with their subclass values. Values: `private`, `airfield`, `military`, `public`, `regional`, `model_runway`, `runway`, `taxiway`
- **`construction`**: Indicates whether the aviation facility is under construction. Values: `True`
- **`faa`**: The Federal Aviation Administration location identifier. Values: `MHV`, `TE43`, `WS35`
- **`iata`**: 3-character code issued by the International Air Transport Association. Values: `LHD`, `ORD`, `ZWU`
- **`icao`**: 4-letter code issued by the International Civil Aviation Organization. Values: `HSSP`, `YGHP`, `YUOF`
- **`ref`**: Reference code of the aviation facility. Values: `H1`, `LSPV`, `PJZ 12.0`

### `bridge`

Layer containing polygons of bridges.

- Geometry: `Polygon` · Zoom: `8-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `wildlife_crossing`
- **`construction`**: Indicates whether the bridge is under construction. Values: `True`
- **`layer`**: Defines the relative order of bridges in relation to other features (e.g., roads) Values: `-2`, `10`

### `bridge_label`

Layer containing label points of bridges.

- Geometry: `Point` · Zoom: `10-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `wildlife_crossing`
- **`construction`**: Indicates whether the bridge is under construction. Values: `True`
- **`layer`**: Defines the relative order of bridges in relation to other features (e.g., roads) Values: `-2`, `10`
- **`name`**: Primary (local or official) name of the bridge. Values: `Øresundsbron`, `Robert F. Kennedy Bridge`, `Quaibrücke`
- **`name:{code}`**: Localized name of the bridge in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `building`

Layer containing polygons of building or building part footprints.

- Geometry: `Polygon` · Zoom: `12-15` · Block: `builtup` · Unique ID: `False`

**Fields:**

- **`height`**: Approximate height (in meters), derived from building levels or height attributes (or building part). Values: `1`, `850`
- **`height_min`**: Approximate base height (in meters), derived from minimum levels or minimum height attributes of the building or its parts. Values: `0`, `583`
- **`underground`**: Indicates whether the building is underground. Values: `True`

### `building_number`

Layer containing points representing building address labels.

- Geometry: `Point` · Zoom: `15-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`number`**: Address number. Values: `99`, `4232b`, `461/28`

### `cemetery`

Layer containing polygons of cemeteries and graveyards.

- Geometry: `Polygon` · Zoom: `7-15` · Block: `builtup` · Unique ID: `True`

### `city_label`

Layer containing point labels for cities.

- Geometry: `Point` · Zoom: `3-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`capital`**: Numerical representation of an administrative unit from country to neighbourhood. Values: `20`, `30`, `40`, `50`, `60`, `61`, `70`, `80`, `90`, `100`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the city. Values: `Berlin`, `Washington`, `Zürich`
- **`name:{code}`**: Localized name of the city in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the city. Lower values indicate greater importance. Values: `1`, `7`

### `commercial`

Layer containing polygons of commercial areas, used for services and trade (tertiary sector).

- Geometry: `Polygon` · Zoom: `7-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `commercial`, `marketplace`, `retail`

### `construction`

Layer containing polygons of areas under construction.

- Geometry: `Polygon` · Zoom: `8-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`class`**: Classification categories for the construction areas. Values: `civic`, `commercial`, `education`, `industrial`, `leisure`, `medical`, `military`, `other`, `religious`, `residential`, `transportation`

### `continent_label`

Layer containing label points of each continent.

- Geometry: `Point` · Zoom: `0-3` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`name`**: Primary (local or official) name of the continent. Values: `ANTARCTICA`, `ASIA`, `EUROPE`
- **`name:{code}`**: Localized name of the continent in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `country_border`

Layer containing lines of country borders.

- Geometry: `LineString` · Zoom: `0-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`admin_l`**: ISO 3166-1 Alpha-2 code of the country to the left of the border. Values: `CH`, `CZ`, `US`
- **`admin_r`**: ISO 3166-1 Alpha-2 code of the country to the right of the border. Values: `AT`, `CA`, `DE`
- **`maritime`**: Indicates whether the border is maritime. Values: `False`, `True`

### `country_border_disputed`

Layer containing lines of disputed country borders.

- Geometry: `LineString` · Zoom: `0-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`claimed_by`**: ISO 3166-1 Alpha-2 code of the country that claims the border.
- **`disputed_by`**: ISO 3166-1 Alpha-2 code of the country that disputes the border.
- **`disputed_name`**: Primary (local) name of the disputed border or area.
- **`maritime`**: Indicates whether the border is maritime. Values: `False`, `True`
- **`worldview`**: Defines the geopolitical perspective from which a feature is represented. More geopolitical world views are listed in `Worldviews` Values: `disputed`, `recognized`, `unrecognized`

### `country_disputed_label`

Layer containing point labels of disputed country.

- Geometry: `Point` · Zoom: `3-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`name`**: Primary (local) name of the disputed country.
- **`name:{code}`**: Primary (local) name of the disputed country in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`worldview`**: Defines the geopolitical perspective from which a feature is represented. More geopolitical world views are listed in `Worldviews` Values: `disputed`, `recognized`, `unrecognized`

### `country_label`

Layer containing point labels of each country.

- Geometry: `Point` · Zoom: `0-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the country. Values: `Deutschland`, `Switzerland`, `United States of America`
- **`name:{code}`**: Localized name of the country in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the country. Lower values indicate greater importance. Values: `0`, `5`

### `dam`

Layer containing polygons of dam structures built across a river or stream to impound the water.

- Geometry: `Polygon` · Zoom: `10-15` · Block: `builtup` · Unique ID: `True`

### `education`

Layer containing polygons of educational facilities.

- Geometry: `Polygon` · Zoom: `10-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `college`, `kindergarten`, `library`, `school`, `university`

### `farmland`

Layer containing polygons of agricultural and farmland areas.

- Geometry: `Polygon` · Zoom: `8-15` · Block: `nature` · Unique ID: `False`

### `ferry`

Layer containing lines of ferry routes.

- Geometry: `LineString` · Zoom: `4-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the ferry is publicly accessible. Values: `conditional`, `no`, `yes`
- **`ref`**: Reference code of the ferry route. Values: `38M`, `Nav2`, `US 10`

### `ferry_label`

Layer containing line labels for named ferry routes.

- Geometry: `LineString` · Zoom: `4-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the ferry is publicly accessible. Values: `conditional`, `no`, `yes`
- **`name`**: Primary (local or official) name of the ferry route. Values: `Alaska Marine Lines`, `Huelva - Tenerife (Santa Cruz de Tenerife)`, `Wellington - Picton (Bluebridge)`
- **`name:{code}`**: Localized name of the ferry route in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`ref`**: Reference code of the ferry route. Values: `38M`, `Nav2`, `US 10`

### `forest`

Layer containing polygons of generalized forested areas.
Unlike the `wood` layer, it provides simplified geometry suitable for large-scale maps.

- Geometry: `Polygon` · Zoom: `0-9` · Block: `nature` · Unique ID: `False`

### `grass`

Layer containing polygons of grass and meadow areas.

- Geometry: `Polygon` · Zoom: `7-15` · Block: `nature` · Unique ID: `False`

**Fields:**

- **`class`**: Classification category. Values: `allotments`, `fell`, `garden`, `golf_course`, `grass`, `grassland`, `heath`, `meadow`, `park`, `recreation_ground`, `shrubbery`, `tundra`, `village_green`

### `hospital`

Layer containing polygons of hospital areas.

- Geometry: `Polygon` · Zoom: `10-15` · Block: `builtup` · Unique ID: `True`

### `ice`

Layer containing polygons of glaciers, ice sheets and permanent snow.

- Geometry: `Polygon` · Zoom: `0-15` · Block: `nature` · Unique ID: `False`

### `industrial`

Layer containing polygons of industrial and utility areas.

- Geometry: `Polygon` · Zoom: `8-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `battery`, `biofuel`, `biogas`, `biomass`, `coal`, `diesel`, `gas`, `geothermal`, `hydro`, `landfill_gas`, `nuclear`, `oil`, `other`, `solar`, `tidal`, `unknown`, `waste`, `wind`, `wood`, `agriculture`, `auto_wrecker`, `bakery`, `brewery`, `brickworks`, `brickyard`, `chemical`, `communication`, `concrete_plant`, `cooling`, `depot` *(+142 more)*

### `island_label`

Layer containing point labels for named islands, islets or atolls.

- Geometry: `Point` · Zoom: `12-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `atoll`, `island`, `islet`
- **`name`**: Primary (local or official) name of the island, islet or atoll. Values: `Grand Bahama`, `Madeira`, `Tasmania`
- **`name:{code}`**: Localized name of the island, islet or atoll in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the island. Lower values indicate greater importance. Values: `5`, `14`

### `leisure`

Layer containing polygons of leisure, recreation and sport-related areas.

- Geometry: `Polygon` · Zoom: `10-15` · Block: `builtup` · Unique ID: `False`

**Fields:**

- **`class`**: Classification category. Values: `dog_park`, `pitch`, `playground`, `recreation_ground`, `sports_centre`, `stadium`, `theme_park`, `track`, `winter_sports`, `zoo`

### `military`

Layer containing polygons of military or defense-related areas.

- Geometry: `Polygon` · Zoom: `8-15` · Block: `builtup` · Unique ID: `True`

### `military_label`

Layer containing point labels for named military or defense-related areas.

- Geometry: `Point` · Zoom: `8-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`name`**: Primary (local or official) name of the military or defense-related areas. Values: `Schiessplatz Altmatt`, `Alsberg-Kasarne`, `Cape Canaveral Space Force Station`
- **`name:{code}`**: Localized name of the military or defense-related area in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`

### `parking`

Layer containing polygons of parking areas and parking spaces.

- Geometry: `Polygon` · Zoom: `15-15` · Block: `roads` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the parking is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification category for parking with its subclass values. Values: `parking`, `parking_space`
- **`parking`**: Classification categories for the parking areas types. Values: `carports`, `garage`, `garage_boxes`, `half_on_kerb`, `lane`, `layby`, `multi-storey`, `on_kerb`, `other`, `parking`, `rooftop`, `sheds`, `street_side`, `surface`, `underground`
- **`parking_space`**: Classification categories for the parking spaces. Values: `ambulance`, `bicycle`, `boat_trailer`, `bus`, `car_sharing`, `caravan`, `carpool`, `charging`, `coach`, `compact`, `delivery`, `disabled`, `doctor`, `eletric_vehicle`, `emergency`, `family`, `hgv`, `minute`, `motorcycle`, `motorhome`, `normal`, `other`, `parent`, `pickup`, `police`, `reserved`, `service`, `taxi`, `trailer`, `truck` *(+1 more)*

### `pathway`

Layer containing pathways.

- Geometry: `LineString` · Zoom: `12-15` · Block: `roads` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the pathway is publicly accessible. Values: `conditional`, `no`, `yes`
- **`brunnel`**: Describes whether the pathway is part of a bridge, tunnel, or ford. Values: `bridge`, `ford`, `tunnel`
- **`class`**: Classification category. Values: `bridleway`, `corridor`, `cycleway`, `footway`, `path`, `pedestrian`, `platform`, `steps`, `track`
- **`construction`**: Indicates whether the pathway is under construction. Values: `True`
- **`indoor`**: Indicates whether the pathway is located inside a building. Values: `True`
- **`layer`**: Defines the relative order of pathway in relation to other features (e.g., roads) Values: `-10`, `10`
- **`level`**: Defines the absolute vertical level (floor level) of the pathway. Values: `-19`, `56`
- **`oneway`**: Indicates whether the pathway is a one-way. Values: `True`
- **`paved`**: Indicates whether the pathway is paved. Values: `False`, `True`

### `pathway_label`

Layer containing line labels for named pathways.

- Geometry: `LineString` · Zoom: `12-15` · Block: `roads` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the pathway is publicly accessible. Values: `conditional`, `no`, `yes`
- **`brunnel`**: Describes whether the pathway is part of a bridge, tunnel, or ford. Values: `bridge`, `ford`, `tunnel`
- **`class`**: Classification category. Values: `bridleway`, `corridor`, `cycleway`, `footway`, `path`, `pedestrian`, `platform`, `steps`, `track`
- **`construction`**: Indicates whether the pathway is under construction. Values: `True`
- **`name`**: Primary (local or official) name of the pathway. Values: `Bremer Weg`, `Lincoln Steps`, `Lorzenweg`
- **`name:{code}`**: Localized name of the pathway in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`unpaved`**: Indicates whether the pathway is unpaved. Values: `True`

### `pedestrian`

Layer containing polygons of pedestrian areas.

- Geometry: `Polygon` · Zoom: `12-15` · Block: `roads` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the pedestrian area is publicly accessible. Values: `conditional`, `no`, `yes`
- **`brunnel`**: Describes whether the pedestrian area is part of abridge, tunnel, or ford. Values: `bridge`, `ford`, `tunnel`
- **`class`**: Classification category. Values: `bridleway`, `corridor`, `cycleway`, `footway`, `path`, `pedestrian`, `platform`, `steps`, `track`
- **`construction`**: Indicates whether the pedestrian area is under construction. Values: `True`
- **`indoor`**: Indicates whether the pedestrian area is located inside a building. Values: `True`
- **`layer`**: Defines the relative order of pedestrian areas in relation to other features (e.g., roads) Values: `1`, `9`
- **`level`**: Defines the absolute vertical level (floor level) of the pathway. Values: `-6`, `5`
- **`paved`**: Indicates whether the pedestrian area is paved. Values: `False`, `True`

### `pedestrian_label`

Layer containing point labels for named pedestrian areas.

- Geometry: `LineString` · Zoom: `12-15` · Block: `roads` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the pedestrian area is publicly accessible. Values: `conditional`, `no`, `yes`
- **`brunnel`**: Describes whether the pedestrian area is part of abridge, tunnel, or ford. Values: `bridge`, `ford`, `tunnel`
- **`class`**: Classification category. Values: `bridleway`, `corridor`, `cycleway`, `footway`, `path`, `pedestrian`, `platform`, `steps`, `track`
- **`construction`**: Indicates whether the pedestrian area is under construction. Values: `True`
- **`name`**: Primary (local or official) name of the pedestrian area. Values: `Lincoln Plaza`, `Pariser Platz`, `Sechseläutenplatz`
- **`name:{code}`**: Localized name of the pedestrian area in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`unpaved`**: Indicates whether the pedestrian area is unpaved. Values: `True`

### `pier`

Layer containing pier polygons.

- Geometry: `Polygon` · Zoom: `9-15` · Block: `roads` · Unique ID: `True`

### `place_label`

Layer containing point labels of places (excluding `town` and `city`).

- Geometry: `Point` · Zoom: `9-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `hamlet`, `isolated_dwelling`, `neighbourhood`, `quarter`, `suburb`, `village`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the place. Values: `Manhattan`, `Neustadt`, `銀座 (Ginza)`
- **`name:{code}`**: Localized name of the place in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the place. Lower values indicate greater importance. Values: `1`, `40`

### `poi_accommodation`

Layer containing points of interest related to accommodation.

- Geometry: `Point` · Zoom: `15-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the accommodation is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class`**: Classification category. Values: `apartment`, `bed_and_breakfast`, `camp_site`, `caravan_site`, `chalet`, `guest_house`, `hostel`, `hotel`, `motel`
- **`name`**: Primary (local or official) name of the accommodation. Values: `Alpenheim`, `Campingpark`, `Hotel Washington`
- **`name:{code}`**: Localized name of the accommodation in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`stars`**: Quality classification of the accommodation. Values: `0`, `1`, `2`, `3`, `4`, `5`

### `poi_culture`

Layer containing points of interest related to culture.

- Geometry: `Point` · Zoom: `13-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the facility is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for cultural POIs with their subclass values. Values: `aqueduct`, `agora`, `amphitheatre`, `basilica`, `baths`, `bawn`, `bigstone`, `bridge`, `broch`, `building`, `burial`, `burial_ground`, `burial_site`, `cairn`, `camp`, `castle`, `catacombs`, `cave oppidum`, `cemetery`, `chapel`, `church`, `cistern`, `city`, `cliff_dwelling`, `crannog`, `dam`, `desert_kite`, `domus`, `earthwork`, `earthworks` *(+366 more)*
- **`name`**: Primary (local or official) name of the cultural POIs. Values: `Fördertechnik Museum`, `Python Gallery`, `The Metropolitan Museum of Art`
- **`name:{code}`**: Localized name of the cultural POIs in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `poi_education`

Layer containing points of interest related to education.

- Geometry: `Point` · Zoom: `12-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the facility is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for educational POIs with their subclass values. Values: `association`, `barangay_government`, `business`, `cbo`, `charitable`, `community`, `cooperative`, `council`, `county_government`, `government`, `government_facility-public`, `military`, `ngo`, `private`, `private_for_profit`, `private_individual`, `private_non_profit`, `public`, `public/government`, `religious`, `school`, `university`, `childcare`, `college`, `dancing_school`, `driving_school`, `kindergarten`, `language_school`, `music_school`, `prep_school` *(+3 more)*
- **`name`**: Primary (local or official) name of the facility. Values: `CERN - Site de Meyrin`, `Harvard University`, `Johann-Wolfgang-von-Goethe-Schule`
- **`name:{code}`**: Localized name of the facility in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `poi_food`

Layer containing points of interest related to foods and beverages.

- Geometry: `Point` · Zoom: `15-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `bar`, `biergarten`, `cafe`, `canteen`, `fast_food`, `food_court`, `ice_cream`, `pub`, `restaurant`
- **`cuisine`**: Categories of types of foods and beverages. Values: `burger`, `pizza`, `regional`
- **`name`**: Primary (local or official) name of the facility. Values: `Awesome Ice creem`, `Best burger`, `The best bar`
- **`name:{code}`**: Localized name of the facility in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `poi_healthcare`

Layer containing points of interest related to health.

- Geometry: `Point` · Zoom: `12-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`class & subclass`**: Classification categories for healthcare POIs with their subclass values. Values: `association`, `barangay_government`, `business`, `cbo`, `charitable`, `community`, `cooperative`, `council`, `county_government`, `government`, `government_facility-public`, `military`, `ngo`, `private`, `private_for_profit`, `private_individual`, `private_non_profit`, `public`, `public/government`, `religious`, `school`, `university`, `clinic`, `dentist`, `doctors`, `hospital`, `nursing_home`, `pharmacy`, `veterinary`
- **`healthcare`**: Healthcare category. Values: `clinic`, `hospital`, `pharmacy`
- **`name`**: Primary (local or official) name of the facility. Values: `CVS Pharmacy`, `Medic-Center Nürnberg`, `Universitätsspital Zürich`
- **`name:{code}`**: Localized name of the facility in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `poi_industrial`

Layer containing points of industrial and utility areas.

- Geometry: `Point` · Zoom: `8-15` · Block: `builtup` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `brownfield`, `industrial`, `landfill`, `plant`, `quarry`, `wastewater_plant`
- **`subclass`**: Classification values for the categories. Values: `amethyst`, `converter`, `solar`
- **`height`**: Approximate height (in meters), derived from facility height attributes. Values: `1`, `500`
- **`name`**: Primary (local or official) name of the industrial facility. Values: `Copper Mountain Solar 3`, `Kraftwerk Reichenau`, `Vodné dielo Kráľová`

### `poi_public`

Layer containing points of interest related to public facilities.

- Geometry: `Point` · Zoom: `12-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the facility is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for public POIs with their subclass values. Values: `adult_gaming_centre`, `brothel`, `casino`, `gambling`, `nightclub`, `stripclub`, `animal_breeding`, `animal_shelter`, `dog_park`, `funeral_hall`, `fire_station`, `police`, `accountant`, `advertising_agency`, `architect`, `association`, `bail_bond_agent`, `charity`, `company`, `construction_company`, `consulting`, `cooperative`, `courier`, `coworking`, `diplomatic`, `educational_institution`, `employment_agency`, `energy_supplier`, `engineer`, `estate_agent` *(+83 more)*
- **`name`**: Primary (local or official) name of the facility. Values: `Grillplatz`, `Hauptpost`, `Old City Hall`
- **`name:{code}`**: Localized name of the facility in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `poi_shopping`

Layer containing points of interest related to shopping and craft facilities.

- Geometry: `Point` · Zoom: `12-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`class & subclass`**: Classification categories for shopping POIs with their subclass values. Values: `art`, `camera`, `collector`, `craft`, `esoteric`, `frame`, `games`, `model`, `music`, `musical_instrument`, `new_age`, `photo`, `photo_studio`, `photographer`, `printing`, `psychic`, `trophy`, `video`, `video_games`, `beauty`, `chemist`, `cosmetics`, `dental_technician`, `dentures`, `erotic`, `hairdresser`, `hairdresser_supply`, `hearing_aids`, `herbalist`, `jeweller` *(+289 more)*
- **`name`**: Primary (local or official) name of the facility. Values: `The Computer`, `The Map Shop`, `The Tile Studio`
- **`name:{code}`**: Localized name of the facility in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `poi_sport`

Layer containing points of interest related to sports.

- Geometry: `Point` · Zoom: `12-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the sport facility is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class`**: Classification category. Values: `basketball`, `soccer`, `tennis`
- **`name`**: Primary (local or official) name of the sport facility. Values: `The basketball hall`, `The best pitch`, `The biggest stadium`
- **`name:{code}`**: Localized name of the sport facility in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `poi_station`

Layer containing points of interest related to public transport stations.

- Geometry: `Point` · Zoom: `5-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`agg_stop`**: Indicates whether station is a main platform of public transport stops (buses, trams, and subways). Values: `True`
- **`class & subclass`**: Classification categories of POI transport stations with their subclass values. Values: `station`, `aerodrome`, `airfield`, `airstrip`, `club`, `gliding`, `international`, `military`, `private`, `public`, `regional`, `gate`, `hangar`, `helipad`, `heliport`, `terminal`, `bus_station`, `bus_stop`, `subway_entrance`, `train_station_entrance`, `landingpad`, `launch_complex`, `ferry_terminal`, `marina`, `halt`, `subway`, `tram_stop`, `yard`, `spaceport`, `aerialway` *(+4 more)*
- **`construction`**: Indicates whether the station is under construction. Values: `True`
- **`customary_units`**: Indicates whether elevation units of station is customary to use. Values: `ft`, `m`
- **`ele`**: Elevation in meters. Values: `-378`, `8376`
- **`ele_ft`**: Elevation in feet. Values: `-1240`, `27480`
- **`faa`**: The Federal Aviation Administration location identifier.
- **`iata`**: 3-character code issued by the International Air Transport Association. Values: `LHD`, `ORD`, `ZWU`
- **`icao`**: 4-letter code issued by the International Civil Aviation Organization. Values: `HSSP`, `YGHP`, `YUOF`
- **`name`**: Primary (local or official) name of the station. Values: `Flughafen Zürich`, `John F. Kennedy International Airport`, `Letiště Václava Havla Praha`
- **`name:{code}`**: Localized name of the station in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`network`**: Network name or abbreviation. Values: `BVG`, `WMATA Metrobus`, `ZVV`
- **`ref`**: Reference code of the station. Values: `CGS`, `EDOJ`, `PRG`

### `poi_tourism`

Layer containing points of interest related to tourism.

- Geometry: `Point` · Zoom: `12-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the tourist facility is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for tourist POIs with their subclass values. Values: `dugout`, `ruins`, `unknown`, `building`, `hut`, `archaeological_site`, `castle`, `castrum`, `chefferie`, `church`, `citadel`, `defensive`, `farm`, `fort`, `fortification`, `fortified_church`, `fortress`, `hall_house`, `hillfort`, `hunting`, `kremlin`, `maison`, `manor`, `mansion`, `medieval`, `monastery`, `motte`, `observation`, `palace`, `school` *(+113 more)*
- **`direction`**: Clockwise rotation in degrees representing the angle of the label (class=viewpoint), suitable for use with the `text-rotate` style property. Values: `0`, `360`
- **`name`**: Primary (local or official) name of the facility. Values: `Brunnihütte SAC`, `Playlands`, `The Aquarium`
- **`name:{code}`**: Localized name of the facility in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `poi_transport`

Layer containing points of interest related to transportation.

- Geometry: `Point` · Zoom: `13-15` · Block: `poi` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the transportation facility is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for transportational POIs with their subclass values. Values: `bicycle_rental`, `bicycle_repair_station`, `charging_station`, `compressed_air`, `fuel`, `bicycle_parking`, `motorcycle_parking`, `parking`, `parking_entrance`, `parking_space`, `car_pooling`, `car_rental`, `car_sharing`, `car_wash`, `motorcycle_rental`, `taxi`, `vacuum_cleaner`, `vehicle_inspection`, `bicycle`, `vehicle`
- **`name`**: Primary (local or official) name of the facility. Values: `Parking Garage`, `Parkplatz`, `Seeplatz`
- **`name:{code}`**: Localized name of the facility in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`parking`**: Classification categories for the parking areas types. Values: `carports`, `garage`, `garage_boxes`, `half_on_kerb`, `lane`, `layby`, `multi-storey`, `on_kerb`, `other`, `parking`, `rooftop`, `sheds`, `street_side`, `surface`, `underground`
- **`parking_space`**: Classification categories for the parking spaces. Values: `ambulance`, `bicycle`, `boat_trailer`, `bus`, `car_sharing`, `caravan`, `carpool`, `charging`, `coach`, `compact`, `delivery`, `disabled`, `doctor`, `eletric_vehicle`, `emergency`, `family`, `hgv`, `minute`, `motorcycle`, `motorhome`, `normal`, `other`, `parent`, `pickup`, `police`, `reserved`, `service`, `taxi`, `trailer`, `visitor`
- **`ref`**: Reference code of the transportation facility. Values: `38`, `A`, `P2`

### `protected_area`

Layer containing polygons of protected or restricted natural areas, classified by protection type.

- Geometry: `Polygon` · Zoom: `4-15` · Block: `nature` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `habitat_species_management_area`, `national_park`, `natura_2000`, `natural_monument_or_feature`, `nature_reserve`, `protected_area`, `protected_area_with_sustainable_use_of_natural_resources`, `protected_landscape_seascape`, `strict_nature_reserve`, `water_protection_area`, `wilderness_area`

### `protected_area_major_label`

Layer containing centerlines of major protected areas used for labeling.

- Geometry: `Point` · Zoom: `4-15` · Block: `nature` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `habitat_species_management_area`, `national_park`, `natura_2000`, `natural_monument_or_feature`, `nature_reserve`, `protected_area`, `protected_area_with_sustainable_use_of_natural_resources`, `protected_landscape_seascape`, `strict_nature_reserve`, `water_protection_area`, `wilderness_area`
- **`name`**: Primary (local or official) name of the protected area. Values: `Parc naturel régional du Massif des Bauges`, `Parque Marino Motu Motiro Hiva`, `Te Papa-Kura-o-Taranaki`
- **`name:{code}`**: Localized name of the protected area in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `protected_area_minor_label`

Layer containing label points of minor or local named protected areas.

- Geometry: `Point` · Zoom: `4-15` · Block: `nature` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `habitat_species_management_area`, `national_park`, `natura_2000`, `natural_monument_or_feature`, `nature_reserve`, `protected_area`, `protected_area_with_sustainable_use_of_natural_resources`, `protected_landscape_seascape`, `strict_nature_reserve`, `water_protection_area`, `wilderness_area`
- **`name`**: Primary (local or official) name of the protected area. Values: `Glenmore National Nature Reserve`, `Naturschutzgebiet Aletschwald`, `Taman Negara Pahang`
- **`name:{code}`**: Localized name of the protected area in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `railway`

Layer containing railways.

- Geometry: `LineString` · Zoom: `6-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`brunnel`**: Describes whether the railway is part of a bridge or tunnel. Values: `bridge`, `tunnel`
- **`class`**: Classification category. Values: `abandoned`, `disused`, `funicular`, `light_rail`, `miniature`, `monorail`, `narrow_gauge`, `preserved`, `rail`, `roller_coaster`, `tram`, `turntable`
- **`construction`**: Indicates whether the railway is under construction. Values: `True`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`ref`**: Reference code of the railway route. Values: `205000`, `720`, `PW`
- **`service`**: Describes the service of the railway. Values: `crossover`, `other`, `siding`, `slipway`, `spur`, `yard`
- **`usage`**: Describes the usage of the railway. Values: `branch`, `crane`, `freight`, `industrial`, `leisure`, `main`, `military`, `other`, `science`, `test`, `tourism`

### `railway_label`

Layer containing line labels for named railways.

- Geometry: `LineString` · Zoom: `10-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`brunnel`**: Describes whether the railway is part of a bridge or tunnel. Values: `bridge`, `tunnel`
- **`class`**: Classification category. Values: `abandoned`, `disused`, `funicular`, `light_rail`, `miniature`, `monorail`, `narrow_gauge`, `preserved`, `rail`, `roller_coaster`, `tram`, `turntable`
- **`construction`**: Indicates whether the railway is under construction. Values: `True`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the railway. Values: `Hauensteinstrecke`, `Metropolitan Subdivision`, `Werrabahn`
- **`name:{code}`**: Localized name of the railway in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`ref`**: Reference code of the railway route. Values: `205000`, `720`, `PW`
- **`service`**: Describes the service of the railway. Values: `crossover`, `other`, `siding`, `slipway`, `spur`, `yard`

### `residential`

Layer containing polygons of residential areas.

- Geometry: `Polygon` · Zoom: `4-15` · Block: `builtup` · Unique ID: `False`

### `road`

Layer containting roads.

- Geometry: `LineString` · Zoom: `4-15` · Block: `roads` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the road is publicly accessible. Values: `conditional`, `no`, `yes`
- **`brunnel`**: Describes whether the road is part of a bridge, tunnel, or ford. Values: `bridge`, `ford`, `tunnel`
- **`class`**: Classification category. Values: `bus_guideway`, `busway`, `minor`, `motorway`, `primary`, `raceway`, `secondary`, `service`, `tertiary`, `trunk`
- **`construction`**: Indicates whether the road is under construction. Values: `True`
- **`expressway`**: Indicates whether the road is an expressway (lower-standard motorway). Values: `True`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`layer`**: Defines the relative order of roads in relation to other features (e.g., different road) Values: `-10`, `10`
- **`network`**: Describes localized road system categories. Values: `ca-provincial`, `ca-provincial-arterial`, `ca-transcanada`, `gb-motorway`, `gb-primary`, `gb-trunk`, `ie-motorway`, `ie-national`, `ie-regional`, `us-highway`, `us-interstate`, `us-state`
- **`oneway`**: Indicates whether the road is a one-way. Values: `True`
- **`paved`**: Indicates whether the road is paved. Values: `False`, `True`
- **`ramp`**: Indicates whether the road is a ramp or a link to/from the road. Values: `True`
- **`service`**: Describes the service of the road. Values: `alley`, `drive-through`, `driveway`, `emergency_access`, `parking_aisle`, `slipway`
- **`toll`**: Indicates whether the toll is payable on the road. Values: `True`
- **`surface`**: OMT migration notice: In Planet v4, the OpenMapTiles 'surface' attribute (paved/unpaved) is represented by the boolean field 'paved' (True/False). Values: `paved`, `unpaved`

### `road_exit`

Layer containing point labels of road exits.

- Geometry: `Point` · Zoom: `10-15` · Block: `roads` · Unique ID: `True`

**Fields:**

- **`class`**: Classification category. Values: `minor`, `motorway`, `primary`, `secondary`, `tertiary`, `trunk`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`layer`**: Defines the relative order of road exits in relation to other features (e.g., road) Values: `-1`, `5`
- **`name`**: Primary (local or official) name of the road exit. Values: `Express Exit 62`, `Siemensdamm`, `Zürich Altstetten`
- **`name:{code}`**: Localized name of the road exit in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`ref`**: Reference code of the road exit. Values: `2`, `29A`, `W8`
- **`ref_length`**: Number of characters of the reference code Values: `1`, `8`

### `road_label`

Layer containing line labels for named roads.

- Geometry: `LineString` · Zoom: `6-15` · Block: `roads` · Unique ID: `True`

**Fields:**

- **`access`**: Indicates whether the road is publicly accessible. Values: `conditional`, `no`, `yes`
- **`brunnel`**: Describes whether the road is part of a bridge, tunnel, or ford. Values: `bridge`, `ford`, `tunnel`
- **`class`**: Classification category. Values: `bus_guideway`, `busway`, `minor`, `motorway`, `primary`, `raceway`, `secondary`, `service`, `tertiary`, `trunk`
- **`construction`**: Indicates whether the road is under construction. Values: `True`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the road. Values: `Constitution Avenue Northwest`, `Unter den Linden`, `Zugerstrasse`
- **`name:{code}`**: Localized name of the road in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`network`**: Describes localized road system categories. Values: `ca-provincial`, `ca-provincial-arterial`, `ca-transcanada`, `gb-motorway`, `gb-primary`, `gb-trunk`, `ie-motorway`, `ie-national`, `ie-regional`, `road`, `us-highway`, `us-interstate`, `us-state`
- **`ref`**: Reference code of the road. Values: `381`, `B 2`, `D1`
- **`ref_length`**: Number of characters of the reference code. Values: `0`, `8`
- **`route_1_colour`**: Colour of the 1st concurrency road. Values: `#001EFF`, `#00FF00`, `#19408B`
- **`route_1_name`**: Name of the 1st concurrency road. Values: `A1`, `California National Historic Trail Auto Tour Route`, `European Road E 50 (Germany)`
- **`route_1_network`**: Describes localized 1st concurrency road system categories. Values: `BAB`, `CH:motorway`, `US:I`
- **`route_1_ref`**: Reference code of the 1st concurrency road. Values: `70`, `A 8`, `A1`
- **`route_2_colour`**: Colour of the 2nd concurrency road. Values: `#00FF00`, `#26762D`, `#FFC300`
- **`route_2_name`**: Name of the 2nd concurrency road. Values: `E 20 England`, `European route E43`, `Mountain Parkway`
- **`route_2_network`**: Describes localized 2nd concurrency road system categories. Values: `US:NHT`, `US:US`, `e-road`
- **`route_2_ref`**: Reference code of the 2nd concurrency road. Values: `40`, `E 60`, `M25`
- **`route_3_colour`**: Colour of the 3rd concurrency road. Values: `#00CC00`, `#00FF00`, `#FF7F00`
- **`route_3_name`**: Name of the 3rd concurrency road. Values: `E 16 Scotland`, `European route E41`, `Historic US 66 (MO)`
- **`route_3_network`**: Describes localized 3rd concurrency road system categories. Values: `US:CKC`, `US:US:Historic`, `e-road`
- **`route_3_ref`**: Reference code of the 3rd concurrency road. Values: `66`, `E 50`, `E-20`
- **`route_4_colour`**: Colour of the 4th concurrency road. Values: `#008000`
- **`route_4_name`**: Name of the 4th concurrency road. Values: `A4`, `E 18 Ireland`, `NHS High Priority Corridor 6`
- **`route_4_network`**: Describes localized 4th concurrency road system categories. Values: `JP:national`, `US:KS:Turnpike`, `e-road`
- **`route_4_ref`**: Reference code of the 4th concurrency road. Values: `18`, `468`, `E 18`
- **`route_5_name`**: Name of the 5th concurrency road. Values: `Columbia River Highway`, `NHS High Priority Corridor 2 (Avenue of the Saints)`, `NHS High Priority Corridor 26`
- **`route_5_network`**: Describes localized 5th concurrency road system categories. Values: `US:NHS High Priority Corridors`, `US:NHT`, `US:OR:Named`
- **`route_5_ref`**: Reference code of the 5th concurrency road. Values: `1`, `E 80`, `R26`
- **`route_6_name`**: Name of the 6th concurrency road. Values: `Georgia State Route 3`, `NH83`, `Texas State Highway Loop 7`
- **`route_6_network`**: Describes localized 6th concurrency road system categories. Values: `US:OH`, `e-road`, `fi:national`
- **`route_6_ref`**: Reference code of the 6th concurrency road. Values: `8`, `E 80`, `R101`

### `rock`

Layer containing polygons of rocky areas, bare rocks and scree.

- Geometry: `Polygon` · Zoom: `7-15` · Block: `nature` · Unique ID: `False`

**Fields:**

- **`class`**: Classification category. Values: `bare_rock`, `rock`, `scree`

### `sand`

Layer containing polygons of sandy terrains such as beaches and dunes.

- Geometry: `Polygon` · Zoom: `7-15` · Block: `nature` · Unique ID: `False`

**Fields:**

- **`class`**: Classification category. Values: `beach`, `dune`, `sand`

### `scrub`

Layer containing polygons of scrub or bushland areas.

- Geometry: `Polygon` · Zoom: `0-9` · Block: `nature` · Unique ID: `False`

### `state_label`

Layer containing point labels of country subdivisions.

- Geometry: `Point` · Zoom: `2-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`abbrev`**: Abbreviation for country subdivision (only in AU, BR, CA, CN, GB, IN, RU, US). Values: `BC`, `DC`, `WA`
- **`admin_level`**: Numerical representation of an administrative unit for country subdivisions. Values: `30`, `40`, `50`, `60`, `61`, `70`, `80`, `90`, `100`, `110`
- **`class`**: Classification category. Values: `province`
- **`iso3166`**: Country subdivisions code in ISO 3166-2 format. Values: `CH-ZG`, `DE-BW`, `US-DC`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the country subdivision. Values: `Berlin`, `District of Columbia`, `Zug`
- **`name:{code}`**: Localized name of the country subdivision in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`worldview`**: Defines the geopolitical perspective from which a feature is represented. More geopolitical world views are listed in `Worldviews` Values: `disputed`, `recognized`, `unrecognized`

### `street_furniture`

Layer containing points of street furniture like gates, crossings, street lamps.

- Geometry: `Point` · Zoom: `15-15` · Block: `poi` · Unique ID: `False`

**Fields:**

- **`access`**: Indicates whether the street furniture is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for the street furniture POI with their subclass values. Values: `barrier_board`, `block`, `border_control`, `bus_trap`, `cattle_grid`, `cycle_barrier`, `debris`, `door`, `entrance`, `full-height_turnstil`, `horse_jump`, `horse_stile`, `kent_carriage_gap`, `motorcycle_barrier`, `sally_port`, `spikes`, `stile`, `sump_buster`, `tank_trap`, `toll_booth`, `turnstile`, `wedge`, `barricade`, `barrier`, `fallen_tree`, `log`, `rock`, `tree`, `access_point`, `assembly_point` *(+72 more)*
- **`direction`**: Clockwise rotation in degrees representing the angle of the label (`class=street, subclass=crossing`), suitable for use with the `text-rotate` style property. Values: `-90`, `90`
- **`lowered`**: Indicates whether the `class=protection, subclass=kerb` is lowered. Values: `True`
- **`name`**: Primary (local or official) name of the street furniture. Values: `Lampenhirsch`, `Tor 101`, `Wright Gate`
- **`name:{code}`**: Localized name of the street furniture in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`ref`**: Reference code of the street furniture. Values: `3800`, `C0918/GH02`, `I-8705`

### `sub_border`

Layer containing lines of country subdivision borders.

- Geometry: `LineString` · Zoom: `2-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`admin_level`**: Numerical representation of an administrative unit for country subdivisions. Values: `30`, `40`, `50`, `60`, `61`, `70`, `80`, `90`, `100`, `110`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`maritime`**: Indicates whether the border is maritime. Values: `False`, `True`

### `subway`

Layer containing subway lines.

- Geometry: `LineString` · Zoom: `10-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`colour`**: Hexadecimal colour code of subway line. Values: `#009cde`, `#00A562`, `#8C6dab`
- **`construction`**: Indicates whether the subway is under construction. Values: `True`
- **`iso_a2`**: Two-letter country code [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). Values: `CH`, `DE`, `US`
- **`main`**: Indicates whether the subway line is marked as `main` for styling purposes. Values: `True`
- **`network`**: Network name or abbreviation. Values: `Metro de Madrid`, `VBB`, `Washington Metro`
- **`offset`**: Order of multiple subway lines colours on one line. Values: `0`, `4`
- **`operator`**: Operator name or abbreviation. Values: `DPP`, `Metro Trains Sydney`, `Seoul Metro`
- **`overground`**: Indicates whether the subway is over ground. Values: `True`
- **`service`**: Describes the service of the minor subway lines. Values: `crossover`, `siding`, `spur`, `yard`

### `subway_label`

Layer containing subway line labels.

- Geometry: `LineString` · Zoom: `10-15` · Block: `transit` · Unique ID: `True`

**Fields:**

- **`colour`**: Hexadecimal colour code of subway line. Values: `#009cde`, `#00A562`, `#8C6dab`
- **`construction`**: Indicates whether the subway is under construction. Values: `True`
- **`from`**: Start station of the subway line. Values: `Aeroport`, `Expo`, `Wonderland`
- **`iso_a2`**: Two-letter country code [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). Values: `CH`, `DE`, `US`
- **`main`**: Indicates whether the subway line is marked as `main` for styling purposes. Values: `True`
- **`name`**: Primary (local or official) name of the subway line. Values: `Jubilee line: Stratford → Stanmore`, `U5: U Hauptbahnhof => U Hönow`, `WMATA Blue Line: Downtown Largo → Franconia–Springfield`
- **`name:{code}`**: Localized name of the subway line in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`network`**: Network name or abbreviation. Values: `Metro de Madrid`, `VBB`, `Washington Metro`
- **`offset`**: Order of multiple subway lines colours on one line. Values: `0`, `4`
- **`overground`**: Indicates whether the subway is over ground. Values: `True`
- **`ref`**: Reference code of the subway line. Values: `1`, `A`, `L1`
- **`service`**: Describes the service of the minor subway lines. Values: `crossover`, `siding`, `spur`, `yard`
- **`to`**: End station of the subway line. Values: `Baker Street`, `Centraal Station`, `Cristoforo Colombo`

### `town_label`

Layer containing point labels for towns.

- Geometry: `Point` · Zoom: `6-15` · Block: `administrative` · Unique ID: `True`

**Fields:**

- **`capital`**: Numerical representation of an administrative unit from country to neighbourhood. Values: `20`, `30`, `40`, `50`, `60`, `61`, `70`, `80`, `90`, `100`
- **`iso_a2`**: Country code in ISO 3166-1 Alpha-2 format. Values: `CH`, `DE`, `US`
- **`name`**: Primary (local or official) name of the town. Values: `Schwetzingen`, `Springfield`, `Unterägeri`
- **`name:{code}`**: Localized name of the town in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the town. Lower values indicate greater importance. Values: `1`, `11`

### `traffic_control`

Layer containing lines of traffic control features like barriers, kerbs, bumps.

- Geometry: `Point` · Zoom: `15-15` · Block: `roads` · Unique ID: `False`

**Fields:**

- **`access`**: Indicates whether the traffic control is publicly accessible. Values: `conditional`, `no`, `yes`
- **`class & subclass`**: Classification categories for the traffic control features with their subclass values. Values: `block`, `tank_trap`, `barrier`, `berm`, `city_wall`, `debris`, `ditch`, `fence`, `hedge`, `line`, `log`, `retaining_wall`, `wall`, `cable_barrier`, `chain`, `guard_rail`, `handrail`, `jersey_barrier`, `kerb`, `rope`, `tyres`, `bump`, `chicane`, `choker`, `cushion`, `dip`, `double_dip`, `hump`, `island`, `mini_bumps` *(+7 more)*
- **`lowered`**: Indicates whether the `class=protection, subclass=kerb` is lowered. Values: `True`
- **`ref`**: Reference code of the traffic control. Values: `5617`, `C 1`, `D 27`

### `tree`

Layer containing points of individual trees.

- Geometry: `Point` · Zoom: `15-15` · Block: `nature` · Unique ID: `False`

**Fields:**

- **`name`**: Primary (local or official) name of the tree (if available). Values: `General Sherman Tree`, `Sagole Baobab`, `Tāne Mahuta`
- **`name:{code}`**: Localized name of the tree (if available) in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`

### `vegetation`

Layer containing polygons of general vegetation areas.

- Geometry: `Polygon` · Zoom: `0-9` · Block: `nature` · Unique ID: `False`

### `water`

Layer containing polygons of water bodies including seas, lakes, reservoirs or rivers.

- Geometry: `Polygon` · Zoom: `0-15` · Block: `water` · Unique ID: `True`

**Fields:**

- **`class & subclass`**: Classification category. Values: `canal`, `ditch`, `dock`, `drain`, `lake`, `basin`, `pond`, `salt_pond`, `wastewater`, `reef`, `reservoir`, `reservoir_covered`, `river`, `stream`, `swimming_pool`, `ocean`
- **`covered`**: Indicates whether the water body is covered. (Most often covered reservoirs.) Values: `True`
- **`intermittent`**: Indicates whether the water body is intermittent. Values: `True`

### `water_centroid`

Layer containing point labels for named water bodies.

- Geometry: `Point` · Zoom: `0-15` · Block: `water` · Unique ID: `True`

**Fields:**

- **`area`**: Area of the water body in square kilometers, measured in the Web Mercator (EPSG:3857) projection. Values: `0`, `4254074`
- **`class`**: Classification category. Values: `bay`, `canal`, `ditch`, `drain`, `lagoon`, `lake`, `ocean`, `pond`, `reef`, `reservoir`, `river`, `sea`, `strait`, `stream`
- **`ipq`**: Isoperimetric quotient in percent, ratio of polygon area to the area of a circle with the same perimeter. A perfect circle has an IPQ of 100%. Values: `0`, `100`
- **`length`**: Length of the corresponding water label line from `water_label` in kilometers, measured in the Web Mercator (EPSG:3857) projection. Values: `0`, `12942`
- **`name`**: Primary (local or official) name of the water body. Values: `Atlantic Ocean`, `Lake Superior`, `Lé Léman`
- **`name:{code}`**: Localized name of the water body in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the water label. Lower values indicate greater importance. Values: `1`, `2`, `3`, `4`, `10`
- **`rotation`**: Clockwise rotation in degrees representing the tangent angle at the midpoint of the label line from `water_label`, suitable for use with the `text-rotate` style property. Values: `-70`, `70`
- **`worldview`**: Defines the geopolitical perspective from which a feature is represented. More geopolitical world views are listed in `Worldviews` Values: `recognized`, `unrecognized`, `worldview:ch=recognized`, `worldview:us=recognized`

### `water_label`

Layer containing line labels for named water bodies.

- Geometry: `LineString` · Zoom: `0-15` · Block: `nature` · Unique ID: `True`

**Fields:**

- **`area`**: Area of the water body in square kilometers, measured in the Web Mercator (EPSG:3857) projection. Values: `0`, `4254074`
- **`class`**: Classification category. Values: `bay`, `canal`, `ditch`, `drain`, `lagoon`, `lake`, `ocean`, `pond`, `reef`, `reservoir`, `river`, `sea`, `strait`, `stream`
- **`ipq`**: Isoperimetric quotient in percent, ratio of polygon area to the area of a circle with the same perimeter. A perfect circle has an IPQ of 100%. Values: `0`, `100`
- **`length`**: Length of the water label line in kilometers, measured in the Web Mercator (EPSG:3857) projection. Values: `0`, `12942`
- **`name`**: Primary (local or official) name of the water body. Values: `Atlantic Ocean`, `Lake Superior`, `Lé Léman`
- **`name:{code}`**: Localized name of the water body in a specific language (when a translation exists that is different from the primary `name`).  `{code}` represents `ISO 639 language code`
- **`rank`**: Importance of the water label. Lower values indicate greater importance. Values: `1`, `2`, `3`, `4`, `10`
- **`rotation`**: Clockwise rotation in degrees representing the tangent angle at the midpoint of the label line, suitable for use with the `text-rotate` style property. Values: `-70`, `70`
- **`worldview`**: Defines the geopolitical perspective from which a feature is represented. More geopolitical world views are listed in `Worldviews` Values: `recognized`, `unrecognized`, `worldview:ch=recognized`, `worldview:us=recognized`

### `waterway`

Layer containing lines of linear water features such as rivers, streams and canals.

- Geometry: `LineString` · Zoom: `9-15` · Block: `nature` · Unique ID: `True`

**Fields:**

- **`brunnel`**: Describes whether the waterway segment is part of a bridge, tunnel, or ford. Values: `bridge`, `ford`, `tunnel`
- **`class`**: Classification category. Values: `canal`, `ditch`, `drain`, `river`, `stream`
- **`intermittent`**: Indicates whether the waterway is intermittent. Values: `True`

### `wetland`

Layer containing polygons of wetlands, marshes and tidal flats.

- Geometry: `Polygon` · Zoom: `7-15` · Block: `nature` · Unique ID: `False`

### `wood`

Layer containing polygons of woodland and tree-covered areas.
Unlike `forest` layer, it provides high-detail geometry suitable for large-scale maps.

- Geometry: `Polygon` · Zoom: `0-15` · Block: `nature` · Unique ID: `False`
