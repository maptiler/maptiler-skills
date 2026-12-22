# Source: https://docs.maptiler.com/sdk-js/examples/routing-control-language/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Change the language of the routing control | Routing control | JavaScript maps SDK"
description: "Show route planning and directions in your users' language."
---

# Change the language of the routing control

The [Routing control](https://docs.maptiler.com/sdk-js/modules/routing/) shows its panel and the turn-by-turn directions in 26 languages. By default, it uses the language of the map, and English when it doesn’t support that language.

-   **Set the language:** pass the `locale` option, such as `"de"` or `"ja"`, to the `DirectionsControl` constructor.
-   **Switch the language:** call `setOptions({ locale })` on the control. This example also changes the language of the map labels with `map.setLanguage()`.
-   **Change the wording:** call `translationsConfig.setOverrides()` before you add the control to the map. In this example, the English texts say “Start,” “Destination,” and “Add a waypoint.” The [`Translations`](https://docs.maptiler.com/sdk-js/modules/routing/api/interfaces/maptiler_routing-control.Translations/) type lists the texts you can change.

### NPM module setup

```bash
npm install --save @maptiler/sdk @maptiler/geocoding-control @maptiler/routing-control
```

#### main.js

```js
import { Map, MapStyle, config } from "@maptiler/sdk";
import "@maptiler/sdk/dist/maptiler-sdk.css";
import { DirectionsControl, translationsConfig } from "@maptiler/routing-control/directions";
import "@maptiler/routing-control/style.css";

// Map labels in German
config.primaryLanguage = maptilersdk.Language.GERMAN;
config.apiKey = "YOUR_MAPTILER_API_KEY";
const map = new Map({
  container: "map",
  style: MapStyle.STREETS,
  center: [13.97, 48.17],
  zoom: 7,
});

// Change some English wordings, before the control is added to the map
translationsConfig.setOverrides({
  en: {
    addStop: "Add a waypoint",
    locationPlaceholderFrom: "Start",
    locationPlaceholderTo: "Destination",
  },
});

// Panel and turn-by-turn directions in German
const routing = new DirectionsControl({
  collapsible: false,
  locale: "de",
});
map.addControl(routing, "top-right");

// Switch the language of the panel and of the map labels
const buttons = document.querySelectorAll("#languages button");
buttons.forEach((button) => {
  button.addEventListener("click", () => {
    routing.setOptions({ locale: button.dataset.locale });
    map.setLanguage(maptilersdk.Language[button.dataset.language]);
    buttons.forEach((b) => b.classList.toggle("selected", b === button));
  });
});

const origin = [11.582, 48.1351];
const destination = [16.3725, 48.2083];

// The control has no method to set its locations, so fill in the start
// and the destination through the fields of its panel
function setInitialRoute(origin, destination, originName, destinationName) {
  async function apply() {
    const directions = document.querySelector("maptiler-directions");
    if (!directions) return false;
    await directions.updateComplete;

    const config = directions.shadowRoot?.querySelector("maptiler-directions-configuration");
    if (!config || !config.updateLocation) return false;
    await config.updateComplete;

    const geocoders = config.shadowRoot?.querySelectorAll("maptiler-geocoder");
    if (!geocoders || geocoders.length < 2) return false;

    // Write the place names in the search fields without searching for them
    const setText = (geocoder, text) => {
      const showResults = geocoder.showResultsWhileTyping;
      geocoder.showResultsWhileTyping = false;
      geocoder.setQuery(text);
      geocoder.showResultsWhileTyping = showResults;
    };
    setText(geocoders[0], originName);
    setText(geocoders[geocoders.length - 1], destinationName);
    await config.updateComplete;

    const start = config.locations[0];
    const end = config.locations[config.locations.length - 1];
    config.updateLocation(start.id, { center: origin, text: originName });
    config.updateLocation(end.id, { center: destination, text: destinationName });
    // setQuery() also focuses the field, right after it returns
    await new Promise((resolve) => setTimeout(resolve));
    geocoders.forEach((geocoder) => geocoder.blur());

    return true;
  }

  apply().then((ok) => {
    if (!ok) {
      const timer = setInterval(async () => {
        if (await apply()) clearInterval(timer);
      }, 100);
      setTimeout(() => clearInterval(timer), 3000);
    }
  });
}

map.on("load", () => {
  setInitialRoute(origin, destination, "München", "Wien");
});
```

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="robots" content="noindex" />
    <title>Routing control in different languages</title>
    <link rel="stylesheet" href="./style.css" />
  </head>
  <body>
    <div id="map"></div>
    <div id="languages">
      <button data-locale="en" data-language="ENGLISH">English</button>
      <button data-locale="de" data-language="GERMAN" class="selected">Deutsch</button>
      <button data-locale="es" data-language="SPANISH">Español</button>
      <button data-locale="fr" data-language="FRENCH">Français</button>
      <button data-locale="ja" data-language="JAPANESE">日本語</button>
    </div>
    <script type="module" src="./main.js"></script>
  </body>
</html>
```

#### style.css

```css
html,
body {
  margin: 0;
  padding: 0;
  height: 100%;
}
body {
  display: flex;
}
#map {
  flex: 1 1 auto;
  min-width: 0;
  height: 100%;
}
#languages {
  position: absolute;
  top: 10px;
  left: 10px;
  z-index: 1;
  display: flex;
  gap: 4px;
}
#languages button {
  padding: 6px 10px;
  border: 1px solid #c1cfe4;
  border-radius: 4px;
  background: #ffffff;
  color: #333359;
  font: 13px sans-serif;
  cursor: pointer;
}
#languages button.selected {
  border-color: #3170fe;
  background: #3170fe;
  color: #ffffff;
}
```

### Basic JavaScript setup

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Routing control in different languages</title>
    <script type="importmap">
      {
        "imports": {
          "@maptiler/sdk": "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs",
          "@maptiler/geocoding-control/maptilersdk": "https://cdn.maptiler.com/maptiler-geocoding-control/v4.1.0/maptilersdk.cdn.mjs",
          "@maptiler/routing-control/directions": "https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/directions.cdn.mjs"
        }
      }
    </script>
    <link
      href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css"
      rel="stylesheet"
    />
    <link
      href="https://cdn.maptiler.com/maptiler-routing-control/v1.0.0/style.css"
      rel="stylesheet"
    />
    <style>
      html,
      body {
        margin: 0;
        padding: 0;
        height: 100%;
      }
      body {
        display: flex;
      }
      #map {
        flex: 1 1 auto;
        min-width: 0;
        height: 100%;
      }
      #languages {
        position: absolute;
        top: 10px;
        left: 10px;
        z-index: 1;
        display: flex;
        gap: 4px;
      }
      #languages button {
        padding: 6px 10px;
        border: 1px solid #c1cfe4;
        border-radius: 4px;
        background: #ffffff;
        color: #333359;
        font: 13px sans-serif;
        cursor: pointer;
      }
      #languages button.selected {
        border-color: #3170fe;
        background: #3170fe;
        color: #ffffff;
      }
    </style>
  </head>
  <body>
    <div id="map"></div>
    <div id="languages">
      <button data-locale="en" data-language="ENGLISH">English</button>
      <button data-locale="de" data-language="GERMAN" class="selected">Deutsch</button>
      <button data-locale="es" data-language="SPANISH">Español</button>
      <button data-locale="fr" data-language="FRENCH">Français</button>
      <button data-locale="ja" data-language="JAPANESE">日本語</button>
    </div>
    <script type="module">
      import * as maptilersdk from "@maptiler/sdk";
      import { DirectionsControl, translationsConfig } from "@maptiler/routing-control/directions";

      // Map labels in German
      maptilersdk.config.primaryLanguage = maptilersdk.Language.GERMAN;
      maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
      const map = new maptilersdk.Map({
        container: "map",
        style: maptilersdk.MapStyle.STREETS,
        center: [13.97, 48.17],
        zoom: 7,
      });

      // Change some English wordings, before the control is added to the map
      translationsConfig.setOverrides({
        en: {
          addStop: "Add a waypoint",
          locationPlaceholderFrom: "Start",
          locationPlaceholderTo: "Destination",
        },
      });

      // Panel and turn-by-turn directions in German
      const routing = new DirectionsControl({
        collapsible: false,
        locale: "de",
      });
      map.addControl(routing, "top-right");

      // Switch the language of the panel and of the map labels
      const buttons = document.querySelectorAll("#languages button");
      buttons.forEach((button) => {
        button.addEventListener("click", () => {
          routing.setOptions({ locale: button.dataset.locale });
          map.setLanguage(maptilersdk.Language[button.dataset.language]);
          buttons.forEach((b) => b.classList.toggle("selected", b === button));
        });
      });

      const origin = [11.582, 48.1351];
      const destination = [16.3725, 48.2083];

      // The control has no method to set its locations, so fill in the start
      // and the destination through the fields of its panel
      function setInitialRoute(origin, destination, originName, destinationName) {
        async function apply() {
          const directions = document.querySelector("maptiler-directions");
          if (!directions) return false;
          await directions.updateComplete;

          const config = directions.shadowRoot?.querySelector("maptiler-directions-configuration");
          if (!config || !config.updateLocation) return false;
          await config.updateComplete;

          const geocoders = config.shadowRoot?.querySelectorAll("maptiler-geocoder");
          if (!geocoders || geocoders.length < 2) return false;

          // Write the place names in the search fields without searching for them
          const setText = (geocoder, text) => {
            const showResults = geocoder.showResultsWhileTyping;
            geocoder.showResultsWhileTyping = false;
            geocoder.setQuery(text);
            geocoder.showResultsWhileTyping = showResults;
          };
          setText(geocoders[0], originName);
          setText(geocoders[geocoders.length - 1], destinationName);
          await config.updateComplete;

          const start = config.locations[0];
          const end = config.locations[config.locations.length - 1];
          config.updateLocation(start.id, { center: origin, text: originName });
          config.updateLocation(end.id, { center: destination, text: destinationName });
          // setQuery() also focuses the field, right after it returns
          await new Promise((resolve) => setTimeout(resolve));
          geocoders.forEach((geocoder) => geocoder.blur());

          return true;
        }

        apply().then((ok) => {
          if (!ok) {
            const timer = setInterval(async () => {
              if (await apply()) clearInterval(timer);
            }, 100);
            setTimeout(() => clearInterval(timer), 3000);
          }
        });
      }

      map.on("load", () => {
        setInitialRoute(origin, destination, "München", "Wien");
      });
    </script>
  </body>
</html>
```

## Learn more

Check out the [Routing control JS module reference](https://docs.maptiler.com/sdk-js/modules/routing/) and the list of [supported languages](https://docs.maptiler.com/sdk-js/modules/routing/api/types/maptiler_routing-control.SimpleLocale/).

## Related examples

### [Standalone routing router](https://docs.maptiler.com/sdk-js/examples/routing-control-standalone-router/)

Examples

Plan multi-modal routes with localized languages and distance units.

### [Customize routing control style](https://docs.maptiler.com/sdk-js/examples/routing-control-custom-style/)

Examples

Match the route planning panel and markers to your brand.

### [Change a map's language](https://docs.maptiler.com/sdk-js/examples/language-switch/)

Examples

Use setLanguage function to switch languages dynamically.

### [Geocoding language](https://docs.maptiler.com/sdk-js/examples/geocoding-language/)

Examples

Specify languages for geocoding response text and query weighting.
