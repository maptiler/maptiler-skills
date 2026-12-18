# Source: https://docs.maptiler.com/sdk-js/api/markers/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Markers and popups | JavaScript maps SDK"
description: "Add interactive markers and popups to maps."
---

# Markers and popups

Elements that can be added to the map. The items in this section exist outside of the map’s `canvas` element as DOM nodes positioned over the viewport.

## Marker

`Marker` adds a point marker to the map. It’s built on the MapLibre marker, so methods like `setLngLat()`, `setPopup()`, and `remove()` and options like `draggable`, `anchor`, and `offset` work as before. On top of that, it adds built-in shapes and sizes, colors that follow the active MapTiler style, collision handling, UI states, transitions, and animations.

Note

Upgrading from SDK v4? See the [marker changes in the migration guide](https://docs.maptiler.com/sdk-js/v4-to-v5-migration-guide/#markers).

### Add markers

Create a marker and add it through the map. Only markers added with `map.addMarker()` take part in collision handling and follow the style’s colors.

```js
// Basic marker
const marker = new maptilersdk.Marker()
  .setLngLat([14.42076, 50.08804]);

map.addMarker(marker);
```

You can also pass the options directly, which makes it easy to create markers from data:

```js
map.addMarker({ lngLat: [14.42076, 50.08804], shape: "circle" });

map.addMarkers(features.map((feature) => ({
  lngLat: feature.geometry.coordinates,
  content: feature.properties.label,
  priority: feature.properties.rank,
  userData: { featureId: feature.id },
})));
```

Each marker has a read-only `id`, which the map uses to find and remove it:

```js
map.getMarker(marker.id);
map.getMarkers();
map.removeMarker(marker.id);
map.removeMarkers([id1, id2]);
map.removeMarkers(); // removes all markers
```

Removing a marker plays its [exit animation](#animations) first, if it has one. To remove markers straight away, pass `{ immediate: true }` as the last argument.

`marker.addTo(map)` still works, but it’s deprecated: it calls `map.addMarker(marker)` and logs a warning in the console.

### Customize the look

Try the options in the [marker shapes example](https://docs.maptiler.com/sdk-js/examples/marker-custom-shapes/).

```js
const marker = new maptilersdk.Marker({
  shape: "bubble-circle", // "maptiler" (default) | "maptiler-full" | "circle" | "square" | "bubble-circle" | "bubble-square"
  size: "l",              // "xs" (10 px dot) | "s" (24 px) | "m" (32 px, default) | "l" (40 px)
  content: "42",          // text shown inside the marker
  outline: 2,             // width in px, or true for the default width
  outlineColor: "#FFFFFF",
  shadow: "medium",       // "none" | "soft" | "medium" | "strong"
  opacity: 1,
  scale: [1.2, 1.2],      // [x, y]
  rotation: 0,            // degrees, rotates the shape
  title: "Prague",        // native tooltip
});
```

Every appearance option has a setter and a getter, such as `setShape()` and `getShape()`. Size `xs` always renders as a small dot, whatever the shape.

#### Colors

A marker has four colors: `innerColor`, `outerColor`, `contentColor`, and `outlineColor`. Unless you set them, they follow the active MapTiler map style and update when the style changes. A color you set stays fixed. To follow the style again, set it back to `undefined`.

```js
marker.setInnerColor("#E53935");
marker.setInnerColor(undefined); // follows the map style again
```

Colors follow the style only for MapTiler maps. With other styles, markers use a default color set.

The styles’ outline color is transparent, so to show an `outline`, set `outlineColor` too.

To match other parts of your app to a marker’s colors, read them from the marker. You get the colors it actually uses, whether you set them or they follow the map style:

```js
const innerColor = marker.getInnerColor();
const outerColor = marker.getOuterColor();
```

#### Content

Besides text (`content`), a marker can show one of these instead:

```js
// A built-in icon
new maptilersdk.Marker({ icon: "cafe" });

// An image or SVG
new maptilersdk.Marker({ url: "https://example.com/icon.svg" });

// Your own HTML or SVG element, for example one managed by React
new maptilersdk.Marker({ element: myElement });
```

Built-in icons: `attraction`, `bar`, `cafe`, `car`, `circle`, `clothes`, `diamond`, `flag`, `heart`, `hospital`, `lodging`, `mall`, `maptiler`, `park`, `restaurant`, `shop`, `square`, `star`, `triangle`, `water`. You can set `icon` only when you create the marker.

With your own `element`, the `shape`, `size`, `title`, `opacity`, `name`, `htmlAttributes`, and `debug` options don’t apply, so set classes and attributes on the element yourself. The SDK also doesn’t adjust the offset, so use `anchor` and `offset` as with a MapLibre marker. The color and shadow options are set on the element as CSS custom properties, so your styles can use them:

```css
.my-marker {
  background: var(--marker-inner-color);
  filter: var(--marker-shadow);
}
```

#### Other options

-   `name`: The marker gets it as a CSS class, so it must be a valid class name.
-   `htmlAttributes`: These attributes are set on the marker’s root element, such as `aria-label` or `data-*`.
-   `userData`: Keep any data you need with the marker.
-   `debug`: Set to `true` to show the marker’s bounding box and center point.

### Avoid overlapping markers

By default, all markers are shown, even when they overlap. To declutter the map, choose what happens when markers collide. Where markers overlap, the one with the higher `priority` wins. Markers without a `priority` count as `0`. With equal priorities, the marker added to the map first wins.

```js
// Default for all markers on the map
map.setMarkerCollisionOptions({ behaviour: "hide-by-priority" });

// Or per marker
const marker = new maptilersdk.Marker({
  priority: 10,
  collisionBehaviour: "minimize-by-priority",
  minimizedOptions: { innerColor: "#999999" }, // look of the minimized marker
});
```

-   `always-show`: The marker is never hidden. This is the default.
-   `hide-by-priority`: The marker is hidden behind a higher-priority marker.
-   `minimize-by-priority`: The marker shrinks to a small dot behind a higher-priority marker. Use `minimizedOptions` to change how the minimized marker looks.

A marker’s `priority` is a number. It also sets the marker’s `z-index`. By default, collisions are tested on the marker’s bounding box. To use a square centered on the marker instead, set `collisionRadius` in pixels. The square’s sides are twice the radius.

`map.setMarkerCollisionOptions()` also takes these options:

-   `proximityPadding`: Sets how close markers must be, in pixels, to count as near each other.
-   `accuracy`: Use `"high"` (default), or `"low"`, which is faster but less precise for rotated markers.
-   `transitionDuration`, `transitionEasing`: Set the timing of the fade when markers hide and show.

To react to collisions, listen to `markeroverlap` and `markerproximity`. They fire only when other markers start or stop colliding with this one:

```js
marker.on("markeroverlap", ({ entered, exited, current }) => {
  console.log(`${current.length} markers overlap this one`);
});

marker.getCollisionDisplayState(); // "visible" | "hidden" | "minimized"
```

Markers outside the visible part of the map are hidden and skipped by collision handling.

See it in the [collision example](https://docs.maptiler.com/sdk-js/examples/marker-collision-management/).

For thousands of points from a tileset or a GeoJSON source, use the [Marker Layout module](https://docs.maptiler.com/sdk-js/modules/marker-layout/) instead. It works out which markers fit on screen, so the page only creates elements for those.

### Change look on interaction

Set how a marker looks while it’s hovered, focused, pressed (`active`), or dragged. The marker returns to its own look when the state ends. If more than one state applies at once, their settings are combined.

```js
const marker = new maptilersdk.Marker({
  draggable: true,
  states: {
    hover: { scale: [1.2, 1.2], shadow: "strong" },
    active: { innerColor: "#003080" },
    focus: { outline: 2, outlineColor: "#FFB300" },
    dragging: { opacity: 0.7 },
  },
});

marker.setUIState("hover", { size: "l" }); // change a state later
```

Markers can get keyboard focus. Clicking the map removes the focus.

See it in the [animations and UI states example](https://docs.maptiler.com/sdk-js/examples/marker-animation-states/).

### Animate changes

To make a property ease to its new value instead of jumping, set a transition for it as `[duration, easing, delay]`, with the duration and delay in milliseconds. You can transition `position`, `scale`, `rotation`, and the four colors.

```js
const marker = new maptilersdk.Marker({
  transitions: {
    position: [600, "QuadraticInOut"],
    innerColor: [400, "Linear", 100],
  },
});

marker.setLngLat([14.43, 50.09]); // glides to the new position
marker.setTransitionForProperty("rotation", [300]);
marker.setTransitionForProperty("position", null); // position changes jump again
```

The easing names are the same as in `MaptilerAnimation`. Transitions fire `transitionstart` and `transitionend` events with the property being changed.

### Animate on add and remove

Play an animation when a marker is added (`enter`), loop one while it’s on the map (`idle`), and play another when it’s removed (`exit`):

```js
const marker = new maptilersdk.Marker({
  animations: {
    enter: { preset: "drop" },                     // "fade" | "grow" | "pop" | "drop" | "bounce"
    idle: { preset: "pulsescale", iterations: 3 }, // "pulsescale" | "pulseopacity" | "ring" | "bounce"
    exit: { preset: "fade", duration: 300 },       // "fade" | "shrink" | "pop" | "explode"
  },
});
```

Each animation also accepts `duration`, `delay`, and `easing`, and presets accept `magnitude` to tone the motion down (below `1`) or exaggerate it (above `1`). The `idle` animation loops forever unless you set `iterations`.

For your own animation, pass `custom` instead of `preset`: a function that runs every frame with the animation’s progress from `0` to `1` and the marker.

```js
const marker = new maptilersdk.Marker({
  animations: {
    enter: {
      duration: 800,
      easing: "ElasticOut",
      custom: (progress, marker) => marker.setScale([progress, progress]),
    },
  },
});
```

See it in the [animations and UI states example](https://docs.maptiler.com/sdk-js/examples/marker-animation-states/).

### Events

| Event | When it fires |
| --- | --- |
| `click` | When the user clicks the marker. |
| `dragstart`, `drag`, `dragend` | While the user drags a `draggable` marker. |
| `markeroverlap`, `markerproximity` | When other markers start or stop colliding with this one. See [Avoid overlapping markers](#collisions). |
| `transitionstart`, `transitionend` | When a [transition](#transitions) starts and ends. |
| `enteranimationstart`, `enteranimationend`, `idleanimationstart`, `idleanimationiteration`, `idleanimationend`, `exitanimationstart`, `exitanimationend` | During [animations](#animations). Each event includes the `preset`, or `"custom"`. |

For other DOM events, such as `mouseenter`, add listeners to `marker.getElement()`.

### CSS classes and variables

| Class or variable | Purpose |
| --- | --- |
| `.marker-transform-wrapper` | Inner wrapper that carries the scale and rotation. |
| `.marker-shape`, `.marker-outer`, `.marker-inner`, `.marker-content` | Parts of the built-in marker shape. |
| `.maptiler-sdk-marker-font` | MapTiler font used for text content. |
| `.maptiler-marker-collision-hidden`, `.maptiler-marker-collision-culled`, `.maptiler-marker-collision-fade` | Markers hidden or fading because of collisions. |
| `--marker-inner-color`, `--marker-outer-color`, `--marker-content-color`, `--marker-outline-color`, `--marker-shadow` | Marker colors and shadow, also set on your own `element`. |
| `--maptiler-collision-transition-duration`, `--maptiler-collision-transition-easing` | Timing of the collision fade. |

To add your own classes, use `marker.classList`.

### Altitude (experimental)

Warning

Marker altitude is experimental, so its API and look may change.

Raise a marker above the ground. It keeps its place when the map is tilted or rotated, and works with terrain and the globe.

```js
marker.setAltitude(500);                         // 500 m above the terrain (or sea level without terrain)
marker.setAltitude(1200, { relativeTo: "sea" }); // 1200 m above sea level
marker.setAltitude(false);                       // back on the map surface

marker.setGroundLine(true); // dashed line from the marker down to the ground
```

Style the ground line with your own CSS on the `.maptiler-marker-groundline` class, or add your own class with `setGroundLine(true, { className: "my-line" })`. Markers below the ground get the `.maptiler-marker-altitude-occluded` class.

### Use the MapLibre marker

If you need the plain MapLibre marker, for example to keep existing code working without changes, use `MarkerMLGL`. It doesn’t have any of the features above.

```js
const marker = new maptilersdk.MarkerMLGL({ color: "#FF0000" })
  .setLngLat([14.42076, 50.08804])
  .addTo(map);
```

### API reference

-   [Class Marker](https://docs.maptiler.com/sdk-js/api-reference/classes/Marker/)
-   [Class MarkerMLGL](https://docs.maptiler.com/sdk-js/api-reference/classes/MarkerMLGL/)

### Related examples

-   [Display simple marker on the map](https://docs.maptiler.com/sdk-js/examples/default-marker/)
-   [Customize marker shapes, colors, and adaptive styles](https://docs.maptiler.com/sdk-js/examples/marker-custom-shapes/)
-   [Marker animations, transitions, and interactive UI states](https://docs.maptiler.com/sdk-js/examples/marker-animation-states/)
-   [Marker lifecycle animations: enter, idle, and exit](https://docs.maptiler.com/sdk-js/examples/marker-lifecycle-animations/)
-   [Marker collision management and priorities](https://docs.maptiler.com/sdk-js/examples/marker-collision-management/)
-   [Position markers at different altitudes with 3D terrain](https://docs.maptiler.com/sdk-js/examples/marker-altitude/)
-   [Add custom icons with markers](https://docs.maptiler.com/sdk-js/examples/custom-marker-icons/)
-   [Create a draggable marker](https://docs.maptiler.com/sdk-js/examples/drag-a-marker/)
-   [Animate a marker](https://docs.maptiler.com/sdk-js/examples/animate-marker/)
-   [Moving marker on click](https://docs.maptiler.com/sdk-js/examples/move-marker/)
-   [Attach a popup to a marker instance](https://docs.maptiler.com/sdk-js/examples/set-popup/)
-   [Display HTML clusters with custom properties](https://docs.maptiler.com/sdk-js/examples/cluster-html/)

## ImageViewerMarker

Creates an `ImageViewerMarker` instance. This class behaves similarly to `Marker` but works with image pixels instead of geographic coordinates (latitude and longitude).

**Example**

```js
const marker = new maptilersdk.ImageViewerMarker({})
  .setPosition([10, 20])
  .addTo(imageViewer);
```

```js
// Set options
const marker = new maptilersdk.ImageViewerMarker({
  color: "#FFFFFF",
  draggable: true,
})
  .setPosition([30.5, 50.5])
  .addTo(imageViewer);
```

### API reference

[Class ImageViewerMarker](https://docs.maptiler.com/sdk-js/api-reference/classes/ImageViewerMarker/)

### Related examples

-   [Add markers to a non-georeferenced image](https://docs.maptiler.com/sdk-js/examples/image-viewer-marker/)

## Popup

A popup component.

**Example**

```js
const markerHeight = 50;
const markerRadius = 10;
const linearOffset = 25;

const popupOffsets = {
  'top': [0, 0],
  'top-left': [0, 0],
  'top-right': [0, 0],
  'bottom': [0, -markerHeight],
  'bottom-left': [linearOffset, (markerHeight - markerRadius + linearOffset) * -1],
  'bottom-right': [-linearOffset, (markerHeight - markerRadius + linearOffset) * -1],
  'left': [markerRadius, (markerHeight - markerRadius) * -1],
  'right': [-markerRadius, (markerHeight - markerRadius) * -1],
};

const popup = new maptilersdk.Popup({ offset: popupOffsets, className: 'my-class' })
  .setLngLat(e.lngLat)
  .setHTML("<h1>Hello World!</h1>")
  .setMaxWidth("300px")
  .addTo(map);
```

### API reference

[Class Popup](https://docs.maptiler.com/sdk-js/api-reference/classes/Popup/)

### Related examples

-   [Display a popup](https://docs.maptiler.com/sdk-js/examples/popup/)
-   [Display a popup on hover](https://docs.maptiler.com/sdk-js/examples/popup-on-hover/)
-   [Display a popup on click](https://docs.maptiler.com/sdk-js/examples/popup-on-click/)
-   [Attach a popup to a marker instance](https://docs.maptiler.com/sdk-js/examples/set-popup/)
