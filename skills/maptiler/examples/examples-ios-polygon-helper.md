# Source: https://docs.maptiler.com/mobile-sdk/ios/examples/polygon-helper/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Polygon Helper - Swift SDK | Mobile sdk | Mobile sdk ios | Ios"
description: "Add polygon features to maps using Swift layer helpers."
---

# Polygon Helper - Swift SDK

This example show how to render Polygon/Multipolygon features with styles options like fill, optional pattern, and outline.

The vector layer helpers take your data and styling options and create the right source + layers on the current map style with minimal code. Helpers normalize sensible defaults like zoom range, outlines, etc. so you can get results quickly.

![Polygon Helper - Swift SDK](https://docs.maptiler.com/mobile-sdk/ios/assets/img/thumbnails/polygon-helper.png)

## Basic flow

This example show how to render Polygon/Multipolygon features with fill, optional pattern, and outline.

```swift
import MapTilerSDK

// Assume you have an MTMapView already on screen
let mapView: MTMapView = ...

Task { @MainActor in
    guard let style = mapView.style else { return }

    let helper = MTPolygonLayerHelper(style)

    let polygonOptions = MTPolygonLayerOptions(
        data: "...GeoJSON polygon(s)...", // URL or inline string
        fillColor: "#1e90ff",
        fillOpacity: 0.5,
        outline: true,
        outlineColor: "white",
        outlineWidth: 1.2,
        outlineOpacity: 0.9
    )

    await helper.addPolygon(polygonOptions)
}
```

## Learn more

Check the [MTPolygonLayerHelper](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Classes/MTPolygonLayerHelper/) reference to understand how to create and manage point layers.

Review [MTPolygonLayerOptions](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Structs/MTPolygonLayerOptions/) to explore all available configuration options.

## Related examples

### [Point Helper](https://docs.maptiler.com/mobile-sdk/ios/examples/point-helper/)

Examples

Add point features and clustering using Swift layer helpers.

### [Polyline Helper](https://docs.maptiler.com/mobile-sdk/ios/examples/polyline-helper/)

Examples

Add polyline features to maps using Swift layer helpers.

### [Heatmap Helper](https://docs.maptiler.com/mobile-sdk/ios/examples/heatmap-helper/)

Examples

Aggregate point features into heatmaps using Swift SDK helpers.

### [Point Helper Clusters](https://docs.maptiler.com/mobile-sdk/ios/examples/point-helper-cluster/)

Examples

Generate cluster maps using the point layer helper defaults.
