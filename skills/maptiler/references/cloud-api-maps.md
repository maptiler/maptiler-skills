# Source: https://docs.maptiler.com/cloud/api/maps/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Maps API"
description: "Core API for accessing MapTiler map styles."
---

# Maps API

The MapTiler **Maps API** provides access to MapTiler map styles, delivering vector map styles, raster tiles, and static images for global basemaps and custom map designs. See [how maps work](https://docs.maptiler.com/guides/how-maps-work/) to learn about the underlying concepts.

## How to use the API

-   With **[MapTiler SDK JS](https://docs.maptiler.com/sdk-js/)** ([quick start](https://docs.maptiler.com/sdk-js/examples/how-to-use/)): The recommended way to build interactive web maps. The SDK handles vector rendering, styles, and 3D terrain natively, and tracks usage [via sessions rather than individual tile requests](https://docs.maptiler.com/guides/account/sessions-vs-requests/).
-   With other JavaScript libraries: [MapLibre GL JS](https://docs.maptiler.com/maplibre/examples/how-to-use-maplibre/) • [Leaflet](https://docs.maptiler.com/leaflet/examples/how-to-use-leaflet/) • [OpenLayers](https://docs.maptiler.com/openlayers/examples/how-to-use-openlayers/) • [Cesium JS](https://docs.maptiler.com/cesium/examples/how-to-use-cesium/) • [Deck.gl](https://docs.maptiler.com/deck-gl/)
-   In mobile applications: [Android](https://docs.maptiler.com/mobile-sdk/android/) • [iOS](https://docs.maptiler.com/mobile-sdk/ios/) • [Flutter](https://docs.maptiler.com/flutter/) • [React Native](https://docs.maptiler.com/react-native/)
-   In desktop GIS and BI software: [QGIS](https://docs.maptiler.com/guides/qgis/how-to-use-maptiler-with-qgis/) via WMTS or the MapTiler plugin • [ArcGIS](https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-load-maps-to-desktop-gis/) • [Tableau](https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-add-maps-to-tableau/)
-   Directly from your web or backend applications: Request the `style.json` to configure vector renderers, or request raster XYZ tiles (`/{z}/{x}/{y}.png`) – see [which raster tile size to use](https://docs.maptiler.com/guides/map-reference/raster-tile-sizes/).
-   Without code: Embed an interactive map with an [iFrame](https://docs.maptiler.com/guides/using-map/iframe/) or share a [direct link](https://docs.maptiler.com/guides/using-map/link/).

Key

You need a **MapTiler API key** to use this service. [Get it here](https://cloud.maptiler.com/account/keys/) and [learn how to secure it](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key).

## Getting started

For practical guidance on how to use this API, check out:

-   Browse ready-to-use [MapTiler map styles](https://cloud.maptiler.com/maps/) or create your own in [Map Designer](https://docs.maptiler.com/guides/map-design/editor/).
-   [Use a ready-made map](https://docs.maptiler.com/guides/using-map/) to quickly embed or display a map on your website.
-   Find pre-configured [custom map code examples](https://docs.maptiler.com/guides/maps-apis/maps-platform/use-maps-interactively-with-javascript/) for each map style in your MapTiler account.

### Basic example

```js
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

const map = new maptilersdk.Map({
  container: 'map', // container ID
  style: maptilersdk.MapStyle.STREETS,
  center: [16.6266, 49.2125], // starting position [lng, lat]
  zoom: 14,
});
```

## Maps API reference

Configure your environment settings below to update code samples and live API tests:

-   **Server** – select where your requests go. Keep the default `api.maptiler.com` or use the [EU-based endpoint](https://docs.maptiler.com/guides/api/eu-based-api-endpoint/).
-   **Authentication** – enter your [API key](https://docs.maptiler.com/guides/credentials/api-key/). It will automatically populate code snippets and test requests (otherwise, placeholders are shown).
-   **Client Libraries** – select your preferred programming language of the code examples.

  Scalar API Reference

-   [
    
    Introduction
    
    ](#description/introduction)
-   [
    
    Maps
    
    ](#tag/maps)
    
    Close Group - Maps
    
    -   [
        
        Embeddable HTML viewer
        
        HTTP Method:  GET](#tag/maps/GET/maps/{mapId}/)
    -   [
        
        Style JSON of the map
        
        HTTP Method:  GET](#tag/maps/GET/maps/{mapId}/style.json)
    -   [
        
        Map symbols (sprites)
        
        HTTP Method:  GET](#tag/maps/GET/maps/{mapId}/sprite{scale}.{format})
    -   [
        
        Raster XYZ tiles
        
        HTTP Method:  GET](#tag/maps/GET/maps/{mapId}/{tileSize/}/{z}/{x}/{y}{scale}.{format})
    -   [
        
        TileJSON
        
        HTTP Method:  GET](#tag/maps/GET/maps/{mapId}/{tileSize/}/tiles.json)
    -   [
        
        OGC API \- Tiles
        
        HTTP Method:  GET](#tag/maps/GET/maps/{mapId}/tiles)
    -   [
        
        OGC API TileMatrixSets
        
        HTTP Method:  GET](#tag/maps/GET/maps/{mapId}/tileMatrixSet)
    -   [
        
        WMTS Capabilities
        
        HTTP Method:  GET](#tag/maps/GET/maps/{mapId}/WMTSCapabilities.xml)

[Powered by Scalar](https://www.scalar.com)

v1.0

OpenAPI 3.1.0

# MapTiler API reference

[Support](mailto:support@maptiler.com)

[](https://docs.maptiler.com/support/requests/)

[Terms of Service](https://www.maptiler.com/terms/)

Server

Server:https://api.maptiler.com

MapTiler API

## 

AuthenticationRequired

Selected Auth Type: key

<table class="mb-0 grid min-h-8 auto-rows-auto" role="presentation" style="grid-template-columns:1fr;"><tbody><tr class="group contents"><td class="box-content min-h-8 min-w-8 border-l-0 border-t border-b-0 border-r flex text-base/5 last:border-r-0 group-last:border-b-transparent p-0 m-0 relative max-h-[auto] group-[.alert]:bg-b-alert group-[.error]:bg-b-danger" style="" aria-label="Your own API key from https://cloud.maptiler.com/"><div class="group/summary flex gap-0.5 flex-row items-baseline auth-description bg-b-1 text-c-2 min-w-0 flex-1 px-3 py-1.25" style=""><div class="markdown line-clamp-(--markdown-clamp) markdown-summary truncate" style="--markdown-clamp:1;" controlled="false" modelvalue="false" truncated="false" id="scalar-refs-0-9"><p>Your own API key from <a href="https://cloud.maptiler.com/" rel="nofollow" target="_blank">https://cloud.maptiler.com/</a></p></div></div></td></tr><tr class="group contents"><td class="box-content max-h-8 min-h-8 min-w-8 border-l-0 border-b-0 border-r text-base/5 last:border-r-0 group-last:border-b-transparent p-0 m-0 relative flex border-t group-[.alert]:bg-b-alert group-[.error]:bg-b-danger" style="" data-v-a6f4752a=""><div class="text-c-1 flex items-center pr-0 pl-3" for="scalar-refs-0-10" data-v-a6f4752a=""><label for="scalar-refs-0-10">Name </label>:</div><div class="relative flex min-w-0 flex-1" data-v-a6f4752a=""><div id="scalar-refs-0-10" class="text-c-1 disabled:text-c-2 peer w-full min-w-0 border-none -outline-offset-1 code-input-lite group/code-input-lite peer relative w-full leading-[1.44] -outline-offset-1 has-[:focus-visible]:rounded-[4px] has-[:focus-visible]:outline code-input-lite--empty" data-v-4dfd05a3=""><div aria-autocomplete="list" class="code-input-lite__editor" contenteditable="true" data-placeholder="api-key" role="combobox" spellcheck="false" data-v-4dfd05a3=""></div></div></div><button aria-disabled="false" type="button" class="scalar-icon-button grid aspect-square cursor-pointer scalar-button-ghost bg-transparent text-c-2 active:text-c-1 hover:text-c-1 size-8 m-1 -outline-offset-2 rounded-lg -ml-.25 h-6 w-6 self-center p-1.25" style="" data-v-a6f4752a=""><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor" width="1em" height="1em" aria-hidden="true" role="presentation" class="size-full" style=""><g><path d="M205.66,194.34a8,8,0,0,1-11.32,11.32L128,139.31,61.66,205.66a8,8,0,0,1-11.32-11.32L116.69,128,50.34,61.66A8,8,0,0,1,61.66,50.34L128,116.69l66.34-66.35a8,8,0,0,1,11.32,11.32L139.31,128Z"></path></g></svg><span class="sr-only">Clear Value</span></button></td></tr><tr class="group contents"><td class="box-content max-h-8 min-h-8 min-w-8 border-l-0 border-t border-b-0 border-r text-base/5 last:border-r-0 group-last:border-b-transparent p-0 m-0 relative flex group-[.alert]:bg-b-alert group-[.error]:bg-b-danger" style="" data-v-a6f4752a=""><div class="text-c-1 flex items-center pr-0 pl-3" for="scalar-refs-0-11" data-v-a6f4752a=""><label for="scalar-refs-0-11">Value </label>:</div><div class="relative flex min-w-0 flex-1" data-v-a6f4752a=""><input placeholder="QUxMIFlPVVIgQkFTRSBBUkUgQkVMT05HIFRPIFVT" id="scalar-refs-0-11" autocomplete="off" class="text-c-1 disabled:text-c-2 peer w-full min-w-0 border-none px-2 py-1.25 -outline-offset-1 scalar-password-input" data-1p-ignore="" spellcheck="false" type="text" value="YOUR_MAPTILER_API_KEY" data-v-a6f4752a=""></div><button aria-disabled="false" type="button" class="scalar-icon-button grid aspect-square cursor-pointer scalar-button-ghost bg-transparent text-c-2 active:text-c-1 hover:text-c-1 size-8 m-1 -outline-offset-2 rounded-lg -ml-.25 h-6 w-6 self-center p-1.25" style="" data-v-a6f4752a=""><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor" width="1em" height="1em" aria-hidden="true" role="presentation" class="size-full" style=""><g><path d="M205.66,194.34a8,8,0,0,1-11.32,11.32L128,139.31,61.66,205.66a8,8,0,0,1-11.32-11.32L116.69,128,50.34,61.66A8,8,0,0,1,61.66,50.34L128,116.69l66.34-66.35a8,8,0,0,1,11.32,11.32L139.31,128Z"></path></g></svg><span class="sr-only">Clear Value</span></button><button aria-disabled="false" type="button" class="scalar-icon-button grid aspect-square cursor-pointer scalar-button-ghost bg-transparent text-c-2 active:text-c-1 hover:text-c-1 size-8 m-1 -outline-offset-2 rounded-lg -ml-.5 mr-1.25 h-6 w-6 self-center p-1.25" style="" data-testid="data-table-password-toggle" data-v-a6f4752a=""><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor" width="1em" height="1em" aria-hidden="true" role="presentation" class="size-full" style=""><g><path d="M247.31,124.76c-.35-.79-8.82-19.58-27.65-38.41C194.57,61.26,162.88,48,128,48S61.43,61.26,36.34,86.35C17.51,105.18,9,124,8.69,124.76a8,8,0,0,0,0,6.5c.35.79,8.82,19.57,27.65,38.4C61.43,194.74,93.12,208,128,208s66.57-13.26,91.66-38.34c18.83-18.83,27.3-37.61,27.65-38.4A8,8,0,0,0,247.31,124.76ZM128,192c-30.78,0-57.67-11.19-79.93-33.25A133.47,133.47,0,0,1,25,128,133.33,133.33,0,0,1,48.07,97.25C70.33,75.19,97.22,64,128,64s57.67,11.19,79.93,33.25A133.46,133.46,0,0,1,231.05,128C223.84,141.46,192.43,192,128,192Zm0-112a48,48,0,1,0,48,48A48.05,48.05,0,0,0,128,80Zm0,80a32,32,0,1,1,32-32A32,32,0,0,1,128,160Z"></path></g></svg><span class="sr-only">Show Password</span></button></td></tr></tbody></table>

Client Libraries

Shell

Ruby

Node.js

PHP

Python

MoreSelect from all clients

Shell Curl

## Maps

​Copy link

Maps Operations

-   get/maps/{mapId}/
-   get/maps/{mapId}/style.json
-   get/maps/{mapId}/sprite{scale}.{format}
-   get/maps/{mapId}/{tileSize/}/{z}/{x}/{y}{scale}.{format}
-   get/maps/{mapId}/{tileSize/}/tiles.json
-   get/maps/{mapId}/tiles
-   get/maps/{mapId}/tileMatrixSet
-   get/maps/{mapId}/WMTSCapabilities.xml

### Embeddable HTML viewer

​Copy link

Auth Required

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    

Responses

-   200
    
    HTML page with an interactive viewer of the map.
    
    text/html
    

Request Example for get/maps/_{mapId}_/

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/)

Status: 200

No Body

HTML page with an interactive viewer of the map.

### Style JSON of the map

​Copy link

Auth Required

Style JSON describing the map cartography. Can be used with various libraries to display a vector map (e.g. Mapbox GL JS, OpenLayers, ...).

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    

Responses

-   200
    
    Style JSON of the map.
    
    application/json
    

Request Example for get/maps/_{mapId}_/style.json

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/style.json?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/style.json)

Status: 200

Show Schema 

```json
{}
```

Copy

Copy

Style JSON of the map.

deprecated

### Map symbols (sprites)

​Copy link

Map symbols (sprites) required to display the vector map.  
**Deprecated:** use [Sprites API](https://docs.maptiler.com/cloud/api/other/GET/sprites/{spriteId}/sprite{scale}.{format}).

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    
-   scaleCopy link to scale
    
    Type: string enum
    
    required
    
    values
    
    -   @2x
        
    
-   formatCopy link to format
    
    Type: string enum
    
    required
    
    values
    
    -   png
        
    -   json
        
    

Responses

-   200
    
    Sprite image or sprite index, depending on the requested `format`: `image/png` for `png`, `application/json` for `json`.
    
    Selected Content Type: application/json
    

Request Example for get/maps/_{mapId}_/sprite_{scale}_._{format}_

Shell Curl

```curl
curl https://api.maptiler.com/maps/streets-v4/sprite@2x.png
```

Copy

Copy

Test Request(get /maps/{mapId}/sprite{scale}.{format})

Status: 200

No Body

Sprite image or sprite index, depending on the requested `format`: `image/png` for `png`, `application/json` for `json`.

### Raster XYZ tiles

​Copy link

Auth Required

Rasterized tiles (XYZ) of the map. Can be used with various libraries to display a raster map (e.g. Leaflet, OpenLayers, ...). It's usually better (if possible) to use the TileJSON rather than using the tile URL directly.

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    
-   tileSize/Copy link to tileSize/
    
    Type: string enum
    
    required
    
    values
    
    -   256
        
    
-   zCopy link to z
    
    Type: integer
    
    required
    
    Zoom level. Specifies the tile's zoom level. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
    
-   xCopy link to x
    
    Type: integer
    
    required
    
    Column. Specifies the tile's column. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
    
-   yCopy link to y
    
    Type: integer
    
    required
    
    Row. Specifies the tile's row. See [Tiles à la Google Maps](https://docs.maptiler.com/google-maps-coordinates-tile-bounds-projection/)
    
-   scaleCopy link to scale
    
    Type: string enum
    
    required
    
    Use "@2x" to get "retina"/HiDPI image.
    
    values
    
    -   @2x
        
    
-   formatCopy link to format
    
    Type: string enum
    
    required
    
    values
    
    -   png
        
    -   jpg
        
    -   webp
        
    -   basis
        
    

Responses

-   200
    
    Rasterized map tile. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, `image/webp` for `webp`, and `image/ktx2` for `basis`.
    
    Selected Content Type: image/png
    
-   400
    
    Out of bounds / Invalid format
    

Request Example for get/maps/_{mapId}_/_{tileSize/}_/_{z}_/_{x}_/_{y}__{scale}_._{format}_

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/256/1/1/1@2x.png?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/{tileSize/}/{z}/{x}/{y}{scale}.{format})

Status: 200Status: 400

Show Schema 

```json
@filename
```

Copy

Copy

Rasterized map tile. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, `image/webp` for `webp`, and `image/ktx2` for `basis`.

### TileJSON

​Copy link

Auth Required

TileJSON describing the metadata of the map as well as link to the XYZ tiles. Can be used with various libraries to display a raster map (e.g. Leaflet, OpenLayers, ...).

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    
-   tileSize/Copy link to tileSize/
    
    Type: string enum
    
    required
    
    values
    
    -   256
        
    

Responses

-   200
    
    TileJSON of the map.
    
    application/json
    

Request Example for get/maps/_{mapId}_/_{tileSize/}_/tiles.json

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/256/tiles.json?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/{tileSize/}/tiles.json)

Status: 200

Show Schema 

```json
{}
```

Copy

Copy

TileJSON of the map.

### OGC API - Tiles

​Copy link

Auth Required

Tileset landing page of the rasterized tiles. Can be used in software supporting the OGC API - Tiles v1.0 specification.

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    

Responses

-   200
    
    OGC API - Tiles tileset landing page of the rasterized map tiles.
    
    application/json
    

Request Example for get/maps/_{mapId}_/tiles

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/tiles?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/tiles)

Status: 200

Show Schema 

```json
string
```

Copy

Copy

OGC API - Tiles tileset landing page of the rasterized map tiles.

### OGC API TileMatrixSets

​Copy link

Auth Required

Description of the tileset tile matrix sets according to the OGC Web API. This resource is linked from the OGC API - Tiles endpoint.

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    

Responses

-   200
    
    Tile matrix sets of the rasterized map tiles.
    
    application/json
    

Request Example for get/maps/_{mapId}_/tileMatrixSet

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/tileMatrixSet?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/tileMatrixSet)

Status: 200

Show Schema 

```json
string
```

Copy

Copy

Tile matrix sets of the rasterized map tiles.

### WMTS Capabilities

​Copy link

Auth Required

WMTS Capabilities XML document describing the metadata of the map as well as link to the XYZ tiles. Can be used with various GIS software (e.g. QGIS) to display the map.

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    

Responses

-   200
    
    WMTS Capabilities XML document of the map.
    
    text/xml
    

Request Example for get/maps/_{mapId}_/WMTSCapabilities.xml

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/WMTSCapabilities.xml?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/WMTSCapabilities.xml)

Status: 200

Show Schema 

```json
string
```

Copy

Copy

WMTS Capabilities XML document of the map.
