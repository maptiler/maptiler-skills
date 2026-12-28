# Source: https://docs.maptiler.com/mobile-sdk/android/examples/weather-precipitation/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Display a weather precipitation layer - Kotlin SDK | Mobile sdk | Mobile sdk android | Android | Mobile meteo | Android meteo"
description: "Show rain and snow intensity on Android maps."
---

# Display a weather precipitation layer - Kotlin SDK

This example shows how to add a precipitation layer to the map with the [Weather Kotlin module](https://docs.maptiler.com/mobile-sdk/android/modules/weather/). The precipitation layer shows the intensity of rain and snow, in mm/h.

![Android map showing the weather precipitation layer](https://docs.maptiler.com/mobile-sdk/android/examples/weather-precipitation/img/weather-precipitation.webp)

To run it, add the Weather Kotlin module to your project as described in [Installation](https://docs.maptiler.com/mobile-sdk/android/modules/weather/#installation). If you are new to the module, start with [Get started with the weather module](https://docs.maptiler.com/mobile-sdk/android/examples/weather-get-started/).

```kotlin
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import com.maptiler.maptilersdk.MTConfig
import com.maptiler.maptilersdk.map.LngLat
import com.maptiler.maptilersdk.map.MTMapOptions
import com.maptiler.maptilersdk.map.MTMapView
import com.maptiler.maptilersdk.map.MTMapViewController
import com.maptiler.maptilersdk.map.style.MTMapReferenceStyle
import com.maptiler.maptilersdk.map.style.MTMapStyleVariant
import com.maptiler.maptilerweather.MTPrecipitationLayer
import com.maptiler.maptilerweather.MapTilerWeatherModule

class PrecipitationLayerActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Best practice: set the MapTiler API key once when the app starts
        // Replace with your MapTiler API key
        MTConfig.apiKey = "YOUR_MAPTILER_API_KEY"

        setContent {
            PrecipitationLayerView()
        }
    }
}

@Composable
fun PrecipitationLayerView() {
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

    MTMapView(
        referenceStyle = MTMapReferenceStyle.DATAVIZ,
        options = options,
        controller = controller,
        modifier = Modifier.fillMaxSize(),
        styleVariant = MTMapStyleVariant.LIGHT,
    )

    LaunchedEffect(controller) {
        // Create and add the precipitation layer
        val precipitationLayer = MTPrecipitationLayer()
        precipitationLayer.addTo(controller)
    }
}
```

To read the precipitation at a location, call `pickAt(lng, lat)` on the layer from a coroutine. It returns an [`MTPrecipitationValue`](https://docs.maptiler.com/mobile-sdk/android/modules/weather/api/-map-tiler-weather/com.maptiler.maptilerweather/-m-t-precipitation-value/). For the options of the layer, see [`MTPrecipitationLayer`](https://docs.maptiler.com/mobile-sdk/android/modules/weather/api/-map-tiler-weather/com.maptiler.maptilerweather/-m-t-precipitation-layer/) in the API reference.

## Learn more

-   [Get started with the weather module](https://docs.maptiler.com/mobile-sdk/android/examples/weather-get-started/) explains how to set the API key, add a layer, read values, and animate the forecast.
-   If you are new to MapTiler SDK Kotlin, follow [Getting started with MapTiler SDK Kotlin](https://docs.maptiler.com/mobile-sdk/android/examples/get-started/) to set up your first map.
-   The [Weather Kotlin API reference](https://docs.maptiler.com/mobile-sdk/android/modules/weather/api/) documents every layer class, option, and color ramp preset.
-   Browse all the [MapTiler SDK Kotlin examples](https://docs.maptiler.com/mobile-sdk/android/examples/).

## Related examples

### [Weather get started](https://docs.maptiler.com/mobile-sdk/android/examples/weather-get-started/)

Examples

Add, query, and animate weather layers in an Android app.

### [Weather wind layer](https://docs.maptiler.com/mobile-sdk/android/examples/weather-wind/)

Examples

Show animated wind speed and direction on Android maps.

### [Weather temperature layer](https://docs.maptiler.com/mobile-sdk/android/examples/weather-temperature/)

Examples

Show color-coded air temperature on Android maps.
