# Source: https://docs.maptiler.com/mobile-sdk/ios/api/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "MapTiler SDK Swift API Reference | Mobile sdk | Mobile sdk ios | Ios"
description: "Complete API reference for MapTiler Swift SDK. Detailed technical documentation for integrating high-performance, interactive vector maps into native iOS applications."
---

# MapTiler SDK Swift API Reference

## Actors

The following actors are available globally.

-   `[MTConfig](#/s:11MapTilerSDK8MTConfigC)`
    
    Object representing the SDK global settings.
    
    Exposes properties and options such as API Key and caching preferences.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Actors/MTConfig/)
    
    #### Declaration
    
    Swift
    
    ```
    public actor MTConfig
    ```
    
-   `[MTOfflinePack](#/s:11MapTilerSDK13MTOfflinePackC)`
    
    Represents a downloadable offline region.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Actors/MTOfflinePack/)
    
    #### Declaration
    
    Swift
    
    ```
    public actor MTOfflinePack
    ```
    

## Classes

The following classes are available globally.

-   `[MTCustomAnnotationView](#/c:@M@MapTilerSDK@objc\(cs\)MTCustomAnnotationView)`
    
    Subclassable view for adding custom annotations to the map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTCustomAnnotationView/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    open class MTCustomAnnotationView : UIView, @preconcurrency MTAnnotation
    ```
    
    ```
    extension MTCustomAnnotationView: @preconcurrency MTMapViewContent
    ```
    
-   `[MTMarker](#/s:11MapTilerSDK8MTMarkerC)`
    
    Annotation element that can be added to the map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTMarker/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTMarker : MTAnnotation, MTMapViewContent, @unchecked Sendable
    ```
    
-   `[MTTextPopup](#/s:11MapTilerSDK11MTTextPopupC)`
    
    Basic text popup.
    
    Can be attached to MTMarker or standalone.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTTextPopup/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTTextPopup : MTAnnotation, MTMapViewContent, @unchecked Sendable
    ```
    
-   `[MTBenchmark](#/s:11MapTilerSDK11MTBenchmarkC)`
    
    Basic benchmarking class.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTBenchmark/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public final class MTBenchmark : MTMapViewDelegate
    ```
    
-   `[MTMapView](#/c:@M@MapTilerSDK@objc\(cs\)MTMapView)`
    
    Object representing the map on the screen.
    
    Exposes methods and properties that enable changes to the map, and fires events that can be interacted with.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTMapView/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    open class MTMapView : UIView, Sendable
    ```
    
    ```
    extension MTMapView: MTControllable
    ```
    
    ```
    extension MTMapView: MTNavigable
    ```
    
    ```
    extension MTMapView: MTRendering
    ```
    
    ```
    extension MTMapView: MTStylable
    ```
    
    ```
    extension MTMapView: MTZoomable
    ```
    
    ```
    extension MTMapView: MTLocationManagerDelegate
    ```
    
-   `[MTHeatmapLayerHelper](#/s:11MapTilerSDK20MTHeatmapLayerHelperC)`
    
    Helper for creating a heatmap visualization layer from data and styling options.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTHeatmapLayerHelper/)
    
    #### Declaration
    
    Swift
    
    ```
    public final class MTHeatmapLayerHelper : MTVectorLayerHelper, @unchecked Sendable
    ```
    
-   `[MTPointLayerHelper](#/s:11MapTilerSDK18MTPointLayerHelperC)`
    
    Helper for creating a point visualization layer from data and styling options.
    
    Uses the current style to create the underlying source and layers.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTPointLayerHelper/)
    
    #### Declaration
    
    Swift
    
    ```
    public final class MTPointLayerHelper : MTVectorLayerHelper, @unchecked Sendable
    ```
    
-   `[MTPolygonLayerHelper](#/s:11MapTilerSDK20MTPolygonLayerHelperC)`
    
    Helper for creating a polygon (fill) visualization layer from data and styling options.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTPolygonLayerHelper/)
    
    #### Declaration
    
    Swift
    
    ```
    public final class MTPolygonLayerHelper : MTVectorLayerHelper, @unchecked Sendable
    ```
    
-   `[MTPolylineLayerHelper](#/s:11MapTilerSDK21MTPolylineLayerHelperC)`
    
    Helper for creating a polyline (line) visualization layer from data and styling options.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTPolylineLayerHelper/)
    
    #### Declaration
    
    Swift
    
    ```
    public final class MTPolylineLayerHelper : MTVectorLayerHelper, @unchecked Sendable
    ```
    
-   `[MTLogger](#/s:11MapTilerSDK8MTLoggerC)`
    
    Logger class used for SDK logs.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTLogger/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTLogger
    ```
    
-   `[MTLocationManager](#/c:@M@MapTilerSDK@objc\(cs\)MTLocationManager)`
    
    Class responsible for location updates.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTLocationManager/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTLocationManager : NSObject, @preconcurrency CLLocationManagerDelegate
    ```
    
-   `[MTGestureService](#/s:11MapTilerSDK16MTGestureServiceC)`
    
    Service responsible for gesture handling and state.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTGestureService/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public class MTGestureService
    ```
    
-   `[MTMapCameraHelper](#/s:11MapTilerSDK17MTMapCameraHelperC)`
    
    Sets combination of center, bearing and pitch, as well as roll and elevation.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTMapCameraHelper/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTMapCameraHelper
    ```
    
-   `[MTPitchLimitHelper](#/s:11MapTilerSDK18MTPitchLimitHelperC)`
    
    Sets combination of minimum and maximum pitch.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTPitchLimitHelper/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTPitchLimitHelper
    ```
    
-   `[MTStyle](#/s:11MapTilerSDK7MTStyleC)`
    
    The proxy object for the current map style.
    
    Set of convenience methods for style, sources and layers manipulation. MTStyle is nil until map loading is complete. Since it is loaded asynchronously it should be manipulated only after `[MTEvent.didLoad](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTEvent/#/s:11MapTilerSDK7MTEventO7didLoadyA2CmF)` triggers.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTStyle/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public class MTStyle
    ```
    
-   `[MTBackgroundLayer](#/s:11MapTilerSDK17MTBackgroundLayerC)`
    
    The background style layer covers the entire map. Use a background style layer to configure a color or pattern to show below all other map content. If the background layer is transparent or omitted from the style, any part of the map view that does not show another style layer is transparent.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTBackgroundLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTBackgroundLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
-   `[MTCircleLayer](#/s:11MapTilerSDK13MTCircleLayerC)`
    
    The circle style layer renders one or more filled circles on the map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTCircleLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTCircleLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
    ```
    extension MTCircleLayer: Equatable
    ```
    
-   `[MTFillLayer](#/s:11MapTilerSDK11MTFillLayerC)`
    
    The fill style layer that renders one or more filled (and optionally stroked) polygons on a map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTFillLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTFillLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
    ```
    extension MTFillLayer: Equatable
    ```
    
-   `[MTFillExtrusionLayer](#/s:11MapTilerSDK20MTFillExtrusionLayerC)`
    
    A fill-extrusion style layer renders one or more filled (and optionally stroked) extruded (3D) polygons on a map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTFillExtrusionLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTFillExtrusionLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
    ```
    extension MTFillExtrusionLayer: Equatable
    ```
    
-   `[MTHeatmapLayer](#/s:11MapTilerSDK14MTHeatmapLayerC)`
    
    A heatmap style layer renders a range of colors to represent the density of points in an area.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTHeatmapLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTHeatmapLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
    ```
    extension MTHeatmapLayer: Equatable
    ```
    
-   `[MTHillshadeLayer](#/s:11MapTilerSDK16MTHillshadeLayerC)`
    
    A hillshade style layer renders digital elevation model (DEM) data on the client-side. Supports Terrain RGB and Mapzen Terrarium tiles via a `raster-dem` source.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTHillshadeLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTHillshadeLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
-   `[MTLineLayer](#/s:11MapTilerSDK11MTLineLayerC)`
    
    The line style layer that renders one or more stroked polylines on the map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTLineLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTLineLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
-   `[MTRasterLayer](#/s:11MapTilerSDK13MTRasterLayerC)`
    
    The raster style layer renders raster map textures such as imagery.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTRasterLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTRasterLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
-   `[MTSymbolLayer](#/s:11MapTilerSDK13MTSymbolLayerC)`
    
    The symbol style that layer renders icon and text labels at points or along lines on a map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTSymbolLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTSymbolLayer : MTLayer, @unchecked Sendable, Codable
    ```
    
    ```
    extension MTSymbolLayer: Equatable
    ```
    
-   `[MTGeoJSONSource](#/s:11MapTilerSDK15MTGeoJSONSourceC)`
    
    A geojson source.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTGeoJSONSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTGeoJSONSource : MTSource, @unchecked Sendable, Codable
    ```
    
-   `[MTImageSource](#/s:11MapTilerSDK13MTImageSourceC)`
    
    An image source.
    
    The `url` value contains the image location. The `coordinates` array contains \[longitude, latitude\] pairs for the image corners listed in clockwise order: top left, top right, bottom right, bottom left.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTImageSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTImageSource : MTSource, @unchecked Sendable
    ```
    
-   `[MTRasterDEMSource](#/s:11MapTilerSDK17MTRasterDEMSourceC)`
    
    A raster DEM source. Only supports Terrain RGB.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTRasterDEMSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTRasterDEMSource : MTTileSource, @unchecked Sendable
    ```
    
-   `[MTRasterTileSource](#/s:11MapTilerSDK18MTRasterTileSourceC)`
    
    A raster tile source.
    
    For raster tiles hosted by MapTiler, the “url” value should be of the form [https://api.maptiler.com/tiles/\[tilesetid\]/tiles.json?key=](https://api.maptiler.com/tiles/%5Btilesetid%5D/tiles.json?key=)
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTRasterTileSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTRasterTileSource : MTTileSource, @unchecked Sendable
    ```
    
-   `[MTVectorTileSource](#/s:11MapTilerSDK18MTVectorTileSourceC)`
    
    Undocumented
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTVectorTileSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTVectorTileSource : MTTileSource, @unchecked Sendable
    ```
    
-   `[MTVideoSource](#/s:11MapTilerSDK13MTVideoSourceC)`
    
    A video source.
    
    The `urls` value is an array. For each URL in the array, a video element source will be created. The `coordinates` array contains \[longitude, latitude\] pairs for the video corners listed in clockwise order: top left, top right, bottom right, bottom left.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTVideoSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public class MTVideoSource : MTSource, @unchecked Sendable
    ```
    
-   `[MTColorRamp](#/s:11MapTilerSDK11MTColorRampC)`
    
    Swift wrapper over the MapTiler SDK ColorRamp class.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Classes/MTColorRamp/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public final class MTColorRamp : @unchecked Sendable
    ```
    

## Enumerations

The following enumerations are available globally.

-   `[MTAnchor](#/s:11MapTilerSDK8MTAnchorO)`
    
    Anchor positions for marker placement.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTAnchor/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTAnchor : String, Sendable, Codable
    ```
    
-   `[MTMarkerRotationAlignment](#/s:11MapTilerSDK25MTMarkerRotationAlignmentO)`
    
    Alignment for marker rotation relative to map or viewport.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTMarkerRotationAlignment/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTMarkerRotationAlignment : String, Sendable, Codable
    ```
    
-   `[MTMarkerPitchAlignment](#/s:11MapTilerSDK22MTMarkerPitchAlignmentO)`
    
    Alignment for marker pitch relative to map or viewport.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTMarkerPitchAlignment/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTMarkerPitchAlignment : String, Sendable, Codable
    ```
    
-   `[MTError](#/s:11MapTilerSDK7MTErrorO)`
    
    Represents all the errors that can occur in the MapTiler SDK.
    
    All methods within the SDK throw MTError.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTError/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTError : Error, LocalizedError
    ```
    
-   `[MTLogLevel](#/s:11MapTilerSDK10MTLogLevelO)`
    
    SDK log level.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLogLevel/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLogLevel : Sendable, Equatable
    ```
    
-   `[MTLogType](#/s:11MapTilerSDK9MTLogTypeO)`
    
    Type of log messages in the SDK.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLogType/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLogType : Sendable
    ```
    
-   `[MTEvent](#/s:11MapTilerSDK7MTEventO)`
    
    Events triggered by the SDK
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTEvent/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTEvent : String
    ```
    
-   `[MTLanguage](#/s:11MapTilerSDK10MTLanguageO)`
    
    Language of the map labels.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLanguage/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLanguage : Sendable, Codable
    ```
    
-   `[MTSpecialLanguage](#/s:11MapTilerSDK17MTSpecialLanguageO)`
    
    Custom language options.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSpecialLanguage/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSpecialLanguage : String, Sendable, Codable
    ```
    
-   `[MTCountryLanguage](#/s:11MapTilerSDK17MTCountryLanguageO)`
    
    Languages available for MTMapView object.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTCountryLanguage/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTCountryLanguage : String, Sendable, Codable, CaseIterable
    ```
    
-   `[MTLocationError](#/s:11MapTilerSDK15MTLocationErrorO)`
    
    Enum representing MTLocationManager errors.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLocationError/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLocationError : Error
    ```
    
-   `[MTUnit](#/s:11MapTilerSDK6MTUnitO)`
    
    Units of measurement used in MTMapView object.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTUnit/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTUnit : String, Sendable
    ```
    
-   `[MTGestureType](#/s:11MapTilerSDK13MTGestureTypeO)`
    
    Gesture types available in the SDK.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTGestureType/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public enum MTGestureType
    ```
    
-   `[MTEventLevel](#/s:11MapTilerSDK12MTEventLevelO)`
    
    Controls which map events are forwarded from the map object.
    
    -   essential: Low-frequency lifecycle events only (ready, load, moveend, etc.) plus taps.
    -   cameraOnly: Forwards only camera events (move, zoom) in addition to minimal lifecycle.
    -   all: Default. Forwards all events including high-frequency move/zoom/touch/render (use with caution on low-end devices).
    -   off: Minimal wiring to keep internal lifecycle (ready/load) functioning; all other events are suppressed.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTEventLevel/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTEventLevel : String, Codable, Sendable
    ```
    
-   `[MTPerformancePresets](#/s:11MapTilerSDK20MTPerformancePresetsO)`
    
    Performance-oriented presets for MapTiler Swift SDK.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTPerformancePresets/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTPerformancePresets
    ```
    
-   `[MTFitBoundsPadding](#/s:11MapTilerSDK18MTFitBoundsPaddingO)`
    
    Padding values accepted by `[MTFitBoundsOptions](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTFitBoundsOptions/)`.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTFitBoundsPadding/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTFitBoundsPadding : Sendable, Codable, Equatable
    ```
    
-   `[MTExpression](#/s:11MapTilerSDK12MTExpressionO)`
    
    Helper to construct common style expressions without raw strings.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTExpression/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTExpression
    ```
    
-   `[MTFeatureKey](#/s:11MapTilerSDK12MTFeatureKeyO)`
    
    Commonly-used feature keys
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTFeatureKey/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTFeatureKey : String, Sendable
    ```
    
-   `[MTFilter](#/s:11MapTilerSDK8MTFilterO)`
    
    Helper to construct common filter expressions without raw strings.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTFilter/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTFilter
    ```
    
-   `[MTCirclePaintProperty](#/s:11MapTilerSDK21MTCirclePaintPropertyO)`
    
    Typed keys for circle paint properties.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTCirclePaintProperty/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTCirclePaintProperty : String, Sendable
    ```
    
-   `[MTSymbolLayoutProperty](#/s:11MapTilerSDK22MTSymbolLayoutPropertyO)`
    
    Typed keys for symbol layout properties.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSymbolLayoutProperty/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSymbolLayoutProperty : String, Sendable
    ```
    
-   `[MTSymbolPaintProperty](#/s:11MapTilerSDK21MTSymbolPaintPropertyO)`
    
    Typed keys for symbol paint properties.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSymbolPaintProperty/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSymbolPaintProperty : String, Sendable
    ```
    
-   `[MTCirclePitchAlignment](#/s:11MapTilerSDK22MTCirclePitchAlignmentO)`
    
    Orientation of the circle when map is pitched.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTCirclePitchAlignment/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTCirclePitchAlignment : String
    ```
    
-   `[MTCirclePitchScale](#/s:11MapTilerSDK18MTCirclePitchScaleO)`
    
    Controls the scaling behavior of the circle when the map is pitched.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTCirclePitchScale/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTCirclePitchScale : String
    ```
    
-   `[MTCircleTranslateAnchor](#/s:11MapTilerSDK23MTCircleTranslateAnchorO)`
    
    Controls the frame of reference for circle translate.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTCircleTranslateAnchor/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTCircleTranslateAnchor : String
    ```
    
-   `[MTFillTranslateAnchor](#/s:11MapTilerSDK21MTFillTranslateAnchorO)`
    
    Enum controlling the frame of reference for fill translate.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTFillTranslateAnchor/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTFillTranslateAnchor : String
    ```
    
-   `[MTFillExtrusionTranslateAnchor](#/s:11MapTilerSDK30MTFillExtrusionTranslateAnchorO)`
    
    Controls the frame of reference for fill-extrusion translate.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTFillExtrusionTranslateAnchor/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTFillExtrusionTranslateAnchor : String
    ```
    
-   `[MTHillshadeIlluminationAnchor](#/s:11MapTilerSDK29MTHillshadeIlluminationAnchorO)`
    
    Direction of light source when map is rotated.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTHillshadeIlluminationAnchor/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTHillshadeIlluminationAnchor : String
    ```
    
-   `[MTLineCap](#/s:11MapTilerSDK9MTLineCapO)`
    
    The display of line endings.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLineCap/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLineCap : String
    ```
    
-   `[MTLineJoin](#/s:11MapTilerSDK10MTLineJoinO)`
    
    The display of lines when joining.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLineJoin/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLineJoin : String
    ```
    
-   `[MTLineTranslateAnchor](#/s:11MapTilerSDK21MTLineTranslateAnchorO)`
    
    Controls the frame of reference for line translate.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLineTranslateAnchor/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLineTranslateAnchor : String
    ```
    
-   `[MTLayerType](#/s:11MapTilerSDK11MTLayerTypeO)`
    
    Types of layers.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLayerType/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLayerType : String, Codable
    ```
    
-   `[MTLayerVisibility](#/s:11MapTilerSDK17MTLayerVisibilityO)`
    
    Enum representing the visibility of the layer.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLayerVisibility/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLayerVisibility : String
    ```
    
-   `[MTRasterResampling](#/s:11MapTilerSDK18MTRasterResamplingO)`
    
    Resampling/interpolation method to use for overscaling.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTRasterResampling/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTRasterResampling : String, Codable, Sendable
    ```
    
-   `[MTMapReferenceStyle](#/s:11MapTilerSDK19MTMapReferenceStyleO)`
    
    Defines purpose and guidelines on what information is displayed.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTMapReferenceStyle/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTMapReferenceStyle : Identifiable, Hashable, Sendable, Codable
    ```
    
-   `[MTMapStyleVariant](#/s:11MapTilerSDK17MTMapStyleVariantO)`
    
    Variants of the reference styles.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTMapStyleVariant/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTMapStyleVariant : String, Sendable, CaseIterable, Identifiable, Codable
    ```
    
-   `[MTPropertyValue](#/s:11MapTilerSDK15MTPropertyValueO)`
    
    A typed value container
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTPropertyValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTPropertyValue : Sendable
    ```
    
-   `[MTStyleError](#/s:11MapTilerSDK12MTStyleErrorO)`
    
    Represents the exceptions raised by the MTStyle object.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTStyleError/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTStyleError : Error
    ```
    
-   `[MTStyleValue](#/s:11MapTilerSDK12MTStyleValueO)`
    
    A unified style value that may be a constant or an expression.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTStyleValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTStyleValue : Sendable
    ```
    
-   `[MTTileScheme](#/s:11MapTilerSDK12MTTileSchemeO)`
    
    A scheme used for tiles.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTTileScheme/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTTileScheme : String, Codable, Sendable
    ```
    
-   `[MTRasterDEMEncoding](#/s:11MapTilerSDK19MTRasterDEMEncodingO)`
    
    Encoding used by the Raster DEM source.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTRasterDEMEncoding/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTRasterDEMEncoding : String, Sendable
    ```
    
-   `[MTSourceType](#/s:11MapTilerSDK12MTSourceTypeO)`
    
    Types of sources.
    
    Sources state which data the map should display.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSourceType/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSourceType : String, Codable
    ```
    
-   `[MTTextAnchor](#/s:11MapTilerSDK12MTTextAnchorO)`
    
    Symbol text anchor positions.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTTextAnchor/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTTextAnchor : String, Sendable
    ```
    
-   `[MTTextToken](#/s:11MapTilerSDK11MTTextTokenO)`
    
    Common text field tokens
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTTextToken/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTTextToken : String, Sendable
    ```
    
-   `[MTEasing](#/s:11MapTilerSDK8MTEasingO)`
    
    Representing the control of the change rate of the animation.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTEasing/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTEasing : String, Sendable, Codable
    ```
    
-   `[MTHaloOption](#/s:11MapTilerSDK12MTHaloOptionO)`
    
    Option that can enable default halo or configure it.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTHaloOption/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTHaloOption : Sendable, Codable
    ```
    
-   `[MTLightAnchor](#/s:11MapTilerSDK13MTLightAnchorO)`
    
    Sets whether extruded geometries are lit relative to the map or viewport.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTLightAnchor/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTLightAnchor : String, Sendable, Codable
    ```
    
-   `[MTMapCorner](#/s:11MapTilerSDK11MTMapCornerO)`
    
    Represents corners of the map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTMapCorner/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTMapCorner : String, Sendable, Codable
    ```
    
-   `[MTProjectionType](#/s:11MapTilerSDK16MTProjectionTypeO)`
    
    Type of projection the map uses.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTProjectionType/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTProjectionType : String, Sendable, Codable
    ```
    
-   `[MTSpacePreset](#/s:11MapTilerSDK13MTSpacePresetO)`
    
    Predefined cubemap presets for space backgrounds.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSpacePreset/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSpacePreset : String, Sendable, Codable, CaseIterable
    ```
    
-   `[MTSpaceOption](#/s:11MapTilerSDK13MTSpaceOptionO)`
    
    Option that can enable default space or configure it.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSpaceOption/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSpaceOption : Sendable, Codable
    ```
    
-   `[MTColorRampResampleMethod](#/s:11MapTilerSDK25MTColorRampResampleMethodO)`
    
    Resampling methods supported by MapTiler SDK.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTColorRampResampleMethod/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTColorRampResampleMethod : String, Sendable, Codable, CaseIterable
    ```
    
-   `[MTColorRampPreset](#/s:11MapTilerSDK17MTColorRampPresetO)`
    
    Built-in presets shipped with the SDK.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTColorRampPreset/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTColorRampPreset : String, Sendable, Codable, CaseIterable
    ```
    

[](#/Union%20helper%20types%20for%20encoding%20mixed-value%20options)

### Union helper types for encoding mixed-value options

-   `[MTNumberOrZoomNumberValues](#/s:11MapTilerSDK26MTNumberOrZoomNumberValuesO)`
    
    Either a numeric value or zoom-ramped numeric values.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTNumberOrZoomNumberValues/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTNumberOrZoomNumberValues : Codable, Sendable
    ```
    
-   `[MTStringOrZoomStringValues](#/s:11MapTilerSDK26MTStringOrZoomStringValuesO)`
    
    Either a string value or zoom-ramped string values.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTStringOrZoomStringValues/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTStringOrZoomStringValues : Codable, Sendable
    ```
    
-   `[MTNumberOrPropertyValues](#/s:11MapTilerSDK24MTNumberOrPropertyValuesO)`
    
    Either a numeric value or property-mapped numeric values.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTNumberOrPropertyValues/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTNumberOrPropertyValues : Codable, Sendable
    ```
    
-   `[MTRadiusOption](#/s:11MapTilerSDK14MTRadiusOptionO)`
    
    Heatmap radius can be a number, zoom-ramped numbers, or property-mapped numbers.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTRadiusOption/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTRadiusOption : Codable, Sendable
    ```
    

[](#/Line-specific%20helper%20values)

### Line-specific helper values

-   `[MTDashArrayValue](#/s:11MapTilerSDK16MTDashArrayValueO)`
    
    Represents a dash pattern that can be provided as an array of numbers or as a string pattern composed of underscores and spaces (e.g. “\_\_\_ \_ ”).
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTDashArrayValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTDashArrayValue : Codable, Sendable
    ```
    
-   `[MTSkyExpression](#/s:11MapTilerSDK15MTSkyExpressionO)`
    
    Expression element used to build MapTiler style expressions for sky values.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSkyExpression/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSkyExpression : Sendable, Codable, Equatable
    ```
    
-   `[MTSkyColorValue](#/s:11MapTilerSDK15MTSkyColorValueO)`
    
    Represents a color or expression for the sky configuration.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSkyColorValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSkyColorValue : Sendable, Codable, Equatable
    ```
    
-   `[MTSkyNumberValue](#/s:11MapTilerSDK16MTSkyNumberValueO)`
    
    Represents a numeric value or expression for the sky configuration.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSkyNumberValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSkyNumberValue : Sendable, Codable, Equatable
    ```
    
-   `[MTOfflineError](#/s:11MapTilerSDK14MTOfflineErrorO)`
    
    Represents errors that can occur during the offline planning and downloading process.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTOfflineError/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTOfflineError : Error, LocalizedError, Sendable, Equatable
    ```
    
-   `[MTOfflinePackError](#/s:11MapTilerSDK18MTOfflinePackErrorO)`
    
    Errors that can occur during the offline pack download process.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTOfflinePackError/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTOfflinePackError : LocalizedError, Equatable
    ```
    
-   `[MTOfflinePackState](#/s:11MapTilerSDK18MTOfflinePackStateO)`
    
    Represents the current state of an offline pack download.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTOfflinePackState/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTOfflinePackState : String, Sendable, Codable, Equatable
    ```
    
-   `[MTOfflineRegionGeometry](#/s:11MapTilerSDK23MTOfflineRegionGeometryO)`
    
    Represents the geometry of an offline region.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTOfflineRegionGeometry/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTOfflineRegionGeometry : Codable, Equatable, Sendable
    ```
    
-   `[MTOfflineStorageError](#/s:11MapTilerSDK21MTOfflineStorageErrorO)`
    
    Errors that can occur during offline storage operations.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTOfflineStorageError/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTOfflineStorageError : Error, LocalizedError
    ```
    
-   `[MTSpriteDecodable](#/s:11MapTilerSDK17MTSpriteDecodableO)`
    
    A custom decoder for the `sprite` field in the style JSON, which can be either a single string (URL) or an array of objects containing `id` and `url`.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTSpriteDecodable/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTSpriteDecodable : Decodable, Equatable
    ```
    
-   `[MTOfflineTileScheme](#/s:11MapTilerSDK19MTOfflineTileSchemeO)`
    
    Defines the tile coordinate scheme used by the tile source.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTOfflineTileScheme/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTOfflineTileScheme : String, Equatable
    ```
    
-   `[MTOfflineTileSize](#/s:11MapTilerSDK17MTOfflineTileSizeO)`
    
    Defines a standardized size for tiles.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTOfflineTileSize/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTOfflineTileSize : Int, Equatable
    ```
    
-   `[MTOfflineCoverageInputError](#/s:11MapTilerSDK27MTOfflineCoverageInputErrorO)`
    
    Errors that can occur during coverage input normalization.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Enums/MTOfflineCoverageInputError/)
    
    #### Declaration
    
    Swift
    
    ```
    public enum MTOfflineCoverageInputError : Error, Equatable
    ```
    

## Extensions

The following extensions are available globally.

-   `[UIColor](#/c:objc\(cs\)UIColor)`
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Extensions/UIColor/)
    
    #### Declaration
    
    Swift
    
    ```
    extension UIColor
    ```
    
-   `[CLLocationCoordinate2D](#/c:@S@CLLocationCoordinate2D)`
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Extensions/CLLocationCoordinate2D/)
    
    #### Declaration
    
    Swift
    
    ```
    extension CLLocationCoordinate2D: @retroactive Equatable
    ```
    
    ```
    extension CLLocationCoordinate2D: Codable
    ```
    

## Protocols

The following protocols are available globally.

-   `[MTAnnotation](#/s:11MapTilerSDK12MTAnnotationP)`
    
    Protocol requirements for all annotation objects.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTAnnotation/)
    
    #### Declaration
    
    Swift
    
    ```
    public protocol MTAnnotation : Sendable
    ```
    
-   `[MTVectorLayerHelper](#/s:11MapTilerSDK19MTVectorLayerHelperP)`
    
    Base protocol adopted by vector layer helpers to share defaults and common option normalization logic.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTVectorLayerHelper/)
    
    #### Declaration
    
    Swift
    
    ```
    public protocol MTVectorLayerHelper : AnyObject
    ```
    
-   `[MTLoggable](#/s:11MapTilerSDK10MTLoggableP)`
    
    Protocol requirement for all Logger objects.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTLoggable/)
    
    #### Declaration
    
    Swift
    
    ```
    public protocol MTLoggable : Sendable
    ```
    
-   `[MTLocationManagerDelegate](#/s:11MapTilerSDK25MTLocationManagerDelegateP)`
    
    Protocol requirements for location manager.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTLocationManagerDelegate/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public protocol MTLocationManagerDelegate : AnyObject
    ```
    
-   `[MTControllable](#/s:11MapTilerSDK14MTControllableP)`
    
    Defines methods for adding the map controls.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTControllable/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public protocol MTControllable
    ```
    
-   `[MTNavigable](#/s:11MapTilerSDK11MTNavigableP)`
    
    Defines methods for navigating the map.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTNavigable/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public protocol MTNavigable
    ```
    
-   `[MTRendering](#/s:11MapTilerSDK11MTRenderingP)`
    
    Defines methods for adjusting rendering parameters.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTRendering/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public protocol MTRendering
    ```
    
-   `[MTStylable](#/s:11MapTilerSDK10MTStylableP)`
    
    Defines methods for map styling methods.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTStylable/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public protocol MTStylable
    ```
    
-   `[MTZoomable](#/s:11MapTilerSDK10MTZoomableP)`
    
    Defines methods for manipulating zoom level.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTZoomable/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public protocol MTZoomable
    ```
    
-   `[MTGesture](#/s:11MapTilerSDK9MTGestureP)`
    
    Defines gestures behaviour.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTGesture/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public protocol MTGesture
    ```
    
-   `[MTMapViewContent](#/s:11MapTilerSDK16MTMapViewContentP)`
    
    Map view content requirements.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTMapViewContent/)
    
    #### Declaration
    
    Swift
    
    ```
    public protocol MTMapViewContent
    ```
    
-   `[MTMapViewDelegate](#/s:11MapTilerSDK17MTMapViewDelegateP)`
    
    Delegate responsible for map event propagation
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTMapViewDelegate/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public protocol MTMapViewDelegate : AnyObject
    ```
    
-   `[MTLayer](#/s:11MapTilerSDK7MTLayerP)`
    
    Protocol requirements for all types of Layers.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTLayer/)
    
    #### Declaration
    
    Swift
    
    ```
    public protocol MTLayer : AnyObject, MTMapViewContent, Sendable
    ```
    
-   `[MTSource](#/s:11MapTilerSDK8MTSourceP)`
    
    Protocol requirements for all types of Sources.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public protocol MTSource : AnyObject, MTMapViewContent, Sendable
    ```
    
-   `[MTTileSource](#/s:11MapTilerSDK12MTTileSourceP)`
    
    Protocol requirements for all tile type sources.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTTileSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public protocol MTTileSource : MTSource
    ```
    
-   `[MTOfflineDownloadDelegate](#/s:11MapTilerSDK25MTOfflineDownloadDelegateP)`
    
    Delegate protocol for receiving offline download events.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Protocols/MTOfflineDownloadDelegate/)
    
    #### Declaration
    
    Swift
    
    ```
    public protocol MTOfflineDownloadDelegate : AnyObject, Sendable
    ```
    

## Structures

The following structures are available globally.

-   `[MTException](#/s:11MapTilerSDK11MTExceptionV)`
    
    Represents body of the MTError exception.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTException/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTException : Sendable
    ```
    
-   `[MTColor](#/s:11MapTilerSDK7MTColorV)`
    
    Color wrapper.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTColor/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTColor : Sendable, Codable, Equatable
    ```
    
-   `[MTGeoJSONParser](#/s:11MapTilerSDK15MTGeoJSONParserV)`
    
    A utility to parse GeoJSON and extract coordinates for use with offline regions or other geometry models.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTGeoJSONParser/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTGeoJSONParser : Sendable
    ```
    
-   `[MTHeatmapLayerOptions](#/s:11MapTilerSDK21MTHeatmapLayerOptionsV)`
    
    Options for building a heatmap visualization layer through the helper.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTHeatmapLayerOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTHeatmapLayerOptions : Codable, Sendable
    ```
    
-   `[MTPointLayerResult](#/s:11MapTilerSDK18MTPointLayerResultV)`
    
    The result returned after adding a point layer.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPointLayerResult/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPointLayerResult : Codable, Sendable, Equatable
    ```
    
-   `[MTPolygonLayerResult](#/s:11MapTilerSDK20MTPolygonLayerResultV)`
    
    The result returned after adding a polygon layer.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPolygonLayerResult/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPolygonLayerResult : Codable, Sendable, Equatable
    ```
    
-   `[MTPolylineLayerResult](#/s:11MapTilerSDK21MTPolylineLayerResultV)`
    
    The result returned after adding a polyline layer.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPolylineLayerResult/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPolylineLayerResult : Codable, Sendable, Equatable
    ```
    
-   `[MTHeatmapLayerResult](#/s:11MapTilerSDK20MTHeatmapLayerResultV)`
    
    The result returned after adding a heatmap layer.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTHeatmapLayerResult/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTHeatmapLayerResult : Codable, Sendable, Equatable
    ```
    
-   `[MTMath](#/s:11MapTilerSDK6MTMathV)`
    
    Pure math helpers for geographic calculations, projections, and tile indices.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTMath/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTMath
    ```
    
-   `[MTPointLayerOptions](#/s:11MapTilerSDK19MTPointLayerOptionsV)`
    
    Options for building a point visualization layer through the helper.
    
    Mirrors the available configuration including common shape options.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPointLayerOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPointLayerOptions : Codable, Sendable
    ```
    
-   `[MTPolygonLayerOptions](#/s:11MapTilerSDK21MTPolygonLayerOptionsV)`
    
    Options for building a polygon (fill) visualization layer through the helper.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPolygonLayerOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPolygonLayerOptions : Codable, Sendable
    ```
    
-   `[MTPolylineLayerOptions](#/s:11MapTilerSDK22MTPolylineLayerOptionsV)`
    
    Options for building a polyline (line) visualization layer through the helper.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPolylineLayerOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPolylineLayerOptions : Codable, Sendable
    ```
    
-   `[MTLog](#/s:11MapTilerSDK5MTLogV)`
    
    Log object used with MTLogger.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTLog/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTLog
    ```
    
-   `[MTDoubleTapZoomInGesture](#/s:11MapTilerSDK24MTDoubleTapZoomInGestureV)`
    
    Handles zooming in the map with double tap.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTDoubleTapZoomInGesture/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public struct MTDoubleTapZoomInGesture : MTGesture
    ```
    
-   `[MTDragPanGesture](#/s:11MapTilerSDK16MTDragPanGestureV)`
    
    Handles panning the map by dragging.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTDragPanGesture/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public struct MTDragPanGesture : MTGesture
    ```
    
-   `[MTPinchRotateAndZoomGesture](#/s:11MapTilerSDK27MTPinchRotateAndZoomGestureV)`
    
    Handles zoom and rotate by pinching with two fingers.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPinchRotateAndZoomGesture/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public struct MTPinchRotateAndZoomGesture : MTGesture
    ```
    
-   `[MTTwoFingersDragPitchGesture](#/s:11MapTilerSDK28MTTwoFingersDragPitchGestureV)`
    
    Handles changing the pitch by dragging with two fingers.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTTwoFingersDragPitchGesture/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public struct MTTwoFingersDragPitchGesture : MTGesture
    ```
    
-   `[MTMapContentBuilder](#/s:11MapTilerSDK19MTMapContentBuilderV)`
    
    Map view content builder.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTMapContentBuilder/)
    
    #### Declaration
    
    Swift
    
    ```
    @resultBuilder
    public struct MTMapContentBuilder
    ```
    
-   `[MTMapOptions](#/s:11MapTilerSDK12MTMapOptionsV)`
    
    Parameters of the map object.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTMapOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTMapOptions : Sendable
    ```
    
    ```
    extension MTMapOptions: Codable
    ```
    
-   `[MTMapViewContainer](#/s:11MapTilerSDK18MTMapViewContainerV)`
    
    Declarative Map view for use in SwiftUI
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTMapViewContainer/)
    
    #### Declaration
    
    Swift
    
    ```
    @MainActor
    public struct MTMapViewContainer : View
    ```
    
-   `[MTAnimationOptions](#/s:11MapTilerSDK18MTAnimationOptionsV)`
    
    Provides animation options for navigation functions.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTAnimationOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTAnimationOptions : Sendable, Codable
    ```
    
-   `[MTCameraOptions](#/s:11MapTilerSDK15MTCameraOptionsV)`
    
    Options for controlling the desired location, zoom, bearing, and pitch of the camera.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTCameraOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTCameraOptions : Sendable
    ```
    
    ```
    extension MTCameraOptions: Codable
    ```
    
-   `[MTDragPanOptions](#/s:11MapTilerSDK16MTDragPanOptionsV)`
    
    Options for drag and pan gesstures.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTDragPanOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTDragPanOptions : Sendable, Codable
    ```
    
-   `[MTFitBoundsOptions](#/s:11MapTilerSDK18MTFitBoundsOptionsV)`
    
    Options that configure how the map fits to a set of bounds.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTFitBoundsOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTFitBoundsOptions : Sendable, Codable
    ```
    
-   `[MTFlyToOptions](#/s:11MapTilerSDK14MTFlyToOptionsV)`
    
    Options describing the destination and animation of the flyTo transition.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTFlyToOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTFlyToOptions : Sendable, Codable
    ```
    
-   `[MTPaddingOptions](#/s:11MapTilerSDK16MTPaddingOptionsV)`
    
    Options for setting padding on calls to map methods.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPaddingOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPaddingOptions : Sendable, Codable, Equatable
    ```
    
-   `[MTStyleSetterOptions](#/s:11MapTilerSDK20MTStyleSetterOptionsV)`
    
    Supporting type to add validation to another style related type.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTStyleSetterOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTStyleSetterOptions : Sendable, Codable
    ```
    
-   `[MTStyleImageOptions](#/s:11MapTilerSDK19MTStyleImageOptionsV)`
    
    Configuration that controls how an image is registered within the MapTiler style.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTStyleImageOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTStyleImageOptions : Codable, Equatable, Sendable
    ```
    
-   `[MTBounds](#/s:11MapTilerSDK8MTBoundsV)`
    
    Represents rectangular geographic bounds defined by southwest and northeast corners.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTBounds/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTBounds : Sendable, Codable, Equatable
    ```
    
-   `[MTData](#/s:11MapTilerSDK6MTDataV)`
    
    Object sent together with MTEvent.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTData/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTData : Codable
    ```
    
-   `[MTHaloStop](#/s:11MapTilerSDK10MTHaloStopV)`
    
    One stop in the halo radial gradient: position in \[0,1\] and color.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTHaloStop/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTHaloStop : Sendable, Codable
    ```
    
-   `[MTHalo](#/s:11MapTilerSDK6MTHaloV)`
    
    Configuration for the atmospheric glow (halo).
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTHalo/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTHalo : Sendable, Codable
    ```
    
-   `[MTLight](#/s:11MapTilerSDK7MTLightV)`
    
    A style’s light property provides a global light source for that style.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTLight/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTLight : Sendable, Codable
    ```
    
-   `[MTPoint](#/s:11MapTilerSDK7MTPointV)`
    
    Two numbers representing x and y screen coordinates in pixels.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPoint/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPoint : Codable, Sendable
    ```
    
-   `[MTSourceData](#/s:11MapTilerSDK12MTSourceDataV)`
    
    The style spec representation of the source if the event has a dataType of source .
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTSourceData/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTSourceData : Codable
    ```
    
-   `[MTSpaceFaces](#/s:11MapTilerSDK12MTSpaceFacesV)`
    
    Faces definition for a custom cubemap.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTSpaceFaces/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTSpaceFaces : Sendable, Codable
    ```
    
-   `[MTSpacePath](#/s:11MapTilerSDK11MTSpacePathV)`
    
    Path-based configuration for cubemap files.
    
    This fetches all images from a path, this assumes all files are named px, nx, py, ny, pz, nz and suffixed with the appropriate extension specified in format.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTSpacePath/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTSpacePath : Sendable, Codable
    ```
    
-   `[MTSpace](#/s:11MapTilerSDK7MTSpaceV)`
    
    Configuration for the “space” background.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTSpace/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTSpace : Sendable, Codable
    ```
    
-   `[MTRGBAColor](#/s:11MapTilerSDK11MTRGBAColorV)`
    
    RGBA color represented by 0…255 components.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTRGBAColor/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTRGBAColor : Sendable, Codable
    ```
    
-   `[MTColorRampStop](#/s:11MapTilerSDK15MTColorRampStopV)`
    
    A stop describing the value and color to apply.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTColorRampStop/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTColorRampStop : Sendable, Codable
    ```
    
-   `[MTColorRampBounds](#/s:11MapTilerSDK17MTColorRampBoundsV)`
    
    Bounds of a color ramp.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTColorRampBounds/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTColorRampBounds : Sendable, Codable
    ```
    
-   `[MTColorRampOptions](#/s:11MapTilerSDK18MTColorRampOptionsV)`
    
    Options used when instantiating a color ramp.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTColorRampOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTColorRampOptions : Sendable, Codable
    ```
    
-   `[MTColorRampCanvasStripOptions](#/s:11MapTilerSDK29MTColorRampCanvasStripOptionsV)`
    
    Options for rendering the ramp to a canvas strip.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTColorRampCanvasStripOptions/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTColorRampCanvasStripOptions : Sendable, Codable
    ```
    
-   `[MTColorRampArrayStop](#/s:11MapTilerSDK20MTColorRampArrayStopV)`
    
    Array-based stop definition for `fromArrayDefinition`.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTColorRampArrayStop/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTColorRampArrayStop : Sendable, Codable
    ```
    
-   `[MTZoomStringValue](#/s:11MapTilerSDK17MTZoomStringValueV)`
    
    A single string value at a given zoom level.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTZoomStringValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTZoomStringValue : Codable, Sendable
    ```
    
-   `[MTZoomNumberValue](#/s:11MapTilerSDK17MTZoomNumberValueV)`
    
    A single numeric value at a given zoom level.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTZoomNumberValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTZoomNumberValue : Codable, Sendable
    ```
    
-   `[MTHelperPropertyValue](#/s:11MapTilerSDK21MTHelperPropertyValueV)`
    
    A single mapping from a property value to an associated numeric value.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTHelperPropertyValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTHelperPropertyValue : Codable, Sendable
    ```
    

[](#/Colors)

### Colors

-   `[MTColorValue](#/s:11MapTilerSDK12MTColorValueV)`
    
    Encodes a color to a hex string when converted to JSON. Accepts either a hex color string (e.g. “#RRGGBB”) or a UIColor.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTColorValue/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTColorValue : Codable, Sendable
    ```
    
-   `[MTSky](#/s:11MapTilerSDK5MTSkyV)`
    
    Sky configuration used by `map.setSky`.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTSky/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTSky : Sendable, Codable, Equatable
    ```
    
-   `[MTTileURLTemplate](#/s:11MapTilerSDK17MTTileURLTemplateV)`
    
    A helper struct for validating and building tile URLs from string templates.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTTileURLTemplate/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTTileURLTemplate
    ```
    
-   `[MTBoundingBox](#/s:11MapTilerSDK13MTBoundingBoxV)`
    
    A bounding box in WGS84 coordinates.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTBoundingBox/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTBoundingBox : Codable, Equatable, Sendable
    ```
    
-   `[MTOfflineContext](#/s:11MapTilerSDK16MTOfflineContextV)`
    
    Provides additional context for an offline error.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTOfflineContext/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTOfflineContext : Sendable, Equatable
    ```
    
-   `[MTOfflineEstimator](#/s:11MapTilerSDK18MTOfflineEstimatorV)`
    
    Provides estimation for offline pack size and resource counts.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTOfflineEstimator/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTOfflineEstimator : Sendable
    ```
    
-   `[MTOfflinePackMetadata](#/s:11MapTilerSDK21MTOfflinePackMetadataV)`
    
    Metadata information about an offline pack.
    
    This model is used to persist pack information such as its identifier, current state, total size, and creation date.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTOfflinePackMetadata/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTOfflinePackMetadata : Codable, Equatable, Sendable
    ```
    
-   `[MTOfflinePackProgress](#/s:11MapTilerSDK21MTOfflinePackProgressV)`
    
    Represents the download progress of an offline pack.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTOfflinePackProgress/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTOfflinePackProgress : Sendable, Equatable, Codable
    ```
    
-   `[MTOfflineRegionDefinition](#/s:11MapTilerSDK25MTOfflineRegionDefinitionV)`
    
    Defines a region for offline download.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTOfflineRegionDefinition/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTOfflineRegionDefinition : Codable, Equatable, Sendable
    ```
    
-   `[MTPackStats](#/s:11MapTilerSDK11MTPackStatsV)`
    
    Statistics about an offline map pack.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTPackStats/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTPackStats
    ```
    
-   `[MTStyleSprite](#/s:11MapTilerSDK13MTStyleSpriteV)`
    
    Represents a sprite defined in a map style.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTStyleSprite/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTStyleSprite : Decodable, Equatable
    ```
    
-   `[MTStyleSource](#/s:11MapTilerSDK13MTStyleSourceV)`
    
    Represents a tile source extracted from a style JSON.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTStyleSource/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTStyleSource : Equatable
    ```
    
-   `[MTStyleDependencies](#/s:11MapTilerSDK19MTStyleDependenciesV)`
    
    Represents the non-tile dependencies extracted from a style JSON.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTStyleDependencies/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTStyleDependencies : Equatable
    ```
    
-   `[MTStyleParser](#/s:11MapTilerSDK13MTStyleParserV)`
    
    A parser responsible for extracting offline dependencies (sprites and glyphs) from a style JSON payload.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTStyleParser/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTStyleParser
    ```
    
-   `[MTTileEstimate](#/s:11MapTilerSDK14MTTileEstimateV)`
    
    An estimate for an offline tile download.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTTileEstimate/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTTileEstimate
    ```
    
-   `[MTTileRange](#/s:11MapTilerSDK11MTTileRangeV)`
    
    Represents a range of map tiles at a specific zoom level.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTTileRange/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTTileRange : Equatable, Sendable
    ```
    
-   `[MTOfflineZoomRange](#/s:11MapTilerSDK18MTOfflineZoomRangeV)`
    
    Defines and validates a zoom range for offline tile calculations.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTOfflineZoomRange/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTOfflineZoomRange : Equatable
    ```
    
-   `[MTOfflineCoverageInputs](#/s:11MapTilerSDK23MTOfflineCoverageInputsV)`
    
    Holds normalized and validated coverage input parameters required for calculating tile coverage.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTOfflineCoverageInputs/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTOfflineCoverageInputs : Equatable
    ```
    
-   `[MTOfflineTile](#/s:11MapTilerSDK13MTOfflineTileV)`
    
    Represents a discrete tile coordinate in a map grid at a specific zoom level.
    
    [See more](https://docs.maptiler.com/mobile-sdk/ios/api/Structs/MTOfflineTile/)
    
    #### Declaration
    
    Swift
    
    ```
    public struct MTOfflineTile : Equatable, Hashable, CustomStringConvertible
    ```
