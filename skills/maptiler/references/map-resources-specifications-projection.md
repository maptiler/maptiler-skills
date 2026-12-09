# Source: https://docs.maptiler.com/gl-style-specification/projection/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Projection | Gl style specification"
description: "Configure map projections using various types and interpolation expressions."
---

# Projection

The projection configuration

```json
projection: {
  "type": [
    "interpolate",
    ["linear"],
    ["zoom"],
    10,
    "vertical-perspective",
    12,
    "mercator"
  ]
}
```

## type

Optional [ProjectionDefinition](https://docs.maptiler.com/gl-style-specification/types/#ProjectionDefinition). Defaults to `mercator`. Supports [interpolate](https://docs.maptiler.com/gl-style-specification/expressions/#interpolate) expressions.

The projection definition type. Can be specified as a string, a transition state, or an expression.
