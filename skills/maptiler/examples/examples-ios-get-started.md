# Source: https://docs.maptiler.com/mobile-sdk/ios/examples/get-started/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Getting Started - Swift SDK | Mobile sdk | Mobile sdk ios | Ios"
description: "Get started with MapTiler SDK for iOS using Swift."
---

# Getting Started - Swift SDK

[MapTiler SDK iOS](https://docs.maptiler.com/mobile-sdk/ios/) is a set of tools for creating and customizing maps on your mobile devices, using Swift language. In this guide you will learn how to add a custom map to your application, style it to your own liking, add points of interest and enable interaction.

![MapTiler](https://docs.maptiler.com/mobile-sdk/ios/assets/img/streets.webp "MapTiler") ![MapTiler](https://docs.maptiler.com/mobile-sdk/ios/assets/img/satellite.webp "MapTiler")

## First Steps

Open Xcode and create a new project or use existing one (Both UIKit and SwiftUI are supported).

MapTiler SDK is a Swift Package and can be added as dependency through **Swift Package Manager**.

-   File -> Add Package Dependencies
-   Add
    
     ![GitHubLogo](https://docs.maptiler.com/assets/img/github.svg) [maptiler/maptiler-sdk-swift](https://github.com/maptiler/maptiler-sdk-swift)
    

For latest version visit https://swiftpackageindex.com/maptiler/maptiler-sdk-swift.

Once package is added to your project, make sure to set your [MapTiler API](https://cloud.maptiler.com/) key, either on app load in AppDelegate or where your project requires it:

```swift
Task {
  await MTConfig.shared.setAPIKey("YOUR_MAPTILER_API_KEY")
}
```

Note

-   Has to be called before map initialization
-   For Swift 6, make sure to call asynchronously

## Map Initialization

### UIKit

You can add a map to your `UIView` or `UIViewController` using `MTMapView`. Open your view controller and follow the next steps.

On top of your view add import statement:

```swift
import MapTilerSDK
```

Declare map options and map view:

```swift
let options = MTMapOptions(zoom: 2.0)
var map: MTMapView!
```

Initialize the map inside `viewDidLoad` method:

```swift
map = MTMapView(frame: view.frame, options: options, referenceStyle: .streets)
view.addSubview(map)
```

If you are using auto layout, you can call the helper function for anchors pinning. This ensures correct orientation updates.

```swift
map.pinToSuperviewEdges()
```

Note

Map view can also be added through xib or storyboard. Simply add MTMapView as views class in interface builder.

### SwiftUI

You can add a map to a SwiftUI view using `MTMapViewContainer`. Open your view and follow the next steps.

On top of your view add import statement:

```swift
import MapTilerSDK
```

Declare variables for your preferred style:

```swift
@State private var referenceStyle: MTMapReferenceStyle = .streets
@State private var styleVariant: MTMapStyleVariant? = .defaultVariant
```

Initialize the map view and add it to your view:

```swift
@State private var map = MTMapView(options: MTMapOptions(zoom: 2.0))

var body: some View {
  MTMapViewContainer(map: map) {}
    .referenceStyle(referenceStyle)
    .styleVariant(styleVariant)
}
```

### MapView Delegate

Set your class as delegate for MTMapView and implement the delegate methods:

```swift
map.delegate = self
```

Following methods are available in the delegate:

-   `mapViewDidInitialize(_ mapView: MTMapView)` - use to set style and other customizations
-   `mapView(_ mapView: MTMapView, didTriggerEvent event: MTEvent, with data: MTData?)` - respond to map data and interaction events
-   `mapView(_ mapView: MTMapView, didUpdateLocation location: CLLocation)` - optionally receive current device location

## Interaction

You can interact with the map by calling the methods on the MTMapView object.

### Zooming

```swift
map.zoomIn()
map.zoomOut()
```

### Navigating

```swift
let coordinates = CLLocationCoordinate2D(latitude: 47.137765, longitude: 8.581651)

map.flyTo(coordinates, options: nil, animationOptions: nil)
map.easeTo(coordinates, options: options, animationOptions: nil)
```

Note

You can use these the methods with completion handler or in async/await style. For more details and additional interaction methods refer to the [iOS SDK documentation](https://docs.maptiler.com/mobile-sdk/ios/).

## POIs

To add a point of interest on the map, use [`MTMarker`](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Classes/MTMarker/) class.

### UIKit

```swift
let coordinates = CLLocationCoordinate2D(latitude: 47.137765, longitude: 8.581651)
let marker = MTMarker(coordinates: coordinates)

map.addMarker(marker)
```

### SwiftUI

```swift
@State private var mapView = MTMapView(options: MTMapOptions(zoom: 2.0))

let coordinates = CLLocationCoordinate2D(latitude: 47.137765, longitude: 8.581651)

var body: some View {
  MTMapViewContainer(map: mapView) {
    MTMarker(coordinates: coordinates)
  }
}
```

Note

In addition to [MTMarker](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Classes/MTMarker/), you can use [MTCustomAnnotationView](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Classes/MTCustomAnnotationView/) and [MTSource](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Protocols/MTSource/) and [MTLayer](https://docs.maptiler.com/mobile-sdk/ios/api/MapTilerSDK/Protocols/MTLayer/) classes.

## Location Tracking

Location tracking is a separate `MapTilerSDKLocation` product of the package, so apps that only display maps don’t link `CLLocationManager` and don’t need location usage descriptions. To use it, add the `MapTilerSDKLocation` product to your app target, import it, and enable location tracking:

```swift
import MapTilerSDKLocation

map.initLocationTracking()
map.locationManager?.startLocationUpdates()
```

Once location is enabled, you can implement `mapView(_ mapView: MTMapView, didUpdateLocation location: CLLocation)` delegate method as you see fit.

Note

If you plan to use location tracking feature, make sure to update your info.plist file with necessary fields:

> -   Privacy - Location When In Use Usage Description and
> -   Privacy - Location Temporary Usage Description Dictionary

## Learn more

To learn about more advanced functionalities of the SDK, refer to the [API reference](https://docs.maptiler.com/mobile-sdk/ios/api), or build your own documentation in Xcode: Product -> Build Documentation.

In addition to the documentation take a look at the plug and play examples provided in the SDK GitHub repository, as well as pre-made demo app:

 ![GitHubLogo](https://docs.maptiler.com/assets/img/github.svg) [maptiler/maptiler-sdk-swift/Examples](https://github.com/maptiler/maptiler-sdk-swift/tree/main/Examples)
