# Source: https://docs.maptiler.com/mobile-sdk/ios/examples/weather-radar/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Display a weather radar layer - Swift SDK | Mobile sdk | Mobile sdk ios | Ios | Mobile meteo | Ios meteo"
description: "Show weather radar reflectivity on iOS maps."
---

# Display a weather radar layer - Swift SDK

This example shows how to add a radar layer to the map with the [Weather Swift module](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/). The radar layer shows the forecast radar reflectivity, in dBZ, which indicates where precipitation is and how strong it is.

![iPhone map showing the weather radar layer](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-radar/img/weather-radar.webp)

To run it, add the Weather Swift module to your project as described in [Installation](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/#installation). If you are new to the module, start with [Get started with the weather module](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-get-started/).

```swift
import SwiftUI
import MapTilerSDK
import MapTilerWeather

struct RadarLayerView: View {
    init() {
        // Best practice: set the MapTiler API key on app startup instead of in init
        // Replace with your MapTiler API key
        Task { await MTConfig.shared.setAPIKey("YOUR_MAPTILER_API_KEY") }
    }

    @State private var mapView = MTMapView()

    var body: some View {
        MTMapViewContainer(map: mapView) {
            // Map content goes here
        }
        .referenceStyle(.dataviz)
        .styleVariant(.light)
        .didTriggerEvent { event, _ in
            if event == .didLoad {
                // Create and add the radar layer
                let radarLayer = MTRadarLayer()
                radarLayer.addTo(mapView)
            }
        }
        .onAppear {
            // Register the weather module
            mapView.registerModule(MapTilerWeatherModule())
        }
        .ignoresSafeArea()
    }
}
```

To read the radar reflectivity at a location, call `pickAt(lng:lat:)` on the layer. It returns an [`MTRadarValue`](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTRadarValue/). For the options of the layer, see [`MTRadarLayer`](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTRadarLayer/) in the API reference.

## Learn more

-   [Get started with the weather module](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-get-started/) explains how to set the API key, add a layer, read values, and animate the forecast.
-   If you are new to MapTiler SDK Swift, follow [Getting started with MapTiler SDK Swift](https://docs.maptiler.com/mobile-sdk/ios/examples/get-started/) to set up your first map.
-   The [Weather Swift API reference](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/) documents every layer class, option, and color ramp preset.
-   Browse all the [MapTiler SDK Swift examples](https://docs.maptiler.com/mobile-sdk/ios/examples/).

## Related examples

### [Weather get started](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-get-started/)

Examples

Add, query, and animate weather layers in an iOS app.

### [Weather wind layer](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-wind/)

Examples

Show animated wind speed and direction on iOS maps.

### [Weather temperature layer](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-temperature/)

Examples

Show color-coded air temperature on iOS maps.
