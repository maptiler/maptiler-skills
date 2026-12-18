<!-- Source: get_api_spec(service='cloud-api', endpoint='/') -->
<!-- Synced from maptiler-docs MCP (get_api_spec) -->

# MapTiler API reference (`cloud-api` v1.0)

- **Base URL:** `https://api.maptiler.com`
- **Matched Endpoints:** 34
- **Authentication:** `apiKey` (`key` in `query`) — MapTiler API key. Required for authentication. [Get an API key](https://cloud.maptiler.com/account/keys/).

## `GET /maps/{mapId}/` — Embeddable HTML viewer

- **Tags:** Maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/?key=YOUR_MAPTILER_API_KEY`

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (text/html): HTML page with an interactive viewer of the map.

## `GET /maps/{mapId}/style.json` — Style JSON of the map

- **Tags:** Maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/style.json?key=YOUR_MAPTILER_API_KEY`

Style JSON describing the map cartography. Can be used with various libraries to display a vector map (e.g. Mapbox GL JS, OpenLayers, ...).

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Style JSON of the map.

## `GET /maps/{mapId}/sprite{scale}.{format}` — Map symbols (sprites)

- **Tags:** Maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/sprite{scale}.{format}?key=YOUR_MAPTILER_API_KEY`
- **Deprecated:** `true`

Map symbols (sprites) required to display the vector map. <br><b>Deprecated:</b> use <a href="https://docs.maptiler.com/cloud/api/other/GET/sprites/{spriteId}/sprite{scale}.{format}">Sprites API</a>.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)
- `scale` (`string`, required):
- `format` (`string`, required):

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Sprite image or sprite index, depending on the requested `format`: `image/png` for `png`, `application/json` for `json`.

## `GET /maps/{mapId}/{tileSize/}/{z}/{x}/{y}{scale}.{format}` — Raster XYZ tiles

- **Tags:** Maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/{tileSize/}/{z}/{x}/{y}{scale}.{format}?key=YOUR_MAPTILER_API_KEY`

Rasterized tiles (XYZ) of the map. Can be used with various libraries to display a raster map (e.g. Leaflet, OpenLayers, ...). It's usually better (if possible) to use the TileJSON rather than using the tile URL directly.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)
- `tileSize/` (`string`, required):
- `z` (`integer`, required): Zoom level. Specifies the tile's zoom level. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `x` (`integer`, required): Column. Specifies the tile's column. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `y` (`integer`, required): Row. Specifies the tile's row. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required):

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (image/png): Rasterized map tile. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, `image/webp` for `webp`, and `image/ktx2` for `basis`.
- `400` (application/json): Out of bounds / Invalid format

## `GET /maps/{mapId}/{tileSize/}/tiles.json` — TileJSON

- **Tags:** Maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/{tileSize/}/tiles.json?key=YOUR_MAPTILER_API_KEY`

TileJSON describing the metadata of the map as well as link to the XYZ tiles. Can be used with various libraries to display a raster map (e.g. Leaflet, OpenLayers, ...).

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)
- `tileSize/` (`string`, required):

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): TileJSON of the map.

## `GET /maps/{mapId}/tiles` — OGC API - Tiles

- **Tags:** Maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/tiles?key=YOUR_MAPTILER_API_KEY`

Tileset landing page of the rasterized tiles. Can be used in software supporting the OGC API - Tiles v1.0 specification.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): OGC API - Tiles tileset landing page of the rasterized map tiles.

## `GET /maps/{mapId}/tileMatrixSet` — OGC API TileMatrixSets

- **Tags:** Maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/tileMatrixSet?key=YOUR_MAPTILER_API_KEY`

Description of the tileset tile matrix sets according to the OGC Web API. This resource is linked from the OGC API - Tiles endpoint.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Tile matrix sets of the rasterized map tiles.

## `GET /maps/{mapId}/WMTSCapabilities.xml` — WMTS Capabilities

- **Tags:** Maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/WMTSCapabilities.xml?key=YOUR_MAPTILER_API_KEY`

WMTS Capabilities XML document describing the metadata of the map as well as link to the XYZ tiles. Can be used with various GIS software (e.g. QGIS) to display the map.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (text/xml): WMTS Capabilities XML document of the map.

## `GET /maps/{mapId}/static/{lon},{lat},{zoom}/{width}x{height}{scale}.{format}` — Center-based image

