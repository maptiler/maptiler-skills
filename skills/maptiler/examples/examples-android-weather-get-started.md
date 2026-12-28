# Source: https://docs.maptiler.com/mobile-sdk/android/examples/weather-get-started/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Get started with the weather module - Kotlin SDK | Mobile sdk | Mobile sdk android | Android | Mobile meteo | Android meteo"
description: "Add, query, and animate weather layers in an Android app."
---

# Get started with the weather module - Kotlin SDK

This example shows how to set up the [Weather Kotlin module](https://docs.maptiler.com/mobile-sdk/android/modules/weather/) in a Jetpack Compose app, add a wind layer to the map, read weather values at a location, and animate the forecast.

![Android map showing the weather wind layer](https://docs.maptiler.com/mobile-sdk/android/examples/weather-wind/img/weather-wind.webp)

## Before you start

You need:

-   Android Studio and JDK 17 or later
-   An app with MapTiler SDK Kotlin set up, as shown in [Getting started](https://docs.maptiler.com/mobile-sdk/android/examples/get-started/)
-   The Weather Kotlin module added to your project, as described in [Installation](https://docs.maptiler.com/mobile-sdk/android/modules/weather/#installation)
-   A [MapTiler API key](https://cloud.maptiler.com/account/keys/)

## 1\. Set your API key

Set your MapTiler API key once when the app starts, before you create the first map. For example, in your `Application` class or main activity:

```kotlin
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import com.maptiler.maptilersdk.MTConfig

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        MTConfig.apiKey = "YOUR_MAPTILER_API_KEY"

        setContent {
            WeatherMap()
        }
    }
}
```

## 2\. Add a weather layer

Register `MapTilerWeatherModule` with the map controller when you create it, then add the weather layer with `addTo()`. The layer waits until the map and the weather module are ready, so you can call `addTo()` right away:

```kotlin
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import com.maptiler.maptilersdk.map.LngLat
import com.maptiler.maptilersdk.map.MTMapOptions
import com.maptiler.maptilersdk.map.MTMapView
import com.maptiler.maptilersdk.map.MTMapViewController
import com.maptiler.maptilersdk.map.style.MTMapReferenceStyle
import com.maptiler.maptilerweather.MTWindLayer
import com.maptiler.maptilerweather.MapTilerWeatherModule

@Composable
fun WeatherMap() {
    val context = LocalContext.current
    val controller = remember {
        MTMapViewController(context).apply {
            // Register the weather module
            registerModule(MapTilerWeatherModule(context))
        }
    }

    val options = remember {
        MTMapOptions(
            center = LngLat(9.0, 48.0),
            zoom = 3.0,
        )
    }

    val windLayer = remember {
        // Optional: customize the layer
        MTWindLayer("wind-layer")
            .opacity(0.8)
            .size(2.0) // Particle size
    }

    MTMapView(
        referenceStyle = MTMapReferenceStyle.DATAVIZ,
        options = options,
        controller = controller,
        modifier = Modifier.fillMaxSize(),
    )

    LaunchedEffect(controller) {
        windLayer.addTo(controller)
    }
}
```

Keep the layer in `remember` and add it inside `LaunchedEffect`, so Compose doesn’t create and add a new layer each time the screen recomposes.

To show a different weather variable, use another layer class instead of `MTWindLayer`. See the examples for [temperature](https://docs.maptiler.com/mobile-sdk/android/examples/weather-temperature/), [precipitation](https://docs.maptiler.com/mobile-sdk/android/examples/weather-precipitation/), [radar](https://docs.maptiler.com/mobile-sdk/android/examples/weather-radar/), and [pressure](https://docs.maptiler.com/mobile-sdk/android/examples/weather-pressure/).

## Read weather values

Use `pickAt(lng, lat)` to get the weather value at any coordinate. It’s a suspend function, so call it from a coroutine. This example reads the temperature from a temperature layer:

```kotlin
import com.maptiler.maptilerweather.MTTemperatureLayer

suspend fun printTemperature(layer: MTTemperatureLayer, lng: Double, lat: Double) {
    try {
        val temperature = layer.pickAt(lng, lat)
        if (temperature != null) {
            println("Temperature: ${temperature.value} °C")
        }
    } catch (e: Exception) {
        println("Failed to pick weather data: ${e.message}")
    }
}
```

Each layer returns its own value type. For example, [`MTWindValue`](https://docs.maptiler.com/mobile-sdk/android/modules/weather/api/-map-tiler-weather/com.maptiler.maptilerweather/-m-t-wind-value/) contains the wind speed and direction. The [API reference](https://docs.maptiler.com/mobile-sdk/android/modules/weather/api/) lists the values of every layer.

## Animate the forecast

Weather layers can play the forecast over time. `animateByFactor()` sets how many seconds of forecast play per real second, and `setAnimationTime()` jumps to a specific time:

```kotlin
import java.util.Date

// Play 1 hour of forecast per second
windLayer.animateByFactor(3600.0)

// Pause the animation
windLayer.animateByFactor(0.0)

// Show the forecast for a specific time
windLayer.setAnimationTime(Date())
```

These methods only take effect once the layer is on the map. To start the animation as soon as the weather data loads, call them from the `onSourceReady` callback, before you add the layer:

```kotlin
LaunchedEffect(controller) {
    windLayer.onSourceReady = {
        windLayer.animateByFactor(3600.0)
    }
    windLayer.addTo(controller)
}
```

## Learn more

-   If you are new to MapTiler SDK Kotlin, follow [Getting started with MapTiler SDK Kotlin](https://docs.maptiler.com/mobile-sdk/android/examples/get-started/) to set up your first map.
-   The [Weather Kotlin API reference](https://docs.maptiler.com/mobile-sdk/android/modules/weather/api/) documents every layer class, option, and color ramp preset.
-   Browse all the [MapTiler SDK Kotlin examples](https://docs.maptiler.com/mobile-sdk/android/examples/).

## Related examples

### [Weather wind layer](https://docs.maptiler.com/mobile-sdk/android/examples/weather-wind/)

Examples

Show animated wind speed and direction on Android maps.

### [Weather temperature layer](https://docs.maptiler.com/mobile-sdk/android/examples/weather-temperature/)

Examples

Show color-coded air temperature on Android maps.

### [Weather precipitation layer](https://docs.maptiler.com/mobile-sdk/android/examples/weather-precipitation/)

Examples

Show rain and snow intensity on Android maps.
