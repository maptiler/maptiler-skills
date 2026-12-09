<!-- Source: get_api_spec(service='server-admin-api', endpoint='/') -->
<!-- Synced from maptiler-docs MCP (get_api_spec) -->

# MapTiler Server Admin API (`server-admin-api` v4.9.0)

- **Base URL:** `http://localhost:3650/api/v1/admin`
- **Matched Endpoints:** 19
- **Authentication:** `apiKey` (`Token` in `header`) — MapTiler Server Admin credentials token header: `Token: YOUR_ADMIN_TOKEN`.

## `GET /maps` — List maps

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/v1/admin/maps`

Lists maps from maps directory. It can be paginated with offset and limit parameters, otherwise first 50 items are returned.

**Query Parameters:**
- `offset` (`integer`, optional): The starting position of returned list of items. (example: `10`)
- `limit` (`integer`, optional): Maximum number of items which will be returned. (example: `50`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request

## `GET /maps/{id}` — Detail of the map

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/v1/admin/maps/{id}`

Gets information about the given map.

**Path Parameters:**
- `id` (`string`, required): Identifier of the map. (example: `streets`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `POST /maps/{id}` — Change metadata of the map

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/v1/admin/maps/{id}`

Changes metadata (format, quality, published) of the given map.

**Path Parameters:**
- `id` (`string`, required): Identifier of the map. (example: `streets`)

**Request Body:** `required=False`, content-types=`[]`
  A JSON object containing metadata information

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `DELETE /maps/{id}` — Delete the map

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/v1/admin/maps/{id}`

Deletes the given map. Before deleting, it is automatically unpublished and cannot be served anymore.

**Path Parameters:**
- `id` (`string`, required): Identifier of the map. (example: `streets`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `POST /maps/{id}/publish` — Publish the map

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/v1/admin/maps/{id}/publish`

Publishes the given map. Does nothing, if the map is already published.

**Path Parameters:**
- `id` (`string`, required): Identifier of the map. (example: `streets`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `POST /maps/{id}/unpublish` — Unpublish the map

- **Tags:** Maps
- **URL Format:** `http://localhost:3650/api/v1/admin/maps/{id}/unpublish`

Unpublishes the given map. Does nothing, if the map is already unpublished.

**Path Parameters:**
- `id` (`string`, required): Identifier of the map. (example: `streets`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `GET /tiles` — List the tiles

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles`

Lists the tilesets from the tiles directory. Can be paginated with offset and limit parameters, otherwise first 50 items are returned.

**Query Parameters:**
- `offset` (`integer`, optional): The starting position of returned list of items. (example: `10`)
- `limit` (`integer`, optional): Maximum number of items which will be returned. (example: `50`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request

## `POST /tiles/rescan` — Rescan the tiles

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/rescan`

Rescans tiles directory. Does NOT remove dead files.

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request

## `POST /tiles/reload` — Reload the tiles

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/reload`

Rescans the tiles directory and automatically removes dead files. Optionally may remove remote tile records.

**Query Parameters:**
- `removeRemote` (`boolean`, optional): Removes remote tile records. Does not remove files from the remote server. (example: `True`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request

## `POST /tiles/add` — Add remote tile

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/add`

Adds MTPKG remote tile record.

**Request Body:** `required=False`, content-types=`[]`
  A JSON object containing storage and url for remote tile

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `GET /tiles/{id}` — Detail of the tileset

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/{id}`

Gets information about the given tileset.

**Path Parameters:**
- `id` (`string`, required): Identifier of the tileset (example: `b142543e-ffa2-4994-acbc-825012e75a97`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `POST /tiles/{id}` — Change metadata of the given tileset

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/{id}`

Changes metadata (name, published) of the given tileset.

**Path Parameters:**
- `id` (`string`, required): Identifier of the tileset (example: `b142543e-ffa2-4994-acbc-825012e75a97`)

**Request Body:** `required=False`, content-types=`[]`
  A JSON object containing metadata information

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `DELETE /tiles/{id}` — Delete the tileset

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/{id}`

Deletes the given tileset. Before deleting, it is automatically unpublished and cannot be served anymore.

**Path Parameters:**
- `id` (`string`, required): Identifier of the tileset (example: `b142543e-ffa2-4994-acbc-825012e75a97`)

**Query Parameters:**
- `force` (`boolean`, optional): Enables cascading deletion. When true, automatically deletes this tileset when used by other resources (virtual tilesets). (example: `True`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `POST /tiles/{id}/publish` — Publish the tileset

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/{id}/publish`

Publishes the given tileset. Does nothing, if the tileset is already published.

**Path Parameters:**
- `id` (`string`, required): Identifier of the tileset (example: `b142543e-ffa2-4994-acbc-825012e75a97`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `POST /tiles/{id}/unpublish` — Unpublish the tileset

- **Tags:** Tiles
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/{id}/unpublish`

Unpublishes the given tileset. Does nothing, if the tileset is already unpublished.

**Path Parameters:**
- `id` (`string`, required): Identifier of the tileset (example: `b142543e-ffa2-4994-acbc-825012e75a97`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `POST /tiles/ingest` — Create new tileset ingest

- **Tags:** Tile Ingest
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/ingest`

Creates a new tileset ingest.

**Request Body:** `required=False`, content-types=`[]`
  JSON containing file name and file size for new tile ingest

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `GET /tiles/ingest/{id}` — Detail of the given tileset ingest

- **Tags:** Tile Ingest
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/ingest/{id}`

Gets information about the given tileset ingest.

**Path Parameters:**
- `id` (`string`, required): Identifier of the ingesting tileset (example: `b4362feb-6573-451e-b707-cada462c37f7`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `PUT /tiles/ingest/{id}/upload` — Upload data to tileset ingest

- **Tags:** Tile Ingest
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/ingest/{id}/upload`

Uploads sent data to the given tileset ingest.

**Path Parameters:**
- `id` (`string`, required): Identifier of the ingesting tileset (example: `b4362feb-6573-451e-b707-cada462c37f7`)

**Request Body:** `required=False`, content-types=`[]`
  A binary file

**Responses:**
- `200` (application/json): OK, file is completely uploaded
- `308` (application/json): Part of the file data is uploaded
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found

## `POST /tiles/ingest/{id}/process` — Process tileset ingest

- **Tags:** Tile Ingest
- **URL Format:** `http://localhost:3650/api/v1/admin/tiles/ingest/{id}/process`

Processes the data of given tileset ingest and creates a tileset with given document_id

**Path Parameters:**
- `id` (`string`, required): Identifier of the ingesting tileset (example: `b4362feb-6573-451e-b707-cada462c37f7`)

**Responses:**
- `200` (application/json): OK
- `400` (application/json): Invalid request
- `404` (application/json): Requested item not found
