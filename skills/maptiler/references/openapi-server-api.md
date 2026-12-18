<!-- Source: get_api_spec(service='server-api', endpoint='/') -->
<!-- Synced from maptiler-docs MCP (get_api_spec) -->

# MapTiler Server API (`server-api` v4.9.0)

- **Base URL:** `http://localhost:3650/api`
- **Matched Endpoints:** 26
- **Authentication:** `none` (`` in ``) — No authentication required by default.

## `GET /maps/{mapId}` — Embeddable HTML viewer

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}`

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.

**Responses:**
- `200` (text/html): OK
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/style.json` — Style JSON of the map

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/style.json`

Style JSON describing the map cartography. Can be used with various libraries to display a vector map (e.g. Mapbox GL JS, OpenLayers, ...).

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/sprite{scale}.{format}` — Map symbols (sprites)

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/sprite{scale}.{format}`

Map symbols (sprites) required to display the vector map.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required):

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/{tileSize}/{z}/{x}/{y}{scale}.{format}` — Raster XYZ tiles

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/{tileSize}/{z}/{x}/{y}{scale}.{format}`

Rasterized tiles (XYZ) of the map. Can be used with various libraries to display a raster map (e.g. Leaflet, OpenLayers, ...). It's usually better (if possible) to use the TileJSON rather than using the tile URL directly.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.
- `tileSize` (`string`, required):
- `z` (`integer`, required): Zoom level. Specifies the tile's zoom level. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `x` (`integer`, required): Column. Specifies the tile's column. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `y` (`integer`, required): Row. Specifies the tile's row. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required): The value depends on the Map settings.

**Responses:**
- `200` (image/png): Rasterized image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
- `400` (application/json): Out of bounds / Invalid format
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/{tileSize}/tiles.json` — TileJSON

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/{tileSize}/tiles.json`

TileJSON describing the metadata of the map as well as link to the XYZ tiles. Can be used with various libraries to display a raster map (e.g. Leaflet, OpenLayers, ...).

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.
- `tileSize` (`string`, required):

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/tiles` — OGC API - Tiles

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/tiles`

Tileset landing page of the rasterized tiles. Can be used in software supporting the OGC API - Tiles v1.0 specification.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/tileMatrixSet` — OGC API TileMatrixSets

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/tileMatrixSet`

Description of the tileset tile matrix sets according to the OGC Web API. This resource is linked from the OGC API - Tiles endpoint.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/WMTSCapabilities.xml` — WMTS Capabilities

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/WMTSCapabilities.xml`

WMTS Capabilities XML document describing the metadata of the map as well as link to the XYZ tiles. Can be used with various GIS software (e.g. QGIS) to display the map.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.

**Responses:**
- `200` (text/xml): OK
- `404` (application/json): The item does not exist

## `GET /WMTSCapabilities.xml` — WMTS Capabilities for all layers

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/WMTSCapabilities.xml`

WMTS Capabilities XML document describing the metadata of all map layers as well as link to the XYZ tiles. Can be used with various GIS software (e.g. QGIS) to display the map.

**Responses:**
- `200` (text/xml): OK
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/wms` — WMS Capabilities

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/wms`

WMS Capabilities XML document describing the metadata of the map. Can be used with various GIS software (e.g. QGIS) to display the map.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.

**Query Parameters:**
- `service` (`string`, required):
- `request` (`string`, required):

**Responses:**
- `200` (text/xml): OK
- `404` (application/json): The item does not exist

## `GET /maps/wms` — WMS Capabilities for all layers

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/maps/wms`

WMS capabilities XML document describing the metadata of all map layers. Can be used with various GIS software (e.g. QGIS) to display the map.

**Query Parameters:**
- `service` (`string`, required):
- `request` (`string`, required):

**Responses:**
- `200` (text/xml): OK
- `404` (application/json): The item does not exist

## `GET /maps/{mapId}/static/{lon},{lat},{zoom}/{width}x{height}{scale}.{format}` — Center-based image

- **Tags:** Static maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/static/{lon},{lat},{zoom}/{width}x{height}{scale}.{format}`

Generates a raster image based on the specified center and zoom level.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.
- `lon` (`number`, required): Longitude of the center of the image.
- `lat` (`number`, required): Latitude of the center of the image.
- `zoom` (`number`, required): Zoom level of the resulting image (can be fractional). (In the tile pyramid based on 512x512 tiles.)
- `width` (`integer`, required): Width of the image in pixels.
- `height` (`integer`, required): Height of the image in pixels.
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required): The value depends on the Map settings.

