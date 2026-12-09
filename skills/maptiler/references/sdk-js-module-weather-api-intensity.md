# Source: https://docs.maptiler.com/sdk-js/modules/weather/api/intensity/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Intesity or TileLayer layer | Weather"
description: "Weather module intensity layer API reference."
---

# Intesity or TileLayer layer

The TileLayer consists of multiple timeframes, every frame is a tile pyramid in a different moment in time. The individual frames are smoothly animated. Decoding of the data and their visual representation is configurable.

**Example**

```js
import { TileLayer, GradientColoringFragment, ColorRamp } from "@maptiler/weather";

  const customLayer = new TileLayer('population', {minZoom: 0, maxZoom: 7},
    [
      new GradientColoringFragment({
        decode: {
          channel: 'r',
          min: 0,
          max: 255,
        },
        stops: ColorRamp.builtin.TURBO.scale(0, Math.sqrt(45000)), // we want to cap at 45k ppl/sqkm
        smooth: true,
        opacity: 1
      }),
    ]
  );
```

## API reference

[Class TileLayer](https://docs.maptiler.com/sdk-js/modules/weather/api-reference/classes/TileLayer/)

## Related layers

-   [Weather Radar layer](https://docs.maptiler.com/sdk-js/modules/weather/api/radar/)
-   [Weather Precipitation layer](https://docs.maptiler.com/sdk-js/modules/weather/api/precipitation/)
-   [Weather Temperature layer](https://docs.maptiler.com/sdk-js/modules/weather/api/temperature/)
-   [Weather Wind layer](https://docs.maptiler.com/sdk-js/modules/weather/api/wind/)
-   [Weather Pressure layer](https://docs.maptiler.com/sdk-js/modules/weather/api/pressure/)
