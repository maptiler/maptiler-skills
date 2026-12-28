# Source: https://docs.maptiler.com/mobile-sdk/ios/examples/weather-get-started/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Get started with the weather module - Swift SDK | Mobile sdk | Mobile sdk ios | Ios | Mobile meteo | Ios meteo"
description: "Add, query, and animate weather layers in an iOS app."
---

# Get started with the weather module - Swift SDK

This example shows how to set up the [Weather Swift module](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/) in a SwiftUI app, add a wind layer to the map, read weather values at a location, and animate the forecast.

![iPhone map showing the weather wind layer](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-wind/img/weather-wind.webp)

## Before you start

You need:

-   Xcode 16 or later
-   An app with MapTiler SDK Swift set up, as shown in [Get started](https://docs.maptiler.com/mobile-sdk/ios/examples/get-started/)
-   The Weather Swift module added to your project, as described in [Installation](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/#installation)
-   A [MapTiler API key](https://cloud.maptiler.com/account/keys/)

## 1\. Set your API key

Set your MapTiler API key once when the app starts, typically in your `App` struct or `AppDelegate`:

```swift
import SwiftUI
import MapTilerSDK

@main
struct YourApp: App {
    init() {
        Task {
            await MTConfig.shared.setAPIKey("YOUR_MAPTILER_API_KEY")
        }
    }

    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}
```

## 2\. Add a weather layer

Register `MapTilerWeatherModule` with your map view before the map loads, then add the weather layer once the map triggers the `didLoad` event:

```swift
import SwiftUI
import MapTilerSDK
import MapTilerWeather

struct ContentView: View {
    @State private var mapView = MTMapView()
    @State private var windLayer: MTWindLayer?

    var body: some View {
        MTMapViewContainer(map: mapView) {
            // Map content goes here
        }
        .didTriggerEvent { event, _ in
            if event == .didLoad {
                // Add the weather layer when the map is ready
                setupWeatherLayer()
            }
        }
        .onAppear {
            // Register the weather module
            mapView.registerModule(MapTilerWeatherModule())
        }
        .ignoresSafeArea()
    }

    private func setupWeatherLayer() {
        let layer = MTWindLayer(identifier: "wind-layer")

        // Optional: customize the layer
        layer.opacity(0.8)
             .size(2.0) // Particle size

        layer.addTo(mapView)
        self.windLayer = layer
    }
}
```

To show a different weather variable, use another layer class instead of `MTWindLayer`. See the examples for [temperature](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-temperature/), [precipitation](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-precipitation/), [radar](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-radar/), and [pressure](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-pressure/).

## Read weather values

Use `pickAt(lng:lat:)` to get the weather value at any coordinate. This example reads the temperature from a temperature layer:

```swift
import CoreLocation
import MapTilerWeather

func printTemperature(at coordinate: CLLocationCoordinate2D, from layer: MTTemperatureLayer) async {
    do {
        if let temperature = try await layer.pickAt(
            lng: coordinate.longitude,
            lat: coordinate.latitude
        ) {
            print("Temperature: \(temperature.value) °C")
        }
    } catch {
        print("Failed to pick weather data: \(error)")
    }
}
```

Each layer returns its own value type. For example, [`MTWindValue`](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTWindValue/) contains the wind speed and direction. The [API reference](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/) lists the values of every layer.

## Animate the forecast

Weather layers can play the forecast over time. `animateByFactor(_:)` sets how many seconds of forecast play per real second, and `setAnimationTime(_:)` jumps to a specific time:

```swift
// Play 1 hour of forecast per second
windLayer?.animateByFactor(3600)

// Pause the animation
windLayer?.animateByFactor(0)

// Show the forecast for a specific time
windLayer?.setAnimationTime(Date())
```

These methods only take effect once the layer is on the map, so call them after `addTo(_:)`.

## Learn more

-   If you are new to MapTiler SDK Swift, follow [Getting started with MapTiler SDK Swift](https://docs.maptiler.com/mobile-sdk/ios/examples/get-started/) to set up your first map.
-   The [Weather Swift API reference](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/) documents every layer class, option, and color ramp preset.
-   Browse all the [MapTiler SDK Swift examples](https://docs.maptiler.com/mobile-sdk/ios/examples/).

## Related examples

### [Weather wind layer](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-wind/)

Examples

Show animated wind speed and direction on iOS maps.

### [Weather temperature layer](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-temperature/)

Examples

Show color-coded air temperature on iOS maps.

### [Weather precipitation layer](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-precipitation/)

Examples

Show rain and snow intensity on iOS maps.
