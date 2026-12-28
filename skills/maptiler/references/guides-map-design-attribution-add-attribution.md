# Source: https://docs.maptiler.com/guides/map-design/attribution/add-attribution/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Map attribution and how to add it | Guides | Map design"
description: "Add mandatory license attribution to your MapTiler maps manually."
---

# Map attribution and how to add it

Map attribution is the copyright and licensing information that appears on a map, typically in the bottom corner. It gives credit to the map data providers and is required by their licenses.

Our SDKs and popular mapping libraries usually add the attribution automatically. This page explains what it must contain and how to add it when it’s missing.

## Attribution parts

MapTiler attribution consists of a text part (bottom right) and a logo (bottom left).

![MapTiler attribution example](https://docs.maptiler.com/guides/map-design/attribution/add-attribution/maptiler-attribution.png)

### Text attribution (required)

The text attribution must appear on every map. It includes links to the copyright pages of MapTiler and OpenStreetMap, which is the source of our main map data:

[© MapTiler](https://maptiler.com/copyright) [© OpenStreetMap contributors](https://openstreetmap.org/copyright)

### Logo attribution (free accounts only)

If you have a free account, you also need to display the [MapTiler logo](https://www.maptiler.com/press/#logo) linking to our website, [www.maptiler.com](https://www.maptiler.com/).

## Where to put attribution

You need to include MapTiler attribution on:

-   Dynamic maps in websites or mobile apps – include both text and link
-   Static map images or printed maps – include text on or next to the image
-   Maps in videos, games, or animations – overlay in a corner or include in credits

For complete details, see our [Terms and Conditions](https://www.maptiler.com/terms/#MapDataAttribution).

Need a map without attribution? See [when and how you can remove it](https://docs.maptiler.com/guides/map-design/attribution/remove-attribution/).

## How to add attribution

Find the library you use. MapTiler SDK JS adds the text and the logo. Other libraries only add the text or nothing at all, so with a free account, also [add the logo with HTML](#html).

### MapTiler SDK JS

The text and the logo are shown by default. To configure the logo, use these options:

```js
// Logo display (setting it to false only works with paid plans)
maptilerLogo: true  // default: true

// Logo position
logoPosition: 'bottom-left'  // options: 'top-left', 'top-right', 'bottom-left', 'bottom-right'
```

For more details, see the [MapTiler SDK JS reference](https://docs.maptiler.com/sdk-js/api/controls/#attributioncontrol).

### MapLibre GL JS

The text is shown by default. For more details, see the [MapLibre GL JS reference](https://maplibre.org/maplibre-gl-js/docs/API/classes/AttributionControl/).

### Leaflet

The text is shown by default. For more details, see the [Leaflet reference](https://leafletjs.com/reference.html#control-attribution).

### OpenLayers

By default, the text is collapsed under a button. To meet the license terms, show it expanded:

```js
const attribution = new ol.control.Attribution({
  collapsible: false,
});
const map = new ol.Map({
  controls: ol.control.defaults
    .defaults({ attribution: false })
    .extend([attribution]),
  // other map settings...
})
```

For more details, see the [OpenLayers reference](https://openlayers.org/en/latest/apidoc/module-ol_control_Attribution-Attribution.html).

### Cesium

Cesium doesn’t add the text automatically, so you need to specify it:

```js
const credit = new Cesium.Credit(`<a href="https://www.maptiler.com/copyright/" target="_blank">&copy; MapTiler</a> <a href="https://www.openstreetmap.org/copyright" target="_blank">&copy; OpenStreetMap contributors</a>`, true)
viewer.creditDisplay.addStaticCredit(credit);
```

For more details, see the [Cesium reference](https://cesium.com/learn/ion-sdk/ref-doc/CreditDisplay.html).

### HTML

To add the logo, place this code in the element that wraps your map:

```html
<a href="https://www.maptiler.com"
   style="position:absolute;left:10px;bottom:10px;z-index:999;">
  <img src="https://api.maptiler.com/resources/logo.svg" alt="MapTiler logo">
</a>
```

To add the text, for example next to a static map image, use this code:

```html
<div style="position:absolute;right:10px;bottom:10px;z-index:999;">
  <a href="https://www.maptiler.com/copyright/" target="_blank">
     &copy; MapTiler
  </a>
  <a href="https://www.openstreetmap.org/copyright" target="_blank">
     &copy; OpenStreetMap contributors
  </a>
</div>
```
