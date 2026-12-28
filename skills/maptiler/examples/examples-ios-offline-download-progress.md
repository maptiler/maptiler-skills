# Source: https://docs.maptiler.com/mobile-sdk/ios/examples/offline-download-progress/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Track the progress and state of an offline pack download - Swift SDK | Mobile sdk | Mobile sdk ios | Ios"
description: "Offline API allows you to track the progress and state of an offline pack download."
---

# Track the progress and state of an offline pack download - Swift SDK

The MapTiler SDK for iOS provides a powerful Offline Pack API that allows you to track the progress and state of an offline pack download.

To track the progress and state of an offline pack download, you must implement the `MTOfflineDownloadDelegate` protocol and enable progress reporting.

Before you begin, ensure you have followed the [iOS Getting Started with Offline Pack API](https://docs.maptiler.com/mobile-sdk/ios/examples/offline-get-started/) to set up your project and obtain your API key.

## Tracking download progress

```swift
import MapTilerSDK

class DownloadObserver: MTOfflineDownloadDelegate {
    func offlinePack(_ pack: String, didChangeState state: MTOfflinePackState) {
        print("Pack \(pack) state changed to: \(state)")
    }

    func offlinePack(_ pack: String, didUpdateProgress progress: MTOfflinePackProgress) {
        let percent = String(format: "%.1f", progress.percentage * 100)
        print("Download progress: \(percent)% (\(progress.downloadedResources)/\(progress.totalResources) resources)")
    }

    func offlinePack(_ pack: String, didFailResource error: MTOfflineError, context: MTOfflineContext) {
        print("Resource failed: \(error)")
    }

    func offlinePack(_ pack: String, didSucceedResource context: MTOfflineContext) {
        // Resource downloaded successfully
    }
}

// Create your observer
let observer = DownloadObserver()

Task {
    do {
        // Create the pack (assuming `definition` is already created)
        let pack = try await MTOfflinePack.createPack(region: definition)
        
        // Set the delegate and enable reporting
        pack.setDelegate(observer)
        pack.setProgressReportingEnabled(true)
        
        // Start download
        await pack.download()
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

### [Offline for a route](https://docs.maptiler.com/mobile-sdk/ios/examples/offline-geojson-linestring/)

Examples

Offline API allows you to download map tiles along a specific route.

### [Custom Map Style](https://docs.maptiler.com/mobile-sdk/ios/examples/custom-style/)

Examples

Add custom MapTiler Cloud styles to iOS Swift apps.

### [Connect Data to the Map](https://docs.maptiler.com/mobile-sdk/ios/examples/add-data/)

Examples

Visualize GeoJSON earthquake data using Swift SDK on iOS.
