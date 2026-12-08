# Source: https://docs.maptiler.com/cloud/api/static-maps/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Static maps API"
description: "API for generating non-interactive static map images."
---

# Static maps API

**Static maps API** makes it possible to use our maps as non-interactive, non-zoomable images. Adding [markers](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-markers/) or [lines](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-lines/) to static maps is also supported.

Note

Static maps **don’t work with a free plan**. Get them with [any paid plan](https://www.maptiler.com/cloud/pricing/), including our most affordable tier.

## How to use the API

-   Directly
-   With the [Static maps Client JS](https://docs.maptiler.com/client-js/#%EF%B8%8F-static-maps) library

Key

You need a **MapTiler API key** to use this service. [Get it here](https://cloud.maptiler.com/account/keys/) and [learn how to secure it](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key).

### Getting started

-   Use our [visual generator](https://www.maptiler.com/cloud/static-maps/generator/) to test the API and quickly build your static map’s URL.
-   See the [static maps guide](https://docs.maptiler.com/guides/maps-apis/static-maps/static-maps-for-your-web/) to learn how to configure static maps and see practical usage examples.
-   Learn how to [make a map non-interactive](https://docs.maptiler.com/sdk-js/examples/interactive-false/) with MapTiler SDK JS.

* * *

## Static maps API reference

Configure your environment settings below to update code samples and live API tests:

-   **Server** – select where your requests go. Keep the default `api.maptiler.com` or use the [EU-based endpoint](https://docs.maptiler.com/guides/api/eu-based-api-endpoint/).
-   **Authentication** – enter your [API key](https://docs.maptiler.com/guides/credentials/api-key/). It will automatically populate code snippets and test requests (otherwise, placeholders are shown).
-   **Client Libraries** – select your preferred programming language of the code examples.

  Scalar API Reference

-   [
    
    Introduction
    
    ](#description/introduction)
-   [
    
    Static maps
    
    ](#tag/static-maps)
    
    Close Group - Static maps
    
    -   [
        
        Center\-based image
        
        HTTP Method:  GET](#tag/static-maps/GET/maps/{mapId}/static/{lon},{lat},{zoom}/{width}x{height}{scale}.{format})
    -   [
        
        Bounds\-based image
        
        HTTP Method:  GET](#tag/static-maps/GET/maps/{mapId}/static/{minx},{miny},{maxx},{maxy}/{width}x{height}{scale}.{format})
    -   [
        
        Auto\-fitted image
        
        HTTP Method:  GET](#tag/static-maps/GET/maps/{mapId}/static/auto/{width}x{height}{scale}.{format})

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

## Static maps

​Copy link

Static maps Operations

-   get/maps/{mapId}/static/{lon},{lat},{zoom}/{width}x{height}{scale}.{format}
-   get/maps/{mapId}/static/{minx},{miny},{maxx},{maxy}/{width}x{height}{scale}.{format}
-   get/maps/{mapId}/static/auto/{width}x{height}{scale}.{format}

### Center-based image

​Copy link

Auth Required

Generates a raster image based on the specified center and zoom level.

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    
-   lonCopy link to lon
    
    Type: number
    
    required
    
    Longitude of the center of the image.
    
-   latCopy link to lat
    
    Type: number
    
    required
    
    Latitude of the center of the image.
    
-   zoomCopy link to zoom
    
    Type: number
    
    required
    
    Zoom level of the resulting image (can be fractional). (In the tile pyramid based on 512x512 tiles.)
    
-   widthCopy link to width
    
    Type: integer
    
    min:  
    
    1
    
    max:  
    
    2048
    
    required
    
    Width of the image in pixels.
    
-   heightCopy link to height
    
    Type: integer
    
    min:  
    
    1
    
    max:  
    
    2048
    
    required
    
    Height of the image in pixels.
    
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
        
    

Query Parameters

-   pathCopy link to path
    
    Type: string
    
    Pattern
    
    `((fill|stroke|width|shortest)\:[^\|]+\|)*((enc:.+)|((-?\d+\.?\d*,-?\d+\.?\d*\|)+(-?\d+\.?\d*,-?\d+\.?\d*)))`
    
    Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static map with lines or polygons](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-lines/).
    
-   markersCopy link to markers
    
    Type: string
    
    Pattern
    
    `((icon|anchor|scale)\:[^\|]+\|)*((-?\d+\.?\d*,-?\d+\.?\d*(,[^\|]+)?\|)*(-?\d+\.?\d*,-?\d+\.?\d*(,[^\|]+)?))`
    
    Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static map with markers](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-markers/).
    
-   latlngCopy link to latlng
    
    Type: boolean
    
    Default
    
    false
    
    Use \[latitude, longitude\] order for coordinates instead of \[longitude, latitude\].
    
-   attributionCopy link to attribution
    
    Type: string enum
    
    Default
    
    bottomright
    
    Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
    
    values
    
    -   bottomright
        
    -   bottomleft
        
    -   topleft
        
    -   topright
        
    -   false
        
    
-   fillCopy link to fill
    
    Type: string
    
    deprecated
    
    Default
    
    rgba(255,255,255,0.4)
    
    Color to use as a fill when drawing polygons. Deprecated, use "path" instead.
    
-   strokeCopy link to stroke
    
    Type: string
    
    deprecated
    
    Default
    
    rgba(0,64,255,0.7)
    
    Color to use as a stroke when drawing polygons. Deprecated, use "path" instead.
    
-   widthCopy link to width
    
    Type: number
    
    deprecated
    
    Default
    
    1
    
    Width of the stroke line when drawing polygons (in pixels). Deprecated, use "path" instead.
    
-   encodedpathCopy link to encodedpath
    
    Type: string
    
    deprecated
    
    Path in [Google Encoded Polyline Format](https://developers.google.com/maps/documentation/utilities/polylinealgorithm). Deprecated, use "path" instead.
    
-   shortestCopy link to shortest
    
    Type: boolean
    
    Default
    
    false
    
    Draw the shortest paths, allow to cross the dateline.
    

Responses

-   200
    
    Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
    
    Selected Content Type: image/png
    
-   400
    
    Out of bounds / Invalid format / Invalid image size
    
-   403
    
    Key is missing, invalid or restricted
    
-   404
    
    The item does not exist
    
-   414
    
    URI Too Long. Maximum allowed length is 8192 bytes.
    

Request Example for get/maps/_{mapId}_/static/_{lon}_,_{lat}_,_{zoom}_/_{width}_x_{height}__{scale}_._{format}_

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/static/1,1,1/1x1@2x.png?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/static/{lon},{lat},{zoom}/{width}x{height}{scale}.{format})

Status: 200Status: 400Status: 403Status: 404Status: 414

Show Schema 

```json
@filename
```

Copy

Copy

Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.

### Bounds-based image

​Copy link

Auth Required

Generates a raster image based on the given bounds.

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    
-   minxCopy link to minx
    
    Type: number
    
    required
    
    Longitude of the left (west) edge.
    
-   minyCopy link to miny
    
    Type: number
    
    required
    
    Latitude of the bottom (south) edge.
    
-   maxxCopy link to maxx
    
    Type: number
    
    required
    
    Longitude of the right (east) edge.
    
-   maxyCopy link to maxy
    
    Type: number
    
    required
    
    Latitude of the top (north) edge.
    
-   widthCopy link to width
    
    Type: integer
    
    min:  
    
    1
    
    max:  
    
    2048
    
    required
    
    Width of the image in pixels.
    
-   heightCopy link to height
    
    Type: integer
    
    min:  
    
    1
    
    max:  
    
    2048
    
    required
    
    Height of the image in pixels.
    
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
        
    

Query Parameters

-   paddingCopy link to padding
    
    Type: number
    
    Default
    
    0.1
    
    Ensures the autofitted bounds or features are comfortably visible in the resulting area. E.g. use 0.1 to add 10% margin (at least) of the size to each side.
    
-   pathCopy link to path
    
    Type: string
    
    Pattern
    
    `((fill|stroke|width|shortest)\:[^\|]+\|)*((enc:.+)|((-?\d+\.?\d*,-?\d+\.?\d*\|)+(-?\d+\.?\d*,-?\d+\.?\d*)))`
    
    Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static map with lines or polygons](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-lines/).
    
-   markersCopy link to markers
    
    Type: string
    
    Pattern
    
    `((icon|anchor|scale)\:[^\|]+\|)*((-?\d+\.?\d*,-?\d+\.?\d*(,[^\|]+)?\|)*(-?\d+\.?\d*,-?\d+\.?\d*(,[^\|]+)?))`
    
    Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static map with markers](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-markers/).
    
-   latlngCopy link to latlng
    
    Type: boolean
    
    Default
    
    false
    
    Use \[latitude, longitude\] order for coordinates instead of \[longitude, latitude\].
    
-   attributionCopy link to attribution
    
    Type: string enum
    
    Default
    
    bottomright
    
    Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
    
    values
    
    -   bottomright
        
    -   bottomleft
        
    -   topleft
        
    -   topright
        
    -   false
        
    
-   fillCopy link to fill
    
    Type: string
    
    deprecated
    
    Default
    
    rgba(255,255,255,0.4)
    
    Color to use as a fill when drawing polygons. Deprecated, use "path" instead.
    
-   strokeCopy link to stroke
    
    Type: string
    
    deprecated
    
    Default
    
    rgba(0,64,255,0.7)
    
    Color to use as a stroke when drawing polygons. Deprecated, use "path" instead.
    
-   widthCopy link to width
    
    Type: number
    
    deprecated
    
    Default
    
    1
    
    Width of the stroke line when drawing polygons (in pixels). Deprecated, use "path" instead.
    
-   encodedpathCopy link to encodedpath
    
    Type: string
    
    deprecated
    
    Path in [Google Encoded Polyline Format](https://developers.google.com/maps/documentation/utilities/polylinealgorithm). Deprecated, use "path" instead.
    
-   shortestCopy link to shortest
    
    Type: boolean
    
    Default
    
    false
    
    Draw the shortest paths, allow to cross the dateline.
    

Responses

-   200
    
    Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
    
    Selected Content Type: image/png
    
-   400
    
    Out of bounds / Invalid format / Invalid image size
    
-   403
    
    Key is missing, invalid or restricted
    
-   404
    
    The item does not exist
    
-   414
    
    URI Too Long. Maximum allowed length is 8192 bytes.
    

Request Example for get/maps/_{mapId}_/static/_{minx}_,_{miny}_,_{maxx}_,_{maxy}_/_{width}_x_{height}__{scale}_._{format}_

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/static/1,1,1,1/1x1@2x.png?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/static/{minx},{miny},{maxx},{maxy}/{width}x{height}{scale}.{format})

Status: 200Status: 400Status: 403Status: 404Status: 414

Show Schema 

```json
@filename
```

Copy

Copy

Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.

### Auto-fitted image

​Copy link

Auth Required

Generates a raster image based on the given features. The area is calculated so that all the paths and markers given in query are visible.

Path Parameters

-   mapIdCopy link to mapId
    
    Type: string
    
    required
    
    Example
    
    streets-v4
    
    Identifier of the map. See [MapTiler Maps](https://cloud.maptiler.com/maps/).
    
-   widthCopy link to width
    
    Type: integer
    
    min:  
    
    1
    
    max:  
    
    2048
    
    required
    
    Width of the image in pixels.
    
-   heightCopy link to height
    
    Type: integer
    
    min:  
    
    1
    
    max:  
    
    2048
    
    required
    
    Height of the image in pixels.
    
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
        
    

Query Parameters

-   paddingCopy link to padding
    
    Type: number
    
    Default
    
    0.1
    
    Ensures the autofitted bounds or features are comfortably visible in the resulting area. E.g. use 0.1 to add 10% margin (at least) of the size to each side.
    
-   pathCopy link to path
    
    Type: string
    
    Pattern
    
    `((fill|stroke|width|shortest)\:[^\|]+\|)*((enc:.+)|((-?\d+\.?\d*,-?\d+\.?\d*\|)+(-?\d+\.?\d*,-?\d+\.?\d*)))`
    
    Define path(s) to be drawn on top of the map. Can be used multiple times. See [Static map with lines or polygons](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-lines/).
    
-   markersCopy link to markers
    
    Type: string
    
    Pattern
    
    `((icon|anchor|scale)\:[^\|]+\|)*((-?\d+\.?\d*,-?\d+\.?\d*(,[^\|]+)?\|)*(-?\d+\.?\d*,-?\d+\.?\d*(,[^\|]+)?))`
    
    Define marker(s) to be drawn on top of the map. Can be used multiple times. See [Static map with markers](https://docs.maptiler.com/guides/maps-apis/static-maps/static-map-with-markers/).
    
-   latlngCopy link to latlng
    
    Type: boolean
    
    Default
    
    false
    
    Use \[latitude, longitude\] order for coordinates instead of \[longitude, latitude\].
    
-   attributionCopy link to attribution
    
    Type: string enum
    
    Default
    
    bottomright
    
    Changes the position of map attribution. If you disable the attribution make sure to display it in your application yourself (visibly).
    
    values
    
    -   bottomright
        
    -   bottomleft
        
    -   topleft
        
    -   topright
        
    -   false
        
    
-   fillCopy link to fill
    
    Type: string
    
    deprecated
    
    Default
    
    rgba(255,255,255,0.4)
    
    Color to use as a fill when drawing polygons. Deprecated, use "path" instead.
    
-   strokeCopy link to stroke
    
    Type: string
    
    deprecated
    
    Default
    
    rgba(0,64,255,0.7)
    
    Color to use as a stroke when drawing polygons. Deprecated, use "path" instead.
    
-   widthCopy link to width
    
    Type: number
    
    deprecated
    
    Default
    
    1
    
    Width of the stroke line when drawing polygons (in pixels). Deprecated, use "path" instead.
    
-   encodedpathCopy link to encodedpath
    
    Type: string
    
    deprecated
    
    Path in [Google Encoded Polyline Format](https://developers.google.com/maps/documentation/utilities/polylinealgorithm). Deprecated, use "path" instead.
    
-   shortestCopy link to shortest
    
    Type: boolean
    
    Default
    
    false
    
    Draw the shortest paths, allow to cross the dateline.
    

Responses

-   200
    
    Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
    
    Selected Content Type: image/png
    
-   400
    
    Out of bounds / Invalid format / Invalid image size
    
-   403
    
    Key is missing, invalid or restricted
    
-   404
    
    The item does not exist
    
-   414
    
    URI Too Long. Maximum allowed length is 8192 bytes.
    

Request Example for get/maps/_{mapId}_/static/auto/_{width}_x_{height}__{scale}_._{format}_

Shell Curl

```curl
curl 'https://api.maptiler.com/maps/streets-v4/static/auto/1x1@2x.png?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /maps/{mapId}/static/auto/{width}x{height}{scale}.{format})

Status: 200Status: 400Status: 403Status: 404Status: 414

Show Schema 

```json
@filename
```

Copy

Copy

Static map image. The content type matches the requested `format`: `image/png` for `png`, `image/jpeg` for `jpg`, and `image/webp` for `webp`.
