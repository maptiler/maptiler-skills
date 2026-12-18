# Source: https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "logging | Mobile sdk | Mobile sdk android | Android"
description: "com.maptiler.maptilersdk.logging"
---

# logging

Types

## Types

[MTLog](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-log/)

data class [MTLog](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-log/)(val message: [String](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/index.html), val type: [MTLogType](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-log-type/))

Log object used with MTLogger.

[MTLoggable](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-loggable/)

interface [MTLoggable](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-loggable/)

Protocol requirement for all Logger objects.

[MTLogger](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-logger/)

object [MTLogger](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-logger/)

Logger class used for SDK logs.

[MTLogLevel](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-log-level/)

sealed class [MTLogLevel](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-log-level/)

SDK log level.

[MTLogType](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-log-type/)

enum [MTLogType](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-log-type/) : [Enum](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-enum/index.html)<[MTLogType](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-log-type/)\>

Type of log messages in the SDK.

[OSLogger](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-o-s-logger/)

class [OSLogger](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-o-s-logger/) : [MTLoggable](https://docs.maptiler.com/mobile-sdk/android/api/-map-tiler-s-d-k/com.maptiler.maptilersdk.logging/-m-t-loggable/)
