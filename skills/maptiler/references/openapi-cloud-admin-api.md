<!-- Source: get_api_spec(service='cloud-admin-api', endpoint='/') -->
<!-- Synced from maptiler-docs MCP (get_api_spec) -->

# MapTiler Service API (`cloud-admin-api` v1.0)

- **Base URL:** `https://api.maptiler.com`
- **Matched Endpoints:** 19
- **Authentication:** `http` (`Authorization` in `header`) — Service token header: `Authorization: Token YOUR_SERVICE_TOKEN`. [Get credentials](https://cloud.maptiler.com/account/credentials/).

## `GET /tiles` — List tilesets belonging to your account

- **Tags:** tileset
- **URL Format:** `https://api.maptiler.com/tiles`

**Query Parameters:**
- `cursor` (`string`, optional): Page cursor
- `limit` (`integer`, optional): Page limit

**Responses:**
- `200` (application/json): Page of tilesets

## `GET /tiles/{document_id}` — Get tileset details

- **Tags:** tileset
- **URL Format:** `https://api.maptiler.com/tiles/{document_id}`

**Path Parameters:**
- `document_id` (`string`, required):

**Responses:**
- `200` (application/json): Tileset

## `DELETE /tiles/{document_id}` — Delete tileset

- **Tags:** tileset
- **URL Format:** `https://api.maptiler.com/tiles/{document_id}`

**Path Parameters:**
- `document_id` (`string`, required):

**Responses:**
- `201` (application/json): Resource marked for deletion.

## `POST /tiles/{document_id}/change_metadata` — Change tileset metadata

- **Tags:** tileset
- **URL Format:** `https://api.maptiler.com/tiles/{document_id}/change_metadata`

**Path Parameters:**
- `document_id` (`string`, required):

**Request Body:** `required=False`, content-types=`[]`

**Responses:**
- `200` (application/json): Tileset

## `POST /datasets/ingest` — Ingest dataset container into a new dataset

- **Tags:** dataset_ingest
- **URL Format:** `https://api.maptiler.com/datasets/ingest`

**Request Body:** `required=False`, content-types=`[]`

**Responses:**
- `200` (application/json): Dataset ingest

## `POST /datasets/{document_id}/ingest` — Ingest dataset container into existing tileset

- **Tags:** dataset_ingest
- **URL Format:** `https://api.maptiler.com/datasets/{document_id}/ingest`

**Path Parameters:**
- `document_id` (`string`, required):

**Request Body:** `required=False`, content-types=`[]`

**Responses:**
- `200` (application/json): Dataset ingest

## `GET /datasets/ingest/{ingest_id}` — Get dataset ingest details

- **Tags:** dataset_ingest
- **URL Format:** `https://api.maptiler.com/datasets/ingest/{ingest_id}`

**Path Parameters:**
- `ingest_id` (`string`, required):

**Responses:**
- `200` (application/json): Dataset ingest

## `POST /datasets/ingest/{ingest_id}/cancel` — Cancel dataset ingest

- **Tags:** dataset_ingest
- **URL Format:** `https://api.maptiler.com/datasets/ingest/{ingest_id}/cancel`

**Path Parameters:**
- `ingest_id` (`string`, required):

**Responses:**
- `200` (application/json): Dataset ingest

## `POST /datasets/ingest/{ingest_id}/process` — Start dataset ingest processing

- **Tags:** dataset_ingest
- **URL Format:** `https://api.maptiler.com/datasets/ingest/{ingest_id}/process`

**Path Parameters:**
- `ingest_id` (`string`, required):

**Request Body:** `required=False`, content-types=`[]`

**Responses:**
- `200` (application/json): Dataset ingest

## `POST /datasets/{document_id}/auto_georeference` — Start auto georeference of document

- **Tags:** auto_georeferencing
- **URL Format:** `https://api.maptiler.com/datasets/{document_id}/auto_georeference`

**Path Parameters:**
- `document_id` (`string`, required):

**Request Body:** `required=False`, content-types=`[]`

**Responses:**
- `200` (application/json): Auto georeference task details

## `GET /datasets/auto_georeference/{task_id}` — Get auto georeference task details

- **Tags:** auto_georeferencing
- **URL Format:** `https://api.maptiler.com/datasets/auto_georeference/{task_id}`

**Path Parameters:**
- `task_id` (`string`, required):

**Responses:**
- `200` (application/json): Auto georeference task details

## `POST /datasets/auto_georeference/{task_id}/cancel` — Cancel auto georeference task

- **Tags:** auto_georeferencing
- **URL Format:** `https://api.maptiler.com/datasets/auto_georeference/{task_id}/cancel`

**Path Parameters:**
- `task_id` (`string`, required):

**Responses:**
- `200` (application/json): Auto georeference task details

## `GET /api_keys` — List API keys belonging to account

- **Tags:** API keys
- **URL Format:** `https://api.maptiler.com/api_keys`

**Query Parameters:**
- `cursor` (`string`, optional): Page cursor
- `limit` (`integer`, optional): Page limit

**Responses:**
- `200` (application/json): Page of API keys

## `POST /api_keys` — Create new key

- **Tags:** API keys
- **URL Format:** `https://api.maptiler.com/api_keys`

**Request Body:** `required=False`, content-types=`[]`

**Responses:**
- `200` (application/json): API key

## `GET /api_keys/{key_id}` — Get key

- **Tags:** API keys
- **URL Format:** `https://api.maptiler.com/api_keys/{key_id}`

**Path Parameters:**
- `key_id` (`string`, required): Identifier of API Key.

**Responses:**
- `200` (application/json): API key

## `DELETE /api_keys/{key_id}` — Delete given key

- **Tags:** API keys
- **URL Format:** `https://api.maptiler.com/api_keys/{key_id}`

**Path Parameters:**
- `key_id` (`string`, required): Identifier of API Key.

**Responses:**
- `200` (application/json): Successfully deleted

## `POST /api_keys/{key_id}/change_settings` — Update given key

- **Tags:** API keys
- **URL Format:** `https://api.maptiler.com/api_keys/{key_id}/change_settings`

**Path Parameters:**
- `key_id` (`string`, required): Identifier of API Key.

**Request Body:** `required=False`, content-types=`[]`

**Responses:**
- `200` (application/json): API key

## `GET /analytics/api_usage/timeline` — Get usage analytics timeline

- **Tags:** analytics
- **URL Format:** `https://api.maptiler.com/analytics/api_usage/timeline`

**Query Parameters:**
- `period` (`string`, required): - billing periods are based on account subscription - for classifiers api_keys and service_credentials are **supported only daily periods**: current_billing_period, last_billing_period, past_30_days, past_90_days
- `classifier` (`string`, required): classifies datasets
- `group` (`string`, optional): group ID filter, **mandatory for CSV format**
- `format` (`string`, optional): response media type

**Responses:**
- `200` (application/json): Usage analytics timeline response, further description is within each media type schema.
- `400` (application/json): - `period_not_found`: Selected time period does not exist (for example last_billing_period of new account) - `account_over_limit`: Account currently has too many entities (api_keys or service_credentials) to be queried. - `response_too_large`: There were too much data in the result (could be historical).

## `GET /analytics/api_usage/top` — Get top usage analytics

- **Tags:** analytics
- **URL Format:** `https://api.maptiler.com/analytics/api_usage/top`

**Query Parameters:**
- `period` (`string`, required): - billing periods are based on account subscription - for classifiers api_keys and service_credentials are **supported only daily periods**: current_billing_period, last_billing_period, past_30_days, past_90_days
- `classifier` (`string`, required): classifies datasets
- `group` (`string`, optional): group ID filter, **mandatory for CSV format**
- `format` (`string`, optional): response media type
- `limit` (`integer`, optional): number of top items within response group

**Responses:**
- `200` (application/json): Usage analytics top response, further description is within each media type schema.
- `400` (application/json): - `period_not_found`: Selected time period does not exist (for example last_billing_period of new account)
