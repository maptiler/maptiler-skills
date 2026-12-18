# Source: https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-build-mobile-apps-with-maps-using-sdk/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "How to build mobile map apps with SDKs | Guides | Maps apis | Maps platform"
description: "Guide to building mobile map applications using various SDKs."
---

# How to build mobile map applications

You can create a mobile map application using one of the available SDKs, or you can build a PWA with JavaScript and HTML. We explain the options on this page.

## Native mobile apps

Using mobile SDK to create a native mobile app is mostly the best choice. The code is translated into native code and has lower hardware requirements. There are SDKs for both [**Android**](https://docs.maptiler.com/mobile-sdk/android/) and [**iOS**](https://docs.maptiler.com/mobile-sdk/ios/).

The maps are encoded in the widely used and openly documented vector tile format. This means the tiles are compatible with all software tools implementing this format specification. MapTiler uses the open [**GL Style**](https://docs.maptiler.com/gl-style-specification/) for defining the map design.

The open-source [**MapTiler SDK for iOS**](https://docs.maptiler.com/mobile-sdk/ios/) and [**MapTiler SDK for Android**](https://docs.maptiler.com/mobile-sdk/android/) provides the most natural way how to display the tiles and styles in a mobile app natively.

There are other open-source SDKs for native mobile apps like MapLibre Native.

## Sample app for Android and iOS

There is a [**sample app**](https://openmaptiles.org/mobile) for iOS and Android, which demonstrates the capabilities of mobile SDK and its’ performance. You can download it for free from [App Store](https://itunes.apple.com/us/app/osm2vectortiles/id1089255502) or [get the source code](https://openmaptiles.com/mobile-app/) for further development of their own app.

These apps show the vector map tiles displayed from a custom tile server, so you can choose [MapTiler](https://www.maptiler.com/cloud/) service, [MapTiler Server](https://www.maptiler.com/server/) or implement your own. Map tiles can be also bundled with the mobile app or users can download a tileset for a region of their choice.

The SDK is able to display the tiles directly from MBTiles and is running in an offline environment.

## Progressive web applications (PWA)

An alternative way for the development of multiplatform mobile apps is the use of the existing [JavaScript web viewers](https://docs.maptiler.com/sdk-js/examples/mobile-pwa/) while using HTML, CSS, and JavaScript and packaging the web applications into a mobile application (PWA) with a framework like [Apache Cordova](https://cordova.apache.org/) or [Ionic Capacitor](https://capacitorjs.com/docs/).

Modern mobile phones support WebGL and maps are acceptably performant, however native apps are still faster and ensure better compatibility with various devices. Check out the [**How to create a mobile app (PWA) with MapTiler SDK JS**](https://docs.maptiler.com/sdk-js/examples/mobile-pwa/) example.

While developing the mobile apps in JavaScript users can also use native components such as the Cordova app React Native.

You can also develop your applications using [React Native](https://docs.maptiler.com/react-native/) or [Flutter](https://docs.maptiler.com/flutter/).

## Desktop and embedded apps

For the development of native desktop applications and software for hardware appliances with embedded mapping systems powered by Linux, one can use the open-source [MapLibre Native](https://maplibre.org/maplibre-native/docs/book/platforms/linux/index.html). It also has the ability to load the vector tiles from MapTiler, or the OpenMapTiles project and run completely offline.