- **Tags:** Static maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/static/{lon},{lat},{zoom}/{width}x{height}{scale}.{format}?key=YOUR_MAPTILER_API_KEY`

Generates a raster image based on the specified center and zoom level.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)
- `lon` (`number`, required): Longitude of the center of the image.
- `lat` (`number`, required): Latitude of the center of the image.
- `zoom` (`number`, required): Zoom level of the resulting image (can be fractional). (In the tile pyramid based on 512x512 tiles.)
- `width` (`integer`, required): Width of the image in pixels.
- `height` (`integer`, required): Height of the image in pixels.
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required):

**Query Parameters:**
- `path` (`string`, optional): Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static map with lines or polygons](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-lines/).
- `markers` (`string`, optional): Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static map with markers](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-markers/).
- `latlng` (`boolean`, optional): Use [latitude, longitude] order for coordinates instead of [longitude, latitude].
- `attribution` (`string`, optional): Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
- `fill` (`string`, optional): Color to use as a fill when drawing polygons. Deprecated, use "path" instead.
- `stroke` (`string`, optional): Color to use as a stroke when drawing polygons. Deprecated, use "path" instead.
- `width` (`number`, optional): Width of the stroke line when drawing polygons (in pixels). Deprecated, use "path" instead.
- `encodedpath` (`string`, optional): Path in [Google Encoded Polyline Format](https://developers.google.com/maps/documentation/utilities/polylinealgorithm). Deprecated, use "path" instead.
- `shortest` (`boolean`, optional): Draw the shortest paths, allow to cross the dateline.
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (image/png): Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
- `400` (application/json): Out of bounds / Invalid format / Invalid image size
- `403` (application/json): Key is missing, invalid or restricted
- `404` (application/json): The item does not exist
- `414` (application/json): URI Too Long. Maximum allowed length is 8192 bytes.

## `GET /maps/{mapId}/static/{minx},{miny},{maxx},{maxy}/{width}x{height}{scale}.{format}` — Bounds-based image

- **Tags:** Static maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/static/{minx},{miny},{maxx},{maxy}/{width}x{height}{scale}.{format}?key=YOUR_MAPTILER_API_KEY`

Generates a raster image based on the given bounds.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)
- `minx` (`number`, required): Longitude of the left (west) edge.
- `miny` (`number`, required): Latitude of the bottom (south) edge.
- `maxx` (`number`, required): Longitude of the right (east) edge.
- `maxy` (`number`, required): Latitude of the top (north) edge.
- `width` (`integer`, required): Width of the image in pixels.
- `height` (`integer`, required): Height of the image in pixels.
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required):

**Query Parameters:**
- `padding` (`number`, optional): Ensures the autofitted bounds or features are comfortably visible in the resulting area. E.g. use 0.1 to add 10% margin (at least) of the size to each side.
- `path` (`string`, optional): Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static map with lines or polygons](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-lines/).
- `markers` (`string`, optional): Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static map with markers](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-markers/).
- `latlng` (`boolean`, optional): Use [latitude, longitude] order for coordinates instead of [longitude, latitude].
- `attribution` (`string`, optional): Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
- `fill` (`string`, optional): Color to use as a fill when drawing polygons. Deprecated, use "path" instead.
- `stroke` (`string`, optional): Color to use as a stroke when drawing polygons. Deprecated, use "path" instead.
- `width` (`number`, optional): Width of the stroke line when drawing polygons (in pixels). Deprecated, use "path" instead.
- `encodedpath` (`string`, optional): Path in [Google Encoded Polyline Format](https://developers.google.com/maps/documentation/utilities/polylinealgorithm). Deprecated, use "path" instead.
- `shortest` (`boolean`, optional): Draw the shortest paths, allow to cross the dateline.
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (image/png): Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
- `400` (application/json): Out of bounds / Invalid format / Invalid image size
- `403` (application/json): Key is missing, invalid or restricted
- `404` (application/json): The item does not exist
- `414` (application/json): URI Too Long. Maximum allowed length is 8192 bytes.

## `GET /maps/{mapId}/static/auto/{width}x{height}{scale}.{format}` — Auto-fitted image

- **Tags:** Static maps
- **URL Format:** `https://api.maptiler.com/maps/{mapId}/static/auto/{width}x{height}{scale}.{format}?key=YOUR_MAPTILER_API_KEY`

Generates a raster image based on the given features. The area is calculated so that all the paths and markers given in query are visible.

**Path Parameters:**
- `mapId` (`string`, required): Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/). (example: `streets-v4`)
- `width` (`integer`, required): Width of the image in pixels.
- `height` (`integer`, required): Height of the image in pixels.
- `scale` (`string`, required): Use "@2x" to get "retina"/HiDPI image.
- `format` (`string`, required):

