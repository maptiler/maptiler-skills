# Source: https://docs.maptiler.com/mobile-sdk/android/modules/weather/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Weather Kotlin module | Mobile sdk | Mobile sdk android | Android | Mobile meteo"
description: "Add animated weather layers to Android maps."
---

# Weather Kotlin module

 ![GitHubLogo](https://docs.maptiler.com/assets/img/github.svg) [maptiler/maptiler-weather-kotlin](https://github.com/maptiler/maptiler-weather-kotlin)

The MapTiler Weather Kotlin module adds weather layers to maps built with [MapTiler SDK Kotlin](https://docs.maptiler.com/mobile-sdk/android/). It shows MapTiler weather forecast data as animated layers, and lets you read the weather value at any location on the map.

Tip

If you’re new to weather visualization, go to [How to make weather maps](https://docs.maptiler.com/guides/maps-apis/weather/how-to-make-weather-maps/) for a short intro including where to get weather data.

## Installation

The module works on top of MapTiler SDK Kotlin 2.3.0 or later and needs Android 8.0 (API level 26) or later. It’s published on Maven Central, so make sure `mavenCentral()` is in your repositories. Then add the dependency to your app’s `build.gradle.kts`:

```kotlin
dependencies {
    implementation("com.maptiler:maptiler-sdk-kotlin:2.7.0")
    implementation("com.maptiler:maptiler-weather-kotlin:1.0.1")
}
```

If you use Groovy, add it to your `build.gradle` instead:

```groovy
dependencies {
    implementation 'com.maptiler:maptiler-sdk-kotlin:2.7.0'
    implementation 'com.maptiler:maptiler-weather-kotlin:1.0.1'
}
```

## Quick start 🚀

Register the weather module with your map controller, then add a weather layer to the map:

```kotlin
import com.maptiler.maptilersdk.map.MTMapViewController
import com.maptiler.maptilerweather.MTWindLayer
import com.maptiler.maptilerweather.MapTilerWeatherModule

val controller = MTMapViewController(context).apply {
    registerModule(MapTilerWeatherModule(context))
}

// After the map view is set up with this controller
val windLayer = MTWindLayer()
windLayer.addTo(controller)
```

For a complete Jetpack Compose app that also reads weather values and animates the forecast, see the [Weather get started example](https://docs.maptiler.com/mobile-sdk/android/examples/weather-get-started/).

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

-   **Animation:** Play the forecast over time with `animateByFactor()`, or jump to a specific time with `setAnimationTime()`.
-   **Values at a location:** Get the weather value at any coordinate with `pickAt(lng, lat)`. It’s a suspend function, so call it from a coroutine.
-   **Colors:** Change the layer colors with `colorRamp()`, using one of the built-in color ramp presets or your own.

## Examples

The [examples](https://docs.maptiler.com/mobile-sdk/android/modules/weather/examples/) show each weather layer in a complete Jetpack Compose app, ready to copy.

## API reference

The [API reference](https://docs.maptiler.com/mobile-sdk/android/modules/weather/api/) documents every class, method, and property of the module, including all the layer options and color ramp presets.
