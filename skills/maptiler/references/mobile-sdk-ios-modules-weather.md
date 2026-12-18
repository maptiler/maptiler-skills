# Source: https://docs.maptiler.com/mobile-sdk/ios/modules/weather/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Weather Swift module | Mobile sdk | Mobile sdk ios | Ios | Mobile meteo"
description: "Add animated weather layers to iOS maps."
---

# Weather Swift module

 ![GitHubLogo](https://docs.maptiler.com/assets/img/github.svg) [maptiler/maptiler-weather-swift](https://github.com/maptiler/maptiler-weather-swift)

The MapTiler Weather Swift module adds weather layers to maps built with [MapTiler SDK Swift](https://docs.maptiler.com/mobile-sdk/ios/). It shows MapTiler weather forecast data as animated layers, and lets you read the weather value at any location on the map.

Tip

If you’re new to weather visualization, go to [How to make weather maps](https://docs.maptiler.com/guides/maps-apis/weather/how-to-make-weather-maps/) for a short intro including where to get weather data.

## Installation

The module is a separate Swift package that works on top of MapTiler SDK Swift and needs iOS 15 or later. Add it with Swift Package Manager:

```swift
dependencies: [
    .package(url: "https://github.com/maptiler/maptiler-weather-swift.git", from: "1.0.1")
]
```

In Xcode, add the package from `https://github.com/maptiler/maptiler-weather-swift.git` instead. Then link both `MapTilerSDK` and `MapTilerWeather` to your app target.

## Quick start 🚀

Register the weather module with your map view, then add a weather layer once the map has loaded:

```swift
import MapTilerSDK
import MapTilerWeather

mapView.registerModule(MapTilerWeatherModule())

// After the map has loaded
let windLayer = MTWindLayer()
windLayer.addTo(mapView)
```

For a complete SwiftUI app that also reads weather values and animates the forecast, see the [Weather get started example](https://docs.maptiler.com/mobile-sdk/ios/examples/weather-get-started/).

## Weather layers

Each weather variable has its own layer class:

| Layer | Shows | Unit |
| --- | --- | --- |
| `MTWindLayer` | Wind speed and direction at 10 m above ground, as animated particles | m/s |
| `MTTemperatureLayer` | Air temperature at 2 m above ground | °C |
| `MTPrecipitationLayer` | Precipitation | mm/h |
| `MTRadarLayer` | Radar reflectivity | dBZ |
| `MTPressureLayer` | Air pressure at mean sea level | hPa |

All layers share the same basic tools:

-   **Animation:** Play the forecast over time with `animateByFactor(_:)`, or jump to a specific time with `setAnimationTime(_:)`.
-   **Values at a location:** Get the weather value at any coordinate with `pickAt(lng:lat:)`.
-   **Colors:** Change the layer colors with `colorRamp(_:)`, using one of the built-in color ramp presets or your own.

## Examples

The [examples](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/examples/) show each weather layer in a complete SwiftUI app, ready to copy.

## API reference

The [API reference](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/) documents every class, method, and property of the module, including all the layer options and color ramp presets.
