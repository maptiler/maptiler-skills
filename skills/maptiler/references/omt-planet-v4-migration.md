<!-- Source URI: maptiler://skills/schema-migration -->
<!-- Synced from maptiler-docs MCP (resource) -->

# OpenMapTiles to Planet v4 Schema Migration Guide

Authoritative mapping guide for migrating map styles, filters, and layer queries from OpenMapTiles (OMT) / Planet v3 to MapTiler Planet v4 and specialized tilesets. Sourced from the official MapTiler agent skill repository.

---

## 1. Top-Level Layer Restructuring

The legacy OpenMapTiles schema bundled diverse physical features into generic bucket layers (`transportation`, `place`, `poi`). **MapTiler Planet v4 splits these into distinct, dedicated top-level layers** to give map designers granular styling control and eliminate complex multi-condition filters.

### Layer Migration Mapping Table

| OpenMapTiles (Legacy) | Planet v4 (Current) | Notes & Differences |
| :--- | :--- | :--- |
| `transportation` | `road` | Standard roads, streets, highways, tracks |
| (bundled in `transportation`) | `railway` | Train, tram, subway, light rail lines |
| (bundled in `transportation`) | `aviation` | Airport runways, taxiways, aprons (polygons) |
| (bundled in `transportation`) | `aviation_line` | Runway and taxiway centerlines |
| (bundled in `transportation`) | `ferry` | Ferry travel lines |
| (bundled in `transportation`) | `aerialway` | Cable cars, chairlifts, gondolas |
| `transportation_name` | `road_label` | Street and highway text labels along road lines |
| (bundled in `transportation_name`)| `railway_label` | Labels along railway tracks |
| (bundled in `transportation_name`)| `road_exit` | Highway exit numbers and shields (points) |
| `poi` | 12 categorized `poi_*` layers | See POI split details below |
| `place` | `continent_label`, `country_label`, `state_label`, `city_label`, `town_label`, `island_label`, `archipelago_label`, `place_label` | Hierarchy split into separate point label layers |
| `boundary` | `country_border`, `country_border_disputed`, `sub_border` | Disputed borders and sub-national boundaries separated |
| `housenumber` | `building_number` | Renamed point layer for address numbers |
| `water_name` | `water_label`, `water_centroid` | Linear water labels vs centroid points for lakes/bays |
| `landcover` / `landuse` | Thematic layers (`residential`, `commercial`, `industrial`, `forest`, `grass`, `wood`, `sand`, `rock`, `scrub`, `wetland`, `ice`) | Generic land categories separated into individual layers |

---

## 2. Road Layer & Class Renames

In OpenMapTiles `transportation`, streets were identified as `class: residential`, `class: motorway`, etc.

In Planet v4 `road`:
- **No `class: residential` exists**: Residential streets are classified under `class: minor` or `class: service`.
- **Road Classes**: `motorway`, `trunk`, `primary`, `secondary`, `tertiary`, `minor`, `service`, `busway`, `bus_guideway`, `raceway`.
- **Road Surface**: OpenMapTiles used string `surface: paved` / `surface: unpaved`. Planet v4 uses the boolean attribute `paved: True` / `paved: False`.

```json
// Example: Styling residential/minor roads in Planet v4
{
  "id": "road-minor",
  "type": "line",
  "source": "maptiler_planet_v4",
  "source-layer": "road",
  "filter": ["in", "class", "minor", "service"],
  "paint": {
    "line-color": "#ffffff",
    "line-width": 2
  }
}
```

---

## 3. POI Categorization Split

OpenMapTiles grouped all points of interest into a single `poi` layer filtered by `class`. Planet v4 separates them into 12 distinct top-level layers:

1. `poi_accommodation` (hotels, motels, hostels, camping)
2. `poi_culture` (museums, theaters, artwork, monuments)
3. `poi_education` (schools, universities, libraries, kindergartens)
4. `poi_food` (restaurants, cafes, fast food, pubs, bars)
5. `poi_healthcare` (hospitals, pharmacies, clinics, doctors)
6. `poi_industrial` (factories, warehouses, extraction)
7. `poi_public` (town halls, police, post offices, courthouses)
8. `poi_shopping` (supermarkets, malls, bakeries, clothing)
9. `poi_sport` (stadiums, sports centers, swimming pools, pitches)
10. `poi_station` (railway stations, subway entrances, bus terminals)
11. `poi_tourism` (viewpoints, attractions, theme parks, information)
12. `poi_transport` (fuel stations, charging stations, parking, ferry terminals)

---

## 4. 3D Building Heights & Colors: Planet v4 vs Specialized Buildings Tileset

A critical distinction exists between building footprints in Planet v4, legacy OpenMapTiles, and the specialized `buildings` tileset:

| Feature | OpenMapTiles (Legacy) | Planet v4 (`maptiler_planet_v4`) | Specialized `buildings` Tileset |
| :--- | :--- | :--- | :--- |
| **Height Field** | `render_height` | `height` (in meters, derived from levels/measurements) | `height` (in meters, derived from levels/measurements) |
| **Min Height Field** | `render_min_height` | `height_min` (in meters) | `height_min` (in meters) |
| **Color Attributes** | `colour` (basic OSM) | None (specify in style layer) | `facade_color`, `roof_color` (hex codes) |
| **Roof Shape** | None | None | `roof_shape` (flat, gabled, hipped, dome, etc.) |
| **Unique IDs** | False | False | **True** (z14+, enables `setFeatureState` interaction) |
| **Building Entrances** | None | None | Dedicated `building_entrance` layer |
| **Building Names** | None | None | Dedicated `building_label` layer |

### 3D Extrusion Style Example with Planet v4 Source:

```json
{
  "id": "3d-buildings-planet-v4",
  "type": "fill-extrusion",
  "source": "maptiler_planet_v4",
  "source-layer": "building",
  "paint": {
    "fill-extrusion-color": "#aaa",
    "fill-extrusion-height": ["get", "height"],
    "fill-extrusion-base": ["get", "height_min"],
    "fill-extrusion-opacity": 0.6
  }
}
```

### 3D Extrusion Style Example with Specialized Buildings Source:

```json
{
  "id": "3d-buildings-extrusion",
  "type": "fill-extrusion",
  "source": "buildings",
  "source-layer": "building",
  "paint": {
    "fill-extrusion-color": [
      "coalesce",
      ["get", "facade_color"],
      "#e0dfdf"
    ],
    "fill-extrusion-height": ["get", "height"],
    "fill-extrusion-base": ["get", "height_min"],
    "fill-extrusion-opacity": 0.9
  }
}
```
