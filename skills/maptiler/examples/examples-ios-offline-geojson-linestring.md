# Source: https://docs.maptiler.com/mobile-sdk/ios/examples/offline-geojson-linestring/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Download map tiles along a specific route - Swift SDK | Mobile sdk | Mobile sdk ios | Ios"
description: "Offline API allows you to download map tiles along a specific route."
---

# Download map tiles along a specific route - Swift SDK

The MapTiler SDK for iOS provides a powerful Offline Pack API that allows you to download map tiles along a specific route defined by a GeoJSON LineString for use without an active internet connection.

Before you begin, ensure you have followed the [iOS Getting Started with Offline Pack API](https://docs.maptiler.com/mobile-sdk/ios/examples/offline-get-started/) to set up your project and obtain your API key.

## Offline Pack for a Route (GeoJSON LineString)

```swift
import MapTilerSDK

// Your GeoJSON LineString
let routeGeoJSON = """
{
    "type": "LineString",
    "coordinates": [
        [8.5417, 47.3769],
        [8.5427, 47.3779],
        [8.5437, 47.3789]
    ]
}
"""

Task {
    do {
        // Extract coordinates from GeoJSON
        let coordinates = try MTGeoJSONParser.extractCoordinates(from: routeGeoJSON)
        
        // Create the route definition with 1000m padding
        let routeDefinition = MTOfflineRegionDefinition(
            geometry: .route(coordinates),
            minZoom: 1,
            maxZoom: 12,
            referenceStyle: .streets,
            padding: 1000
        )
        
        // Create and download the pack
        let pack = try await MTOfflinePack.createPack(region: routeDefinition)
        await pack.download()
        print("Route download started")
    } catch {
        print("Error: \(error)")
    }
}
```

## Learn more

For more information browse our [API Reference](https://docs.maptiler.com/mobile-sdk/ios/api/)

Check out our [SDK Swift Examples](https://docs.maptiler.com/mobile-sdk/ios/examples/).

## Related examples

### [Offline getting started](https://docs.maptiler.com/mobile-sdk/ios/examples/offline-get-started/)

Examples

Offline Pack API that allows you to download map regions for use without an active internet connection.

### [Sources and Layers](https://docs.maptiler.com/mobile-sdk/ios/examples/sources-layers/)

Examples

Add and customize various map sources and layers in Swift.

### [Custom Map Style](https://docs.maptiler.com/mobile-sdk/ios/examples/custom-style/)

Examples

Add custom MapTiler Cloud styles to iOS Swift apps.

### [Connect Data to the Map](https://docs.maptiler.com/mobile-sdk/ios/examples/add-data/)

Examples

Visualize GeoJSON earthquake data using Swift SDK on iOS.