**Query Parameters:**
- `path` (`string`, optional): Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static maps in MapTiler Server](https://docs.maptiler.com/guides/self-hosting/map-server/static-maps-in-maptiler-server).
- `markers` (`string`, optional): Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static maps in MapTiler Server](https://docs.maptiler.com/guides/self-hosting/map-server/static-maps-in-maptiler-server).
- `attribution` (`string`, optional): Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
- `shortest` (`boolean`, optional): Draw the shortest paths, allow to cross the dateline.

**Responses:**
- `200` (image/png): Rasterized image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
- `400` (application/json): Out of bounds / Invalid format
- `404` (application/json): The item does not exist
- `414` (application/json): URI Too Long. Maximum allowed length is 8192 bytes.

## `GET /maps/{mapId}/static/{minx},{miny},{maxx},{maxy}/{width}x{height}{scale}.{format}` — Bounds-based image

- **Tags:** Static maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/static/{minx},{miny},{maxx},{maxy}/{width}x{height}{scale}.{format}`

Generates a raster image based on the given bounds.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.
- `minx` (`number`, required): Longitude of the left (west) edge.
- `miny` (`number`, required): Latitude of the bottom (south) edge.
- `maxx` (`number`, required): Longitude of the right (east) edge.
- `maxy` (`number`, required): Latitude of the top (north) edge.
- `width` (`integer`, required): Width of the image in pixels.
- `height` (`integer`, required): Height of the image in pixels.
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required): The value depends on the Map settings.

**Query Parameters:**
- `padding` (`number`, optional): Ensures the autofitted bounds or features are comfortably visible in the resulting area. E.g. use 0.1 to add 10% margin (at least) of the size to each side.
- `path` (`string`, optional): Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static maps in MapTiler Server](https://docs.maptiler.com/guides/self-hosting/map-server/static-maps-in-maptiler-server).
- `markers` (`string`, optional): Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static maps in MapTiler Server](https://docs.maptiler.com/guides/self-hosting/map-server/static-maps-in-maptiler-server).
- `attribution` (`string`, optional): Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
- `shortest` (`boolean`, optional): Draw the shortest paths, allow to cross the dateline.

**Responses:**
- `200` (image/png): Rasterized image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
- `400` (application/json): Out of bounds / Invalid format
- `404` (application/json): The item does not exist
- `414` (application/json): URI Too Long. Maximum allowed length is 8192 bytes.

## `GET /maps/{mapId}/static/auto/{width}x{height}{scale}.{format}` — Auto-fitted image

- **Tags:** Static maps
- **URL Format:** `http://localhost:3650/api/maps/{mapId}/static/auto/{width}x{height}{scale}.{format}`

Generates a raster image based on the given features. The area is calculated so that all the paths and markers given in query are visible.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See MapTiler Server Maps `http://localhost:3650/admin/`.
- `width` (`integer`, required): Width of the image in pixels.
- `height` (`integer`, required): Height of the image in pixels.
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required): The value depends on the Map settings.

