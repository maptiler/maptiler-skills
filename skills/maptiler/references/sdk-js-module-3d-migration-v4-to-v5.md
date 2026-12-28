# Source: https://docs.maptiler.com/sdk-js/modules/3d/migration-v4-to-v5/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "3D JS v4 to v5 migration guide | 3D JS | JavaScript maps SDK"
description: "Upgrade the 3D JS module from version 4 to 5."
---

# 3D JS v4 to v5 migration guide

Version 5 of the 3D JS module works with MapTiler SDK JS v5 and adds an ES module build to the CDN. Everyone upgrading needs to update the SDK together with the module. The section on typed events only applies if you use TypeScript. For the full list of changes, see the [release notes](https://github.com/maptiler/maptiler-3d-js/releases/tag/v5.0.0).

## Before you upgrade

The 3D JS module v5 requires MapTiler SDK JS v5, which is built on MapLibre GL JS v6 and requires WebGL2. Version 4 of the module supports SDK versions up to v4 only, so upgrade both at the same time and follow the [MapTiler SDK JS v4 to v5 migration guide](https://docs.maptiler.com/sdk-js/v4-to-v5-migration-guide/) for the rest of your map code.

## Update the module

### npm

Install version 5 of both packages:

```bash
npm install --save @maptiler/sdk@^5 @maptiler/3d@^5
```

Your imports stay the same.

### CDN

Version 4 of the module was only available as a UMD build, which needed the UMD build of the SDK v4:

```html

<script src="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.umd.min.js"></script>
<link href="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.1/maptiler-sdk.css" rel="stylesheet" />
<script src="https://cdn.maptiler.com/maptiler-3d/v4.0.1/maptiler-3d.umd.min.js"></script>
```

Version 5 adds the ES module build `maptiler-3d.min.mjs`. It doesn’t include the SDK: add an import map that points `@maptiler/sdk` to the SDK ES module build, so that your page and the 3D module share the same SDK. Then load your code as a module.

```html

<link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
<script type="importmap">
  {
    "imports": {
      "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs"
    }
  }
</script>
<script type="module">
  import * as maptilersdk from "@maptiler/sdk";
  import * as maptiler3d from "https://cdn.maptiler.com/maptiler-3d/v5.0.0/maptiler-3d.min.mjs";

  // Your map code, unchanged
</script>
```

If you’d rather keep a UMD setup, `maptiler-3d.umd.min.js` is still available. Load the UMD build of the SDK v5 before it:

```html
<script src="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.umd.min.js"></script>
<link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
<script src="https://cdn.maptiler.com/maptiler-3d/v5.0.0/maptiler-3d.umd.min.js"></script>
```

## Typed events

[Item3D](https://docs.maptiler.com/sdk-js/modules/3d/api/interfaces/Item3D/) events are now typed. Listeners receive an [Item3DEvent](https://docs.maptiler.com/sdk-js/modules/3d/api/types/Item3DEvent/) instead of `any`, and [Item3DEventMap](https://docs.maptiler.com/sdk-js/modules/3d/api/types/Item3DEventMap/) maps each event type to its event. `@maptiler/3d` exports both types.

```ts
import type { Item3DEvent } from "@maptiler/3d";

item.on("click", (event) => {
  // event is Item3DEvent<"click">
  console.log(event.type);
});

function onEnter(event: Item3DEvent<"mouseenter">) {
  // ...
}
item.on("mouseenter", onEnter);
```

This doesn’t change how events work at runtime, and the event data your listeners read is still there. TypeScript may now flag:

-   **Event names:** `on()`, `off()`, `once()`, `fire()` and `listens()` accept only the Item3D event types: `click`, `mouseenter`, `mouseleave`, `mousedown`, `mouseup` and `dblclick`.
-   **Listener types:** a listener whose parameter is typed as something else, for example a DOM `MouseEvent`, no longer matches. Type it as `Item3DEvent` or let TypeScript infer it.

## Get help

-   Browse the updated [3D JS examples](https://docs.maptiler.com/sdk-js/modules/3d/examples/).
-   Ask questions or report issues in the [3D JS repository on GitHub](https://github.com/maptiler/maptiler-3d-js).
-   [Contact support](https://docs.maptiler.com/support/requests/).
