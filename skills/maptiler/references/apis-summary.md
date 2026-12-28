<!-- Source URI: maptiler://apis/summary -->
<!-- Synced from maptiler-docs MCP (resource) -->

# MapTiler Cloud & Server REST APIs Overview

Overview of OpenAPI specifications available via `get_api_spec`.

| Service ID | Title | Base URL | Authentication | Endpoints |
| :--- | :--- | :--- | :--- | :---: |
| `cloud-api` | **MapTiler API reference** | `https://api.maptiler.com` | API Key (query: `key`) | 34 |
| `cloud-admin-api` | **MapTiler Service API** | `https://api.maptiler.com` | Authorization Token Header | 19 |
| `server-api` | **MapTiler Server API** | `http://localhost:3650/api` | None | 26 |
| `server-admin-api` | **MapTiler Server Admin API** | `http://localhost:3650/api/v1/admin` | API Key (header: `Token`) | 19 |

### Available Services & Capabilities

- **`cloud-api`** (MapTiler API reference): MapTiler API allows you to programmatically access all the data, maps, services, and resources available in your MapTiler account. 

Access to your resources via MapTiler API is read-only, and therefore safe and well suited for public end-user applications. You can use it to add a map directly to your website, request map tiles, create an image with a location map for your business, search for addresses, and more. 

The universal public API request format is:

```
https://api.maptiler.com/{METHOD}/{QUERY}.json?{PARAMS}&key=YOUR_MAPTILER_API_KEY
```

🔑 You need a **MapTiler API key** to use this service. [Get it here](https://cloud.maptiler.com/account/keys/) and [learn how to protect it](https://docs.maptiler.com/guides/credentials/api-key/).

  - Endpoint Groups: Maps, Static maps, Tiles, Data, Images, Geocoding, Geolocation, Coordinates, Elevation, Weather, Other, Routing
- **`cloud-admin-api`** (MapTiler Service API): MapTiler Service API gives you full (read and write) access to the resources in your MapTiler account. You can use it to upload data, manage tilesets and API keys, and pull analytics.

🔑 Every request must be authorized with a [service token](https://docs.maptiler.com/guides/credentials/service-token/) – there's no API key alternative for the Service API. Get your token from the [Credentials](https://cloud.maptiler.com/account/credentials/) page of your account, then set it as the `Authorization` header: `Token YOUR_SERVICE_TOKEN`. Keep the token private and call the Service API only from a backend you control.

All of the listed endpoints might return these error responses:

<table class="table table-bordered">
  <thead class="table-light">
    <tr>
      <th scope="col">Code</th>
      <th scope="col">Description</th>
      <th scope="col">Note</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><span class="badge bg-danger fw-bolder text-uppercase">400</span></td>
      <td>Bad Request</td>
      <td></td>
    </tr>
    <tr>
      <td><span class="badge bg-danger fw-bolder text-uppercase">401</span></td>
      <td>Not Authorized </td>
      <td></td>
    </tr>
    <tr>
      <td><span class="badge bg-danger fw-bolder text-uppercase">403</span></td>
      <td>Forbidden</td>
      <td>Might be returned if you exceed your plan's storage limit</td>
    </tr>
    <tr>
      <td><span class="badge bg-danger fw-bolder text-uppercase">404</span></td>
      <td>Not Found</td>
      <td></td>
    </tr>
    <tr>
      <td><span class="badge bg-danger fw-bolder text-uppercase">410</span></td>
      <td>Gone</td>
      <td>The requested resource is no longer available</td>
    </tr>
  </tbody>
</table>

  - Endpoint Groups: General
- **`server-api`** (MapTiler Server API): API reference for the MapTiler Server.

The MapTiler Server API allows you to programmatically access all the data, maps, and resources in the MapTiler Server.

Through the API, you can add a map directly to your website, request map tiles, create an image with a location map for your business, and more.

  - Endpoint Groups: Maps, Static maps, Tiles, Geocoding, Other
- **`server-admin-api`** (MapTiler Server Admin API): Reference for MapTiler Server Admin API.

🔑 You are required to authorize every request using your Credentials token in the request header.

The token can be acquired in the "Credentials" section of settings.

Through the Admin API, you can run maps' and tiles' operations, such as get list, get detail, publish, remove, and more.
  - Endpoint Groups: Maps, Tiles, Tile Ingest
