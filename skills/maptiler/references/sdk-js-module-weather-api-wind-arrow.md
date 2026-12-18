# Source: https://docs.maptiler.com/sdk-js/modules/weather/api/wind-arrow/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Wind arrow layer | Weather plus"
description: "Weather module wind arrow layer API reference."
---

# Wind arrow layer

The `WindArrowLayer` shows the wind speed in meter per second (**m/s**). Forecast for speed and direction at an altitude of 10 m above ground.

The WindArrowLayer contains both a background to which is applied a color ramp and a set of moving arrow-shaped particles, for this reason, the constructor WindArrowLayer has more options that then other weather layers.

![Wind arrow layer](https://docs.maptiler.com/sdk-js/modules/weather/api/wind-arrow/arrow-wind.webp)

**Example**

```js
import { WindArrowLayer } from "@maptiler/weather-plus";

  // After creating a Map instance like in the `Getting Started`
  const layer = new WindArrowLayer(); // using default settings
```

## API reference

[Class WindArrowLayer](https://docs.maptiler.com/sdk-js/modules/weather/api-reference/classes/WindArrowLayer/)

## Related examples

-   [Weather plus wind arrow layer](https://docs.maptiler.com/sdk-js/examples/weather-plus-wind-arrow/)
