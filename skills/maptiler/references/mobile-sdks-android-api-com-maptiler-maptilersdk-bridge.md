# Source: https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "bridge | Mobile sdk | Mobile sdk android | Android"
description: "com.maptiler.maptilersdk.bridge"
---

# bridge

Types

## Types

[MTError](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-error/)

sealed class [MTError](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-error/) : [Exception](https://developer.android.com/reference/kotlin/java/lang/Exception.html)

Represents all the errors that can occur in the MapTiler SDK.

[MTException](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-exception/)

data class [MTException](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-exception/)(val code: [Int](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-int/index.html), val reason: [String](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/index.html))