**Query Parameters:**
- `padding` (`number`, optional): Ensures the autofitted bounds or features are comfortably visible in the resulting area. E.g. use 0.1 to add 10% margin (at least) of the size to each side.
- `path` (`string`, optional): Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static maps in MapTiler Server](https://docs.maptiler.com/guides/self-hosting/map-server/static-maps-in-maptiler-server).
- `markers` (`string`, optional): Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static maps in MapTiler Server](https://docs.maptiler.com/guides/self-hosting/map-server/static-maps-in-maptiler-server).
- `attribution` (`string`, optional): Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
- `shortest` (`boolean`, optional): Draw the shortest paths, allow to cross the dateline.

**Responses:**
- `200` (image/png): Rasterized image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
- `400` (application/json): Out of bounds / Invalid format
- `404` (application/json): The item does not exist
- `414` (application/json): URI Too Long. Maximum allowed length is 8192 bytes.

## `GET /tiles/{tilesId}` — Embeddable HTML viewer

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/tiles/{tilesId}`

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See MapTiler Server Tiles `http://localhost:3650/admin/tiles/`.

**Responses:**
- `200` (text/html): OK
- `404` (application/json): The item does not exist

## `GET /tiles/{tilesId}/{z}/{x}/{y}` — XYZ tiles

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/tiles/{tilesId}/{z}/{x}/{y}`

The individual tiles. Can be used with various libraries to display the tiles (e.g. Leaflet, OpenLayers, ...). It's usually better (if possible) to use the TileJSON rather than using the tile URL directly.

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See MapTiler Server Tiles `http://localhost:3650/admin/tiles/`.
- `z` (`integer`, required): Zoom level. Specifies the tile's zoom level. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `x` (`integer`, required): Column. Specifies the tile's column. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `y` (`integer`, required): Row. Specifies the tile's row. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)

**Responses:**
- `200` (application/x-protobuf): Tile in the tileset format: `application/x-protobuf` or `application/gzip` for vector tiles, `image/png`, `image/jpeg` or `image/webp` for raster tiles, and `application/vnd.quantized-mesh` for terrain.
- `204` (application/json): Tile not present -- presumed empty (empty response)
- `400` (application/json): Out of bounds
- `404` (application/json): The item does not exist

## `GET /tiles/{tilesId}/tiles.json` — TileJSON

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/tiles/{tilesId}/tiles.json`

TileJSON describing the metadata of the tiles as well as link to the XYZ tiles. Can be used with various libraries to display the tiles (e.g. Leaflet, OpenLayers, ...).

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See MapTiler Server Tiles `http://localhost:3650/admin/tiles/`.

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist

## `GET /tiles/{tilesId}/tiles` — OGC API - Tiles

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/tiles/{tilesId}/tiles`

Tileset landing page of the tiles. Can be used in software supporting the OGC API - Tiles v1.0 specification.

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See MapTiler Server Tiles `http://localhost:3650/admin/tiles/`.

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist

## `GET /tiles/{tilesId}/tileMatrixSet` — OGC API TileMatrixSets

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/tiles/{tilesId}/tileMatrixSet`

Description of the tileset tile matrix sets according to the OGC Web API. This resource is linked from the OGC API - Tiles endpoint.

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See MapTiler Server Tiles `http://localhost:3650/admin/tiles/`.

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist

## `GET /tiles/{tilesId}/WMTSCapabilities.xml` — WMTS Capabilities

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/tiles/{tilesId}/WMTSCapabilities.xml`

WMTS Capabilities XML document describing the metadata of the tiles as well as link to the XYZ tiles. Can be used with various GIS software (e.g. QGIS) to display the tiles.

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See MapTiler Server Tiles `http://localhost:3650/admin/tiles/`.

**Responses:**
- `200` (text/xml): OK
- `404` (application/json): The item does not exist

## `GET /geocoding/{query}.json` — Search by name (forward)

- **Tags:** Geocoding
- **URL Format:** `http://localhost:3650/api/geocoding/{query}.json`

Forward <a href="https://www.maptiler.com/cloud/geocoding/">geocoding (search by place name)</a>.

**Path Parameters:**
- `query` (`string`, required): Place name to search. You can also use bare [POI category](https://docs.maptiler.com/guides/location-services/geocoding-search/poi-category/) or mix it with a name to search for POIs of desired category, unless `poi` index is excluded.

**Query Parameters:**
- `bbox` (`array`, optional): A `[w, s, e, n]` bounding box array to use for limiting search results. Only features inside the provided bounding box will be included.
- `proximity` (`array | string`, optional): A `[lon, lat]` array to use for biasing search results or the string `ip` to do server-side IP based geolocation. Specify to prefer results close to a specific location - features closer to the proximity value will be given priority over those further from the proximity value.
- `language` (`array<string>`, optional): Prefer results in specific language specified as ISO 639-1 code. Only the first language code is used when prioritizing forward geocode results to be matched. If this query parameter is omited then Accept-Language HTTP header will be analyzed. If the parameter is provided but is empty then no language preference is made.
- `country` (`array<string>`, optional): Limit search to specific country/countries.
- `limit` (`integer`, optional): Maximum number of results. Default: 5 for forward geocoding, 1 for reverse geocoding. For reverse geocoding, limit > 1 requires exactly one `types` value and switches to a nearest-neighbour search (N closest features of that type within 1 km). Without limit, reverse geocoding returns a single best match per layer at the queried point
- `types` (`array<string>`, optional): Filter types of which features to return. If not specified, default configuration of API is used (see [PlaceTypeValues](#PlaceTypeValues) for the list). In case of reverse geocoding if just a single type is specified, then multiple nearby features of the single `type` can be returned, otherwise single feature for every specified type (or default types) can be returned - see also the [limit](#limit) parameter.
- `excludeTypes` (`boolean`, optional): Set to `true` to use all available feature types except those specified in `types`.
- `fuzzyMatch` (`boolean`, optional): Set to `false` to disable fuzzy search.
- `autocomplete` (`boolean`, optional): Set to `true` to use autocomplete, `false` to disable autocomplete.
- `worldview` (`string`, optional): Some of the geographical boundaries and names are disputed. When `worldview` option is selected, the Geocoding API responses will be aligned with the borders and names recognized by the selected country (e.g., US or Switzerland). This affects filtering by country, the context returned with the given feature and also some of the labels (e.g., Gulf of Mexico vs. Gulf of America). Special values include: `auto` - the worldview is determined by the location of the client, `default` - disputed areas are returned without country information, countries with disputed borders are returned without full geometry.

**Responses:**
- `200` (application/json): Search result represented as FeatureCollection where every item is represented as a GeoJSON Feature
- `400` (application/json): Query too long / Invalid parameters

## `GET /geocoding/{longitude},{latitude}.json` — Search by coordinates (reverse)

- **Tags:** Geocoding
- **URL Format:** `http://localhost:3650/api/geocoding/{longitude},{latitude}.json`

Reverse geocoding (search by coordinates).

**Path Parameters:**
- `longitude` (`number`, required):
- `latitude` (`number`, required):

**Query Parameters:**
- `language` (`array<string>`, optional): Prefer results in specific language specified as ISO 639-1 code. Only the first language code is used when prioritizing forward geocode results to be matched. If this query parameter is omited then Accept-Language HTTP header will be analyzed. If the parameter is provided but is empty then no language preference is made.
- `limit` (`integer`, optional): Maximum number of results. Default: 5 for forward geocoding, 1 for reverse geocoding. For reverse geocoding, limit > 1 requires exactly one `types` value and switches to a nearest-neighbour search (N closest features of that type within 1 km). Without limit, reverse geocoding returns a single best match per layer at the queried point
- `types` (`array<string>`, optional): Filter types of which features to return. If not specified, default configuration of API is used (see [PlaceTypeValues](#PlaceTypeValues) for the list). In case of reverse geocoding if just a single type is specified, then multiple nearby features of the single `type` can be returned, otherwise single feature for every specified type (or default types) can be returned - see also the [limit](#limit) parameter.
- `excludeTypes` (`boolean`, optional): Set to `true` to use all available feature types except those specified in `types`.
- `worldview` (`string`, optional): Some of the geographical boundaries and names are disputed. When `worldview` option is selected, the Geocoding API responses will be aligned with the borders and names recognized by the selected country (e.g., US or Switzerland). This affects filtering by country, the context returned with the given feature and also some of the labels (e.g., Gulf of Mexico vs. Gulf of America). Special values include: `auto` - the worldview is determined by the location of the client, `default` - disputed areas are returned without country information, countries with disputed borders are returned without full geometry.

**Responses:**
- `200` (application/json): Search result represented as FeatureCollection where every item is represented as a GeoJSON Feature
- `400` (application/json): Query too long / Invalid parameters

## `GET /geocoding/{id}.json` — Search by feature ID

- **Tags:** Geocoding
- **URL Format:** `http://localhost:3650/api/geocoding/{id}.json`

Search feature by its ID (`id`) as returned in forward or reverse geocoding response and return its full geometry. Note that the feature ID is not stable and it changes when the database is re-indexed.

**Path Parameters:**
- `id` (`string`, required): Feature ID (found in response of forward or reverse geocoding)

**Query Parameters:**
- `language` (`array<string>`, optional): Prefer results in specific language specified as ISO 639-1 code. Only the first language code is used when prioritizing forward geocode results to be matched. If this query parameter is omited then Accept-Language HTTP header will be analyzed. If the parameter is provided but is empty then no language preference is made.
- `worldview` (`string`, optional): Some of the geographical boundaries and names are disputed. When `worldview` option is selected, the Geocoding API responses will be aligned with the borders and names recognized by the selected country (e.g., US or Switzerland). This affects filtering by country, the context returned with the given feature and also some of the labels (e.g., Gulf of Mexico vs. Gulf of America). Special values include: `auto` - the worldview is determined by the location of the client, `default` - disputed areas are returned without country information, countries with disputed borders are returned without full geometry.

**Responses:**
- `200` (application/json): Search result represented as FeatureCollection where every item is represented as a GeoJSON Feature
- `400` (application/json): Query too long / Invalid parameters

## `GET /geocoding/{queries}.json` — Batch geocoding API

- **Tags:** Geocoding
- **URL Format:** `http://localhost:3650/api/geocoding/{queries}.json`

Perform geocoding of more than one request in a single API call. Check out the <a href="https://docs.maptiler.com/guides/geocoding/batch-geocoding-api/">Batch Geocoding guide</a> for an example.

**Path Parameters:**
- `queries` (`string`, required): Semicolon-separated list of queries. Semicolon `;` must be provided verbatim and not be URL-encoded. Each query may be forward, reverse or by feature ID. Maximum of 50 queries are supported.

**Query Parameters:**
- `bbox` (`array`, optional): A `[w, s, e, n]` bounding box array to use for limiting search results. Only features inside the provided bounding box will be included.
- `proximity` (`array | string`, optional): A `[lon, lat]` array to use for biasing search results or the string `ip` to do server-side IP based geolocation. Specify to prefer results close to a specific location - features closer to the proximity value will be given priority over those further from the proximity value.
- `language` (`array<string>`, optional): Prefer results in specific language specified as ISO 639-1 code. Only the first language code is used when prioritizing forward geocode results to be matched. If this query parameter is omited then Accept-Language HTTP header will be analyzed. If the parameter is provided but is empty then no language preference is made.
- `country` (`array<string>`, optional): Limit search to specific country/countries.
- `limit` (`integer`, optional): Maximum number of results. Default: 5 for forward geocoding, 1 for reverse geocoding. For reverse geocoding, limit > 1 requires exactly one `types` value and switches to a nearest-neighbour search (N closest features of that type within 1 km). Without limit, reverse geocoding returns a single best match per layer at the queried point
- `types` (`array<string>`, optional): Filter types of which features to return. If not specified, default configuration of API is used (see [PlaceTypeValues](#PlaceTypeValues) for the list). In case of reverse geocoding if just a single type is specified, then multiple nearby features of the single `type` can be returned, otherwise single feature for every specified type (or default types) can be returned - see also the [limit](#limit) parameter.
- `excludeTypes` (`boolean`, optional): Set to `true` to use all available feature types except those specified in `types`.
- `fuzzyMatch` (`boolean`, optional): Set to `false` to disable fuzzy search.
- `autocomplete` (`boolean`, optional): Set to `true` to use autocomplete, `false` to disable autocomplete.
- `worldview` (`string`, optional): Some of the geographical boundaries and names are disputed. When `worldview` option is selected, the Geocoding API responses will be aligned with the borders and names recognized by the selected country (e.g., US or Switzerland). This affects filtering by country, the context returned with the given feature and also some of the labels (e.g., Gulf of Mexico vs. Gulf of America). Special values include: `auto` - the worldview is determined by the location of the client, `default` - disputed areas are returned without country information, countries with disputed borders are returned without full geometry.

**Responses:**
- `200` (application/json): Array of geocoding results where items are matching order of queries in the request. Every result is represented as FeatureCollection where every item is represented as a GeoJSON Feature
- `400` (application/json): Query too long / Invalid parameters

## `GET /fonts/{fontstack}/{start}-{end}.pbf` — Font glyphs

- **Tags:** Other
- **URL Format:** `http://localhost:3650/api/fonts/{fontstack}/{start}-{end}.pbf`

Generates the glyphs for the requested fonts. Used when displaying vector maps.

**Path Parameters:**
- `fontstack` (`string`, required): Font name, or more comma-separated names.
- `start` (`integer`, required): Start of the glyph range.
- `end` (`integer`, required): End of the glyph range (last glyph index).

**Responses:**
- `200` (application/x-protobuf): OK
- `400` (application/json): Invalid glyph range

## `GET /ogc/conformance` — OGC API conformance classes

- **Tags:** Other
- **URL Format:** `http://localhost:3650/api/ogc/conformance`

Declaration of the implemented conformance classes.

**Responses:**
- `200` (application/json): OK
- `404` (application/json): The item does not exist
