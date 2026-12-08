# Source: https://docs.maptiler.com/svelte/maplibre-gl-js/get-started/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Get Started with Svelte and MapLibre GL JS | Svelte | Maplibre gl js"
description: "Display interactive maps in Svelte using MapLibre GL."
---

# Get Started with Svelte and MapLibre GL JS

In this tutorial, you’ll learn how to display a map in Svelte using MapLibre GL JS. Together we will make a simple full-screen map application as an example of how to use MapTiler maps together with Svelte and MapLibre GL JS for your own Svelte app.

## Installation and setting up

1.  Clone the [Get Started with Svelte and MapLibre GL JS](https://github.com/maptiler/get-started-svelte-maplibre-gl-js) repo

```sh
git clone https://github.com/maptiler/get-started-svelte-maplibre-gl-js.git my-svelte-map
```

1.  Navigate to the newly created project folder **my-svelte-map**

```sh
cd my-svelte-map
```

1.  Install dependencies

```sh
npm install
```

1.  Now navigate to the `src` folder and open the `App.svelte` file. Replace `YOUR_MAPTILER_API_KEY` with [your own API key](https://cloud.maptiler.com/account/keys/). Make sure to [secure the key](https://docs.maptiler.com/guides/developer/credentials/api-key/#secure-key) before you publish it.
    
    ```html
    <main>
        <Map id="map"
          style="https://api.maptiler.com/maps/{{site.map-styles.streets}}/style.json?key=YOUR_MAPTILER_API_KEY"
          location={{lng: 16.62662018, lat: 49.2125578, zoom: 14}}
          bind:map={map} bind:zoom={zoom} bind:center={center} />
      </main>
    ```
    
2.  Start your local environment
    

```sh
npm run dev
```

1.  You will find your app on the address `http://localhost:8080/`. Now you should see the map in your browser.

## Learn more

If you want to learn how to create a Svelte component to render a map using MapLibre GL JS see the [How to display a map in Svelte using MapLibre GL JS](https://docs.maptiler.com/svelte/maplibre-gl-js/how-to-use-maplibre-gl-js/) tutorial.

### Svelte with MapTiler maps

If you’re looking to develop Svelte applications with MapTiler SDK JS, check out our tutorial titled [Svelte with MapTiler maps](https://docs.maptiler.com/svelte/). This step-by-step tutorial will provide you with the necessary guidance and examples to create a Svelte component that leverages the power of MapTiler SDK JS mapping library to render maps.
