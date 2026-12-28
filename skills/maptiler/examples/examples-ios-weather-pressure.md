# Source: https://docs.maptiler.com/mobile-sdk/ios/examples/weather-pressure/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Display a weather pressure layer - Swift SDK | Mobile sdk | Mobile sdk ios | Ios | Mobile meteo | Ios meteo"
description: "Show air pressure at sea level on iOS maps."
---

# Display a weather pressure layer - Swift SDK

This example shows how to add a pressure layer to the map with the [Weather Swift module](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/). The pressure layer shows the air pressure at mean sea level, in hPa, as a color-coded map.

![iPhone map showing the weather pressure layer](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-pressure/img/weather-pressure.webp)

To run it, add the Weather Swift module to your project as described in [Installation](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/#installation). If you are new to the module, start with [Get started with the weather module](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-get-started/).

```swift
import SwiftUI
import MapTilerSDK
import MapTilerWeather

struct PressureLayerView: View {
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
                // Create and add the pressure layer
                let pressureLayer = MTPressureLayer()
                pressureLayer.addTo(mapView)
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

To read the pressure at a location, call `pickAt(lng:lat:)` on the layer. It returns an [`MTPressureValue`](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTPressureValue/). For the options of the layer, see [`MTPressureLayer`](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTPressureLayer/) in the API reference.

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
