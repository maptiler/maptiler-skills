# Source: https://docs.maptiler.com/mobile-sdk/ios/examples/point-helper/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Point Helper - Swift SDK | Mobile sdk | Mobile sdk ios | Ios"
description: "Add point features and clustering using Swift layer helpers."
---

# Point Helper - Swift SDK

This example show how to render point features as circles with clustering and labels.

The vector layer helpers take your data and styling options and create the right source + layers on the current map style with minimal code. Helpers normalize sensible defaults like zoom range, outlines, etc. so you can get results quickly.

![Point Helper - Swift SDK](https://docs.maptiler.com/mobile-sdk/ios/assets/img/thumbnails/point-helper.png)

## Basic flow

This example show how to render point features as circles

```swift
import MapTilerSDK

// Assume you have an MTMapView already on screen
let mapView: MTMapView = ...

Task { @MainActor in
    guard let style = mapView.style else { return }

    // 1) Pick the helper for your geometry type
    let pointHelper = MTPointLayerHelper(style)

    // 2) Provide data + options
    let options = MTPointLayerOptions(
        data: "https://docs.maptiler.com/sdk-js/assets/earthquakes.geojson",
        pointColor: "#1e90ff",
        pointRadius: 6,
        outline: true,
        outlineColor: "white",
        outlineWidth: 1
    )

    // 3) Add the layer
    await pointHelper.addPoint(options)
}
```

## Points with clustering and labels

```swift
import MapTilerSDK

// Assume you have an MTMapView already on screen
let mapView: MTMapView = ...

Task { @MainActor in
    guard let style = mapView.style else { return }

    let helper = MTPointLayerHelper(style)

    // Simple points
    let points = MTPointLayerOptions(
        data: "https://docs.maptiler.com/sdk-js/assets/earthquakes.geojson",
        pointColor: "#1e90ff",
        pointRadius: 6,
        pointOpacity: 0.9,
        outline: true,
        outlineColor: "white",
        outlineWidth: 1
    )
    await helper.addPoint(points)

    // With labels and clustering
    let clustered = MTPointLayerOptions(
        data: "https://docs.maptiler.com/sdk-js/assets/earthquakes.geojson",
        cluster: true,
        showLabel: true,
        labelColor: "#111111"
    )
    await helper.addPoint(clustered)
}
```

## Learn more

Check the [MTPointLayerHelper](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Classes/MTPointLayerHelper/) reference to understand how to create and manage point layers.

Review [MTPointLayerOptions](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Structs/MTPointLayerOptions/) to explore all available configuration options.

## Related examples

### [Polyline Helper](https://docs.maptiler.com/mobile-sdk/ios/examples/polyline-helper/)

Examples

Add polyline features to maps using Swift layer helpers.

### [Polygon Helper](https://docs.maptiler.com/mobile-sdk/ios/examples/polygon-helper/)

Examples

Add polygon features to maps using Swift layer helpers.

### [Heatmap Helper](https://docs.maptiler.com/mobile-sdk/ios/examples/heatmap-helper/)

Examples

Aggregate point features into heatmaps using Swift SDK helpers.

### [Point Helper Clusters](https://docs.maptiler.com/mobile-sdk/ios/examples/point-helper-cluster/)

Examples

Generate cluster maps using the point layer helper defaults.