**Query Parameters:**
- `padding` (`number`, optional): Ensures the autofitted bounds or features are comfortably visible in the resulting area. E.g. use 0.1 to add 10% margin (at least) of the size to each side.
- `path` (`string`, optional): Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static map with lines or polygons](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-lines/).
- `markers` (`string`, optional): Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static map with markers](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-markers/).
- `latlng` (`boolean`, optional): Use [latitude, longitude] order for coordinates instead of [longitude, latitude].
- `attribution` (`string`, optional): Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
- `fill` (`string`, optional): Color to use as a fill when drawing polygons. Deprecated, use "path" instead.
- `stroke` (`string`, optional): Color to use as a stroke when drawing polygons. Deprecated, use "path" instead.
- `width` (`number`, optional): Width of the stroke line when drawing polygons (in pixels). Deprecated, use "path" instead.
- `encodedpath` (`string`, optional): Path in [Google Encoded Polyline Format](https://developers.google.com/maps/documentation/utilities/polylinealgorithm). Deprecated, use "path" instead.
- `shortest` (`boolean`, optional): Draw the shortest paths, allow to cross the dateline.
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (image/png): Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
- `400` (application/json): Out of bounds / Invalid format / Invalid image size
- `403` (application/json): Key is missing, invalid or restricted
- `404` (application/json): The item does not exist
- `414` (application/json): URI Too Long. Maximum allowed length is 8192 bytes.

## `GET /tiles/{tilesId}/` — Embeddable HTML viewer

- **Tags:** Tiles
- **URL Format:** `https://api.maptiler.com/tiles/{tilesId}/?key=YOUR_MAPTILER_API_KEY`

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See [MapTiler Tiles](https://cloud.maptiler.com/tiles/). (example: `satellite-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (text/html): HTML page with an interactive viewer of the tileset.

## `GET /tiles/{tilesId}/{z}/{x}/{y}` — XYZ tiles

- **Tags:** Tiles
- **URL Format:** `https://api.maptiler.com/tiles/{tilesId}/{z}/{x}/{y}?key=YOUR_MAPTILER_API_KEY`

The individual tiles. Can be used with various libraries to display the tiles (e.g. Leaflet, OpenLayers, ...). It's usually better (if possible) to use the TileJSON rather than using the tile URL directly.

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See [MapTiler Tiles](https://cloud.maptiler.com/tiles/). (example: `satellite-v4`)
- `z` (`integer`, required): Zoom level. Specifies the tile's zoom level. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `x` (`integer`, required): Column. Specifies the tile's column. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `y` (`integer`, required): Row. Specifies the tile's row. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/x-protobuf): Tile of the tileset. The content type depends on the tileset format: `application/x-protobuf` for vector tiles, `image/png`, `image/jpeg` or `image/webp` for raster tiles, and `application/vnd.quantized-mesh` for terrain.
- `204` (application/json): Tile not present -- presumed empty (empty response)
- `400` (application/json): Out of bounds
- `403` (application/json): Key is missing, invalid or restricted
- `404` (application/json): The item does not exist

## `GET /tiles/{tilesId}/tiles.json` — TileJSON

- **Tags:** Tiles
- **URL Format:** `https://api.maptiler.com/tiles/{tilesId}/tiles.json?key=YOUR_MAPTILER_API_KEY`

TileJSON describing the metadata of the tiles as well as link to the XYZ tiles. Can be used with various libraries to display the tiles (e.g. Leaflet, OpenLayers, ...).

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See [MapTiler Tiles](https://cloud.maptiler.com/tiles/). (example: `satellite-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): TileJSON of the tileset.

## `GET /tiles/{tilesId}/tiles` — OGC API - Tiles

- **Tags:** Tiles
- **URL Format:** `https://api.maptiler.com/tiles/{tilesId}/tiles?key=YOUR_MAPTILER_API_KEY`

Tileset landing page of the tiles. Can be used in software supporting the OGC API - Tiles v1.0 specification.

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See [MapTiler Tiles](https://cloud.maptiler.com/tiles/). (example: `satellite-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): OGC API - Tiles tileset landing page of the tiles.

## `GET /tiles/{tilesId}/tileMatrixSet` — OGC API TileMatrixSets

- **Tags:** Tiles
- **URL Format:** `https://api.maptiler.com/tiles/{tilesId}/tileMatrixSet?key=YOUR_MAPTILER_API_KEY`

Description of the tileset tile matrix sets according to the OGC Web API. This resource is linked from the OGC API - Tiles endpoint.

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See [MapTiler Tiles](https://cloud.maptiler.com/tiles/). (example: `satellite-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Tile matrix sets of the tiles.

## `GET /tiles/{tilesId}/WMTSCapabilities.xml` — WMTS Capabilities

- **Tags:** Tiles
- **URL Format:** `https://api.maptiler.com/tiles/{tilesId}/WMTSCapabilities.xml?key=YOUR_MAPTILER_API_KEY`

WMTS Capabilities XML document describing the metadata of the tiles as well as link to the XYZ tiles. Can be used with various GIS software (e.g. QGIS) to display the tiles.

**Path Parameters:**
- `tilesId` (`string`, required): Identifier of the tiles. See [MapTiler Tiles](https://cloud.maptiler.com/tiles/). (example: `satellite-v4`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (text/xml): WMTS Capabilities XML document of the tileset.

## `GET /data/{dataId}/features.json` — GeoJSON

- **Tags:** Data
- **URL Format:** `https://api.maptiler.com/data/{dataId}/features.json?key=YOUR_MAPTILER_API_KEY`

GeoJSON containing the vector features.

**Path Parameters:**
- `dataId` (`string`, required): Identifier of the data. See [MapTiler Datasets](https://cloud.maptiler.com/data/).

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): GeoJSON FeatureCollection with the features of the dataset.

## `GET /images/{imageId}/image.json` — ImageJSON

- **Tags:** Images
- **URL Format:** `https://api.maptiler.com/images/{imageId}/image.json?key=YOUR_MAPTILER_API_KEY`

JSON describing the metadata of the image. Can be used with MapTiler SDK to display the image.

**Path Parameters:**
- `imageId` (`string`, required): Identifier of the image.

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Metadata of the image.

## `GET /images/{imageId}/{z}/{x}/{y}` — XYZ tiles

- **Tags:** Images
- **URL Format:** `https://api.maptiler.com/images/{imageId}/{z}/{x}/{y}?key=YOUR_MAPTILER_API_KEY`

The individual tiles. Can be used with various libraries to display the image. It's better to use the ImageJSON with MapTiler SDK rather than using the tile URL directly.

**Path Parameters:**
- `imageId` (`string`, required): Identifier of the image.
- `z` (`integer`, required): Zoom level. Specifies the tile's zoom level. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `x` (`integer`, required): Column. Specifies the tile's column. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
- `y` (`integer`, required): Row. Specifies the tile's row. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (image/png): Tile of the image. The content type depends on the format of the image: `image/png`, `image/jpeg` or `image/webp`.
- `204` (application/json): Tile not present -- presumed empty (empty response)
- `400` (application/json): Out of bounds
- `403` (application/json): Key is missing, invalid or restricted
- `404` (application/json): The item does not exist

## `GET /geocoding/{query}.json` — Search by name (forward)

- **Tags:** Geocoding
- **URL Format:** `https://api.maptiler.com/geocoding/{query}.json?key=YOUR_MAPTILER_API_KEY`

Forward <a href="https://www.maptiler.com/cloud/geocoding/">geocoding (search by place name)</a>.

**Path Parameters:**
- `query` (`string`, required): Place name to search. You can also use bare [POI category](https://docs.maptiler.com/guides/location-services/geocoding-search/poi-category/) or mix it with a name to search for POIs of desired category, unless `poi` index is excluded.

**Query Parameters:**
- `bbox` (`array`, optional): A `[w, s, e, n]` bounding box array to use for limiting search results. Only features inside the provided bounding box will be included. (example: `5.9559,45.818,10.4921,47.8084`)
- `proximity` (`array | string`, optional): A `[lon, lat]` array to use for biasing search results or the string `ip` to do server-side IP based geolocation. Specify to prefer results close to a specific location - features closer to the proximity value will be given priority over those further from the proximity value. (example: `8.528509,47.3774434`)
- `language` (`array<string>`, optional): Prefer results in specific language specified as ISO 639-1 code. Only the first language code is used when prioritizing forward geocode results to be matched. If this query parameter is omited then Accept-Language HTTP header will be analyzed. If the parameter is provided but is empty then no language preference is made. (example: `de,en`)
- `country` (`array<string>`, optional): Limit search to specific country/countries. (example: `sk,cz`)
- `limit` (`integer`, optional): Maximum number of results. Default: 5 for forward geocoding, 1 for reverse geocoding. For reverse geocoding, limit > 1 requires exactly one `types` value and switches to a nearest-neighbour search (N closest features of that type within 1 km). Without limit, reverse geocoding returns a single best match per layer at the queried point
- `types` (`array<string>`, optional): Filter types of which features to return. If not specified, default configuration of API is used (see [PlaceTypeValues](https://docs.maptiler.com/cloud/api/geocoding/#PlaceTypeValues) for the list). In case of reverse geocoding if just a single type is specified, then multiple nearby features of the single `type` can be returned, otherwise single feature for every specified type (or default types) can be returned - see also the [limit](#limit) parameter.
- `excludeTypes` (`boolean`, optional): Set to `true` to use all available feature types except those specified in `types`.
- `fuzzyMatch` (`boolean`, optional): Set to `false` to disable fuzzy search.
- `autocomplete` (`boolean`, optional): Set to `true` to use autocomplete, `false` to disable autocomplete.
- `worldview` (`string`, optional): Some of the geographical boundaries and names are disputed. When `worldview` option is selected, the Geocoding API responses will be aligned with the borders and names recognized by the selected country (e.g., US or Switzerland). This affects filtering by country, the context returned with the given feature and also some of the labels (e.g., Gulf of Mexico vs. Gulf of America). Special values include: `auto` - the worldview is determined by the location of the client, `default` - disputed areas are returned without country information, countries with disputed borders are returned without full geometry. (example: `ch`)
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Search result represented as FeatureCollection where every item is represented as a GeoJSON Feature
- `400` (application/json): Query too long / Invalid parameters
- `403` (application/json): Key is missing, invalid or restricted

## `GET /geocoding/{longitude},{latitude}.json` — Search by coordinates (reverse)

- **Tags:** Geocoding
- **URL Format:** `https://api.maptiler.com/geocoding/{longitude},{latitude}.json?key=YOUR_MAPTILER_API_KEY`

Reverse geocoding (search by coordinates).

**Path Parameters:**
- `longitude` (`number`, required):  (example: `8.528509`)
- `latitude` (`number`, required):  (example: `47.3774434`)

**Query Parameters:**
- `language` (`array<string>`, optional): Prefer results in specific language specified as ISO 639-1 code. Only the first language code is used when prioritizing forward geocode results to be matched. If this query parameter is omited then Accept-Language HTTP header will be analyzed. If the parameter is provided but is empty then no language preference is made. (example: `de,en`)
- `limit` (`integer`, optional): Maximum number of results. Default: 5 for forward geocoding, 1 for reverse geocoding. For reverse geocoding, limit > 1 requires exactly one `types` value and switches to a nearest-neighbour search (N closest features of that type within 1 km). Without limit, reverse geocoding returns a single best match per layer at the queried point
- `types` (`array<string>`, optional): Filter types of which features to return. If not specified, default configuration of API is used (see [PlaceTypeValues](https://docs.maptiler.com/cloud/api/geocoding/#PlaceTypeValues) for the list). In case of reverse geocoding if just a single type is specified, then multiple nearby features of the single `type` can be returned, otherwise single feature for every specified type (or default types) can be returned - see also the [limit](#limit) parameter.
- `excludeTypes` (`boolean`, optional): Set to `true` to use all available feature types except those specified in `types`.
- `worldview` (`string`, optional): Some of the geographical boundaries and names are disputed. When `worldview` option is selected, the Geocoding API responses will be aligned with the borders and names recognized by the selected country (e.g., US or Switzerland). This affects filtering by country, the context returned with the given feature and also some of the labels (e.g., Gulf of Mexico vs. Gulf of America). Special values include: `auto` - the worldview is determined by the location of the client, `default` - disputed areas are returned without country information, countries with disputed borders are returned without full geometry. (example: `ch`)
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Search result represented as FeatureCollection where every item is represented as a GeoJSON Feature
- `400` (application/json): Query too long / Invalid parameters
- `403` (application/json): Key is missing, invalid or restricted

## `GET /geocoding/{id}.json` — Search by feature ID

- **Tags:** Geocoding
- **URL Format:** `https://api.maptiler.com/geocoding/{id}.json?key=YOUR_MAPTILER_API_KEY`

Search feature by its ID (`id`) as returned in forward or reverse geocoding response and return its full geometry. Note that the feature ID is not stable and it changes when the database is re-indexed.

**Path Parameters:**
- `id` (`string`, required): Feature ID (found in response of forward or reverse geocoding) (example: `country.26561650`)

**Query Parameters:**
- `language` (`array<string>`, optional): Prefer results in specific language specified as ISO 639-1 code. Only the first language code is used when prioritizing forward geocode results to be matched. If this query parameter is omited then Accept-Language HTTP header will be analyzed. If the parameter is provided but is empty then no language preference is made. (example: `de,en`)
- `worldview` (`string`, optional): Some of the geographical boundaries and names are disputed. When `worldview` option is selected, the Geocoding API responses will be aligned with the borders and names recognized by the selected country (e.g., US or Switzerland). This affects filtering by country, the context returned with the given feature and also some of the labels (e.g., Gulf of Mexico vs. Gulf of America). Special values include: `auto` - the worldview is determined by the location of the client, `default` - disputed areas are returned without country information, countries with disputed borders are returned without full geometry. (example: `ch`)
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Search result represented as FeatureCollection where every item is represented as a GeoJSON Feature
- `400` (application/json): Query too long / Invalid parameters
- `403` (application/json): Key is missing, invalid or restricted

## `GET /geocoding/{queries}.json` — Batch geocoding API

- **Tags:** Geocoding
- **URL Format:** `https://api.maptiler.com/geocoding/{queries}.json?key=YOUR_MAPTILER_API_KEY`

Perform geocoding of more than one request in a single API call. Check out the <a href="https://docs.maptiler.com/guides/geocoding/batch-geocoding-api/">Batch Geocoding guide</a> for an example.

**Path Parameters:**
- `queries` (`string`, required): Semicolon-separated list of queries. Semicolon `;` must be provided verbatim and not be URL-encoded. Each query may be forward, reverse or by feature ID. Maximum of 50 queries are supported. (example: `Paris;Berlin`)

**Query Parameters:**
- `bbox` (`array`, optional): A `[w, s, e, n]` bounding box array to use for limiting search results. Only features inside the provided bounding box will be included. (example: `5.9559,45.818,10.4921,47.8084`)
- `proximity` (`array | string`, optional): A `[lon, lat]` array to use for biasing search results or the string `ip` to do server-side IP based geolocation. Specify to prefer results close to a specific location - features closer to the proximity value will be given priority over those further from the proximity value. (example: `8.528509,47.3774434`)
- `language` (`array<string>`, optional): Prefer results in specific language specified as ISO 639-1 code. Only the first language code is used when prioritizing forward geocode results to be matched. If this query parameter is omited then Accept-Language HTTP header will be analyzed. If the parameter is provided but is empty then no language preference is made. (example: `de,en`)
- `country` (`array<string>`, optional): Limit search to specific country/countries. (example: `sk,cz`)
- `limit` (`integer`, optional): Maximum number of results. Default: 5 for forward geocoding, 1 for reverse geocoding. For reverse geocoding, limit > 1 requires exactly one `types` value and switches to a nearest-neighbour search (N closest features of that type within 1 km). Without limit, reverse geocoding returns a single best match per layer at the queried point
- `types` (`array<string>`, optional): Filter types of which features to return. If not specified, default configuration of API is used (see [PlaceTypeValues](https://docs.maptiler.com/cloud/api/geocoding/#PlaceTypeValues) for the list). In case of reverse geocoding if just a single type is specified, then multiple nearby features of the single `type` can be returned, otherwise single feature for every specified type (or default types) can be returned - see also the [limit](#limit) parameter.
- `excludeTypes` (`boolean`, optional): Set to `true` to use all available feature types except those specified in `types`.
- `fuzzyMatch` (`boolean`, optional): Set to `false` to disable fuzzy search.
- `autocomplete` (`boolean`, optional): Set to `true` to use autocomplete, `false` to disable autocomplete.
- `worldview` (`string`, optional): Some of the geographical boundaries and names are disputed. When `worldview` option is selected, the Geocoding API responses will be aligned with the borders and names recognized by the selected country (e.g., US or Switzerland). This affects filtering by country, the context returned with the given feature and also some of the labels (e.g., Gulf of Mexico vs. Gulf of America). Special values include: `auto` - the worldview is determined by the location of the client, `default` - disputed areas are returned without country information, countries with disputed borders are returned without full geometry. (example: `ch`)
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Array of geocoding results where items are matching order of queries in the request. Every result is represented as FeatureCollection where every item is represented as a GeoJSON Feature
- `400` (application/json): Query too long / Invalid parameters
- `403` (application/json): Key is missing, invalid or restricted

## `GET /geolocation/ip.json` — IP Geolocation

- **Tags:** Geolocation
- **URL Format:** `https://api.maptiler.com/geolocation/ip.json?key=YOUR_MAPTILER_API_KEY`

Obtain information about visitor's location based on IP address of the incoming request.

**Query Parameters:**
- `elevation` (`boolean`, optional): Include elevation (in meters) in the results.
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Location of the client based on the IP address of the request.
- `403` (application/json): Key is missing, invalid or restricted

## `GET /coordinates/search/{query}.json` — Search coordinate systems

- **Tags:** Coordinates
- **URL Format:** `https://api.maptiler.com/coordinates/search/{query}.json?key=YOUR_MAPTILER_API_KEY`

**Path Parameters:**
- `query` (`string`, required): Query string used to search the catalog. It accepts plain terms such as names of locations and key:value pairs for filtering.  Following parameter values can be used: - kind     - \* (All kinds)     - CRS (All coordinate reference systems - default)         - CRS-PROJCRS (Projected coordinate systems)         - CRS-GEOGCRS (Geodetic coordinate systems)         - CRS-GEOG3DCRS (Geodetic 3D coordinate systems)         - CRS-GCENCRS (Geocentric coordinate systems)         - CRS-VERTCRS (Vertical coordinate systems)         - CRS-ENGCRS (Engineering coordinate systems)         - CRS-COMPOUNDCRS (Compound coordinate systems)         - CRS-DRVDCRS (Derived coordinate systems)     - COORDOP (All operations)         - COORDOP-COPTRAN (Transformations)         - COORDOP-COPCONO (Compound operations)         - COORDOP-POIMOTO (Point motion operations)         - COORDOP-COPCON (Conversions)     - DATUM (All datums)         - DATUM-VERTDAT (Vertical datums)         - DATUM-ENGDAT (Engineering datums)         - DATUM-GEODDAT (Geodetic datums)         - DATUM-DYNGEODDA (Dynamic geodetic datums)         - DATUM-ENSEMDAT (Ensemble datum)     - ELLIPSOID (Ellipsoid)     - PRIMEM (Prime meridian)     - METHOD (Method / Projection)     - CS (Coordinate systems)         - CS-VERTCS (Vertical coordinate system)         - CS-SPHERCS (Spherical coordinate system)         - CS-CARTESCS (Cartesian coordinate system)         - CS-ELLIPCS (Ellipsoidal coordinate system)         - CS-AFFINE (Affine coordinate system)         - CS-ORDINAL (Ordinal coordinate system)     - AXIS (Axis)     - AREA (Area)     - UNIT (Unit)         - UNIT-ANGUNIT (Angle unit)         - UNIT-SCALEUNIT (Scale unit)         - UNIT-LENUNIT (Length unit)         - UNIT-TIMEUNIT (Time unit) - code     - Full code of the resource - trans     - Code of the transformation - deprecated     - \* (Both active and deprecated)     - 0 (active only - default)     - 1 (deprecated only)

**Query Parameters:**
- `limit` (`integer`, optional): Maximum number of results returned
- `offset` (`integer`, optional): The starting position of returned list of results
- `transformations` (`boolean`, optional): Show detailed transformations for each CRS
- `exports` (`boolean`, optional): Show exports in WKT and Proj4 notations
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Coordinate systems matching the query.

## `GET /coordinates/transform/{coordinates}.json` — Transform coordinates

- **Tags:** Coordinates
- **URL Format:** `https://api.maptiler.com/coordinates/transform/{coordinates}.json?key=YOUR_MAPTILER_API_KEY`

**Path Parameters:**
- `coordinates` (`string`, required): List of coordinate pairs seperated by `;` delimeter (Max 50 pairs). (example: `17,50;17,50,300`)

**Query Parameters:**
- `s_srs` (`integer`, optional): Source CRS
- `t_srs` (`integer`, optional): Target CRS
- `ops` (`string`, optional): List of codes of operations seperated by a | (pipe) operator (example: `1623`)
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Transformed coordinates.

## `GET /elevation/{locations}.json` — Get elevation

- **Tags:** Elevation
- **URL Format:** `https://api.maptiler.com/elevation/{locations}.json?key=YOUR_MAPTILER_API_KEY`

Get the elevation at given locations. If <i>unit</i> is omitted, elevation values are in meters.

**Path Parameters:**
- `locations` (`string`, required): List of `lng,lat` WGS 84 positions seperated by `;` delimeter (Max 50 positions). Longitude values must be `> -180 < 180`. Latitudes must be `>= -85 <= 85`. (example: `17,50;-133.5,58.39`)

**Query Parameters:**
- `unit` (`string`, optional): Unit of the elevation.
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Elevation of the requested locations.
- `400` (application/json): Out of bounds

## `GET /weather/latest.json` — Weather catalog

- **Tags:** Weather
- **URL Format:** `https://api.maptiler.com/weather/latest.json?key=YOUR_MAPTILER_API_KEY`

List current weather-related variables, their metadata and individual keyframes

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Catalog of the available weather variables.
- `403` (application/json): Key is missing, invalid or restricted

## `GET /sprites/{spriteId}/sprite{scale}.{format}` — Sprites (icon sets)

- **Tags:** Other
- **URL Format:** `https://api.maptiler.com/sprites/{spriteId}/sprite{scale}.{format}?key=YOUR_MAPTILER_API_KEY`

Map icons (sprites) used to display the vector map.

**Path Parameters:**
- `spriteId` (`string`, required): Identifier of the sprite.
- `scale` (`string`, required):
- `format` (`string`, required):

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Sprite image or sprite index, depending on the requested `format`: `image/png` for `png`, `application/json` for `json`.

## `GET /fonts/{fontstack}/{start}-{end}.pbf` — Fonts (glyphs)

- **Tags:** Other
- **URL Format:** `https://api.maptiler.com/fonts/{fontstack}/{start}-{end}.pbf?key=YOUR_MAPTILER_API_KEY`

Generates the glyphs for the requested fonts. Used when displaying vector maps.

**Path Parameters:**
- `fontstack` (`string`, required): Font name, or more comma-separated names. (example: `Roboto Medium,Noto Sans Regular`)
- `start` (`integer`, required): Start of the glyph range. (example: `0`)
- `end` (`integer`, required): End of the glyph range (last glyph index). (example: `255`)

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/x-protobuf): Glyphs of the requested range, encoded as Protocol Buffers (`application/x-protobuf`).
- `400` (application/json): Invalid glyph range

## `GET /ogc/conformance` — OGC API conformance classes

- **Tags:** Other
- **URL Format:** `https://api.maptiler.com/ogc/conformance?key=YOUR_MAPTILER_API_KEY`

Declaration of the implemented conformance classes.

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): List of the implemented OGC API conformance classes.

## `GET /routing/v1/directions` — Turn-by-turn directions API (GET)

- **Tags:** Routing
- **URL Format:** `https://api.maptiler.com/routing/v1/directions?key=YOUR_MAPTILER_API_KEY`

Use GET API endpoint for simple cases. GET doesn't support some of the advanced options (e.g., `avoidLocations`, `heading`, `waypoint`).

**Query Parameters:**
- `location` (`array<string>`, required): Route locations, each location is comma separated pair: `longitude,latitude`. NOTE: The heading parameter is not available in GET (example: `['12.414,51.131', '3.867,48.224']`)
- `profile` (`object`, required):
- `response.units` (`object`, optional):
- `response.language` (`object`, optional):
- `response.additionalData.detailLevel` (`object`, optional): Which additional information will be returned together with the routes
- `car.mode` (`object`, optional): Available only for car profile
- `avoidances.tolls` (`boolean`, optional): Available only for car/truck profiles
- `avoidances.ferry` (`boolean`, optional): Available only for car/truck profiles
- `avoidances.highway` (`boolean`, optional): Available only for car/truck profiles
- `topSpeed` (`number`, optional): Available only for car/truck profiles
- `truck.height` (`number`, optional): Available only for truck profile
- `truck.weight` (`number`, optional): Available only for truck profile
- `truck.axleLoad` (`number`, optional): Available only for truck profile
- `truck.length` (`number`, optional): Available only for truck profile
- `truck.hazmat` (`boolean`, optional): Available only for truck profile
- `bicycle.type` (`object`, optional): Available only for bicycle profile
- `bicycle.cyclingSpeed` (`number`, optional): Available only for bicycle profile
- `pedestrian.walkingSpeed` (`number`, optional): Available only for pedestrian profile
- `id` (`string`, optional): Request identifier, will be passed back in response
- `departureTime` (`string`, optional): The time of the departure. Cannot be combined with `arrivalTime`
- `arrivalTime` (`string`, optional): The time of the desired arrival. Cannot be combined with `departureTime`
- `alternates` (`integer`, optional):
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Responses:**
- `200` (application/json): Successful response
- `400` (application/json): This error code means that the request was not correct
- `403` (application/json): Key is missing, invalid or restricted
- `500` (application/json): Internal server error

## `POST /routing/v1/directions` — Turn-by-turn directions API (POST)

- **Tags:** Routing
- **URL Format:** `https://api.maptiler.com/routing/v1/directions?key=YOUR_MAPTILER_API_KEY`

Use POST API endpoint to be able to set all of the configuration options.

**Query Parameters:**
- `key` (`string`, required): MapTiler API key. Required for authentication.

**Request Body:** `required=True`, content-types=`[]`

**Responses:**
- `200` (application/json): Successful response
- `400` (application/json): This error code means that the request was not correct
- `403` (application/json): Key is missing, invalid or restricted
- `500` (application/json): Internal server error
