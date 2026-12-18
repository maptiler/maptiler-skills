# Source: https://docs.maptiler.com/cloud/api/other/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Other"
description: "MapTiler API endpoints for sprites, fonts, and OGC conformance."
---

# Other

The **Other API** provides auxiliary services and assets essential for vector map rendering, styling, and standard compliance. It includes map icons (**sprites**), typography (**fonts/glyphs**), and **OGC API conformance** declarations.

## How to use the API

-   In **vector map styles (`style.json`)**:
    -   **Sprites:** Reference the sprite sheet URL in the style’s `sprite` property (`https://api.maptiler.com/sprites/{spriteId}/sprite`). Renderers automatically append `.json`, `.png`, `@2x.json`, or `@2x.png` to load icons and patterns.
    -   **Fonts (glyphs):** Reference the glyphs URL template in the `glyphs` property (`https://api.maptiler.com/fonts/{fontstack}/{range}.pbf?key={key}`) to dynamically load font PBF ranges for map labels.
-   With **[MapTiler SDK JS](https://docs.maptiler.com/sdk-js/)** and **[MapLibre GL JS](https://docs.maptiler.com/maplibre/)**: Sprites and fonts defined in map styles are fetched and rendered automatically without manual network calls.
-   In **OGC-compliant GIS clients**: Query `/ogc/conformance` to verify supported OGC API - Tiles standards before connecting.
-   Directly from your applications: Request font ranges (e.g. `0-255.pbf`) or sprite assets directly for custom vector renderers or offline workflows.

Key

You need a **MapTiler API key** to use this service. [Get it here](https://cloud.maptiler.com/account/keys/) and [learn how to secure it](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key).

## Getting started

For practical guidance on working with sprites, fonts, and standards:

-   Learn how to [manage icon sets and sprites](https://docs.maptiler.com/guides/map-design/icons/manage-icon-sets/) for your maps.
-   Check the [Sprite specification](https://docs.maptiler.com/gl-style-specification/sprite/) and [Glyphs specification](https://docs.maptiler.com/gl-style-specification/glyphs/) in the MapTiler GL Style documentation.
-   Read about [OGC API - Tiles](https://docs.maptiler.com/guides/maps-apis/maps-platform/ogc-api-tiles/) for standards-based map services.

### Basic example

Here is how sprites and glyphs are defined within a vector map `style.json`:

```json
{
  "version": 8,
  "name": "Custom Style",
  "sprite": "https://api.maptiler.com/sprites/streets-v4/sprite",
  "glyphs": "https://api.maptiler.com/fonts/{fontstack}/{range}.pbf?key=YOUR_MAPTILER_API_KEY",
  "sources": {},
  "layers": []
}
```

## Other API reference

Configure your environment settings below to update code samples and live API tests:

-   **Server** – select where your requests go. Keep the default `api.maptiler.com` or use the [EU-based endpoint](https://docs.maptiler.com/guides/api/eu-based-api-endpoint/).
-   **Authentication** – enter your [API key](https://docs.maptiler.com/guides/credentials/api-key/). It will automatically populate code snippets and test requests (otherwise, placeholders are shown).
-   **Client Libraries** – select your preferred programming language of the code examples.

  Scalar API Reference

-   [
    
    Introduction
    
    ](#description/introduction)
-   [
    
    Other
    
    ](#tag/other)
    
    Close Group - Other
    
    -   [
        
        Sprites (icon sets)
        
        HTTP Method:  GET](#tag/other/GET/sprites/{spriteId}/sprite{scale}.{format})
    -   [
        
        Fonts (glyphs)
        
        HTTP Method:  GET](#tag/other/GET/fonts/{fontstack}/{start}-{end}.pbf)
    -   [
        
        OGC API conformance classes
        
        HTTP Method:  GET](#tag/other/GET/ogc/conformance)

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

## Other

​Copy link

Other Operations

-   get/sprites/{spriteId}/sprite{scale}.{format}
-   get/fonts/{fontstack}/{start}-{end}.pbf
-   get/ogc/conformance

### Sprites (icon sets)

​Copy link

Map icons (sprites) used to display the vector map.

Path Parameters

-   spriteIdCopy link to spriteId
    
    Type: string
    
    required
    
    Identifier of the sprite.
    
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
    

Request Example for get/sprites/_{spriteId}_/sprite_{scale}_._{format}_

Shell Curl

```curl
curl 'https://api.maptiler.com/sprites/{spriteId}/sprite@2x.png'
```

Copy

Copy

Test Request(get /sprites/{spriteId}/sprite{scale}.{format})

Status: 200

No Body

Sprite image or sprite index, depending on the requested `format`: `image/png` for `png`, `application/json` for `json`.

### Fonts (glyphs)

​Copy link

Auth Required

Generates the glyphs for the requested fonts. Used when displaying vector maps.

Path Parameters

-   fontstackCopy link to fontstack
    
    Type: string
    
    required
    
    Example
    
    Roboto Medium,Noto Sans Regular
    
    Font name, or more comma-separated names.
    
-   startCopy link to start
    
    Type: integer
    
    multiple of:  
    
    256
    
    required
    
    Example
    
    0
    
    Start of the glyph range.
    
-   endCopy link to end
    
    Type: integer
    
    required
    
    Example
    
    255
    
    End of the glyph range (last glyph index).
    

Responses

-   200
    
    Glyphs of the requested range, encoded as Protocol Buffers (`application/x-protobuf`).
    
    application/x-protobuf
    
-   400
    
    Invalid glyph range
    

Request Example for get/fonts/_{fontstack}_/_{start}_\-_{end}_.pbf

Shell Curl

```curl
curl 'https://api.maptiler.com/fonts/Roboto Medium,Noto Sans Regular/1-255.pbf?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /fonts/{fontstack}/{start}-{end}.pbf)

Status: 200Status: 400

No Body

Glyphs of the requested range, encoded as Protocol Buffers (`application/x-protobuf`).

### OGC API conformance classes

​Copy link

Auth Required

Declaration of the implemented conformance classes.

Responses

-   200
    
    List of the implemented OGC API conformance classes.
    
    application/json
    

Request Example for get/ogc/conformance

Shell Curl

```curl
curl 'https://api.maptiler.com/ogc/conformance?key=YOUR_MAPTILER_API_KEY'
```

Copy

Copy

Test Request(get /ogc/conformance)

Status: 200

Show Schema 

```json
string
```

Copy

Copy

List of the implemented OGC API conformance classes.
