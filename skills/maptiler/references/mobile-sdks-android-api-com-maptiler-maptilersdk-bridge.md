# Source: https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "bridge | Mobile sdk | Mobile sdk android | Android"
description: "com.maptiler.maptilersdk.bridge"
---

# bridge

Types

## Types

[JSString](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-j-s-string/)

typealias [JSString](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-j-s-string/) = [String](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/index.html)

[MTBridge](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-bridge/)

class [MTBridge](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-bridge/)(executor: [MTCommandExecutable](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-command-executable/)?)

Class responsible for bridging external implementations and Kotlin code

[MTBridgeReturnType](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-bridge-return-type/)

sealed class [MTBridgeReturnType](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-bridge-return-type/)

[MTCommand](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-command/)

interface [MTCommand](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-command/)

Protocol for all types of commands.

[MTCommandExecutable](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-command-executable/)

interface [MTCommandExecutable](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-command-executable/)

[MTError](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-error/)

sealed class [MTError](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-error/) : [Exception](https://developer.android.com/reference/kotlin/java/lang/Exception.html)

Represents all the errors that can occur in the MapTiler SDK.

[MTException](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-exception/)

data class [MTException](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.bridge/-m-t-exception/)(val code: [Int](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-int/index.html), val reason: [String](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/index.html))
