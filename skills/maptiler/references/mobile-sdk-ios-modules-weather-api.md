# Source: https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "MapTiler Weather Swift API Reference - v1.0.1 | Mobile sdk | Mobile sdk ios | Ios | Mobile meteo"
description: "API reference for the MapTiler Weather Swift module. Classes, methods, and properties for adding weather layers to iOS maps built with MapTiler SDK Swift."
---

# MapTiler Weather Swift API Reference - v1.0.1

## Classes

The following classes are available globally.

-   `[MTColoringFragment](#/s:15MapTilerWeather18MTColoringFragmentC)`
    
    Base class for all coloring fragments.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTColoringFragment/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTColoringFragment : @unchecked Sendable, Codable
    ```
    
-   `[MTGradientColoringFragment](#/s:15MapTilerWeather26MTGradientColoringFragmentC)`
    
    A coloring fragment that uses a color gradient.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTGradientColoringFragment/)
    
    #### Declaration
    
    Swift
    
    ```
    public final class MTGradientColoringFragment : MTColoringFragment, @unchecked Sendable
    ```
    
-   `[MTIntensityLayer](#/s:15MapTilerWeather16MTIntensityLayerC)`
    
    The Intensity layer is a specialized implementation of a TileLayer configured to display scalar weather data (like precipitation, temperature, or radar) using coloring fragments.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTIntensityLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTIntensityLayer : MTTileLayer, @unchecked Sendable
    ```
    
-   `[MTParticleLayer](#/s:15MapTilerWeather15MTParticleLayerC)`
    
    A layer that displays animated particles for directional weather data.
    
    This layer serves as the base for particle-based animations, such as wind or ocean currents.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTParticleLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTParticleLayer : MTTileLayer, @unchecked Sendable
    ```
    
-   `[MTPrecipitationLayer](#/s:15MapTilerWeather20MTPrecipitationLayerC)`
    
    A layer that displays precipitation data.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTPrecipitationLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTPrecipitationLayer : MTIntensityLayer, @unchecked Sendable
    ```
    
-   `[MTPressureLayer](#/s:15MapTilerWeather15MTPressureLayerC)`
    
    A layer that displays atmospheric pressure data.
    
    The PressureLayer shows the atmospheric pressure in millibar (mbar) or hectopascal (hPa). Forecast for air pressure at mean sea level.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTPressureLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTPressureLayer : MTIntensityLayer, @unchecked Sendable
    ```
    
-   `[MTRadarLayer](#/s:15MapTilerWeather12MTRadarLayerC)`
    
    A layer that displays atmospheric radar reflectivity.
    
    The RadarLayer shows the atmospheric radar reflectivity in radar reflectivity factor (dBZ). Forecast for maximum composite radar reflectivity value.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTRadarLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTRadarLayer : MTIntensityLayer, @unchecked Sendable
    ```
    
-   `[MTTemperatureLayer](#/s:15MapTilerWeather18MTTemperatureLayerC)`
    
    A layer that displays atmospheric temperature.
    
    The TemperatureLayer shows the atmospheric temperature in centigrade (degree Celcius (°C)). Forecast for temperatures at 2 m above ground.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTTemperatureLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTTemperatureLayer : MTIntensityLayer, @unchecked Sendable
    ```
    
-   `[MTTileLayer](#/s:15MapTilerWeather11MTTileLayerC)`
    
    The TileLayer is the base class for weather layers that consist of multiple timeframes smoothly animated over time.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTTileLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTTileLayer : MTWeatherLayer, @unchecked Sendable
    ```
    
-   `[MTWeatherColorRamp](#/s:15MapTilerWeather18MTWeatherColorRampC)`
    
    Implementation of Color Ramp for MapTiler Weather SDK.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTWeatherColorRamp/)
    
    #### Declaration
    
    Swift
    
    ```
    public final class MTWeatherColorRamp : @unchecked Sendable, Codable
    ```
    
-   `[MTWeatherLayer](#/s:15MapTilerWeather14MTWeatherLayerC)`
    
    Base class for all MapTiler Weather layers.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTWeatherLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTWeatherLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
-   `[MTWindLayer](#/s:15MapTilerWeather11MTWindLayerC)`
    
    A layer that displays atmospheric wind speed and direction.
    
    The WindLayer shows the atmospheric wind speed in meter per second (m/s). Forecast for speed and direction at an altitude of 10 m above ground.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MTWindLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTWindLayer : MTParticleLayer, @unchecked Sendable
    ```
    
-   `[MapTilerWeatherModule](#/s:15MapTilerWeather0abC6ModuleC)`
    
    The MapTiler Weather module. Register this with your MTMapView to enable weather functionality.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Classes/MapTilerWeatherModule/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public class MapTilerWeatherModule : MTMapModule
    ```
    

## Enumerations

The following enumerations are available globally.

-   `[MTWeatherColorRampPreset](#/s:15MapTilerWeather24MTWeatherColorRampPresetO)`
    
    Meteorological color ramp presets
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Enums/MTWeatherColorRampPreset/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTWeatherColorRampPreset : String, Sendable, Codable, CaseIterable
    ```
    

## Structures

The following structures are available globally.

-   `[MTDecoderOptions](#/s:15MapTilerWeather16MTDecoderOptionsV)`
    
    Options for decoding weather data from raster tiles.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTDecoderOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTDecoderOptions : Sendable, Codable
    ```
    
-   `[MTIntensityValue](#/s:15MapTilerWeather16MTIntensityValueV)`
    
    Intensity value at a given location.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTIntensityValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTIntensityValue : Sendable
    ```
    
-   `[MTPrecipitationValue](#/s:15MapTilerWeather20MTPrecipitationValueV)`
    
    Precipitation value at a given location.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTPrecipitationValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPrecipitationValue : Sendable
    ```
    
-   `[MTPressureValue](#/s:15MapTilerWeather15MTPressureValueV)`
    
    Pressure value at a given location.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTPressureValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPressureValue : Sendable
    ```
    
-   `[MTRadarValue](#/s:15MapTilerWeather12MTRadarValueV)`
    
    Radar reflectivity value at a given location.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTRadarValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTRadarValue : Sendable
    ```
    
-   `[MTTemperatureValue](#/s:15MapTilerWeather18MTTemperatureValueV)`
    
    Temperature value at a given location.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTTemperatureValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTTemperatureValue : Sendable
    ```
    
-   `[MTWindValue](#/s:15MapTilerWeather11MTWindValueV)`
    
    Wind value at a given location.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MTWindValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTWindValue : Sendable
    ```
    
-   `[MapTilerWeather](#/s:15MapTilerWeatherAAV)`
    
    Undocumented
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/modules/weather/api/Structs/MapTilerWeather/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MapTilerWeather
    ```
