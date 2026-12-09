# Source: https://docs.maptiler.com/server/api/other/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Other"
description: "Documentation for auxiliary endpoints available in MapTiler Server API."
---

# Other

## Other API reference

  Scalar API Reference

-   [
    
    Introduction
    
    ](#description/introduction)
-   [
    
    Other
    
    ](#tag/other)
    
    Close Group - Other
    
    -   [
        
        Font glyphs
        
        HTTP Method:  GET](#tag/other/GET/fonts/{fontstack}/{start}-{end}.pbf)
    -   [
        
        OGC API conformance classes
        
        HTTP Method:  GET](#tag/other/GET/ogc/conformance)

[Powered by Scalar](https://www.scalar.com)

v4.9.0

OpenAPI 3.1.0

# MapTiler Server API

[Support](mailto:support@maptiler.com)

[](https://support.maptiler.com)

[MapTiler Server License Agreement](https://www.maptiler.com/server/license/)

[Terms of Service](https://www.maptiler.com/server/license/)

Server

Server:http://{host}/api

host

MapTiler Server API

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

Miscellaneous endpoints that don't belong to another category.

Other Operations

-   get/fonts/{fontstack}/{start}-{end}.pbf
-   get/ogc/conformance

### Font glyphs

​Copy link

Generates the glyphs for the requested fonts. Used when displaying vector maps.

Path Parameters

-   fontstackCopy link to fontstack
    
    Type: string
    
    required
    
    Font name, or more comma-separated names.
    
-   startCopy link to start
    
    Type: integer
    
    multiple of:  
    
    256
    
    required
    
    Start of the glyph range.
    
-   endCopy link to end
    
    Type: integer
    
    required
    
    End of the glyph range (last glyph index).
    

Responses

-   200
    
    OK
    
    application/x-protobuf
    
-   400
    
    Invalid glyph range
    

Request Example for get/fonts/_{fontstack}_/_{start}_\-_{end}_.pbf

Shell Curl

```curl
curl 'http://localhost:3650/api/fonts/{fontstack}/1-1.pbf'
```

Copy

Copy

Status: 200Status: 400

No Body

OK

### OGC API conformance classes

​Copy link

Declaration of the implemented conformance classes.

Responses

-   200
    
    OK
    
    application/json
    
-   404
    
    The item does not exist
    

Request Example for get/ogc/conformance

Shell Curl

```curl
curl http://localhost:3650/api/ogc/conformance
```

Copy

Copy

Status: 200Status: 404

Show Schema 

```json
string
```

Copy

Copy

OK

![](https://docs.maptiler.com/assets/img/open-api.png)

Using the OpenAPI Specification?

Get the [openapi.yaml](https://docs.maptiler.com/_data/server/api/openapi.yml)
