# Source: https://docs.maptiler.com/guides/maps-apis/weather/how-to-make-weather-maps/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Add weather data | Guides"
description: "Show weather forecasts or your own weather data on a map."
---

# Add weather data

There are two ways to show weather on your map: use the weather data MapTiler provides, or bring your own. Either way, you display it with the [Weather JS module](https://docs.maptiler.com/sdk-js/modules/weather/) of MapTiler SDK JS, as animated layers on top of your map.

Note

You can use MapTiler weather tools, including the weather data and the Weather JS module, only with MapTiler basemaps.

## Use MapTiler weather data

MapTiler provides a ready-to-use weather forecast with global coverage, hourly forecast for the next 4 days, and fresh data every few hours. It’s available in all plans, including Free.

Adding weather layers to a map counts as a [map session](https://docs.maptiler.com/guides/account/sessions-vs-requests/). Pick a layer and start from its example:

-   [Wind](https://docs.maptiler.com/sdk-js/examples/weather-wind/) – animated wind particles
-   [Temperature](https://docs.maptiler.com/sdk-js/examples/weather-temperature/)
-   [Precipitation](https://docs.maptiler.com/sdk-js/examples/weather-precipitation/)
-   [Radar](https://docs.maptiler.com/sdk-js/examples/weather-radar/)
-   [Pressure](https://docs.maptiler.com/sdk-js/examples/weather-pressure/) – atmospheric pressure

👉 [All weather examples](https://docs.maptiler.com/sdk-js/modules/weather/examples/)

For advanced layers, such as wind arrows and pressure isolines, [contact Sales](https://www.maptiler.com/#contact).

To get the data without the SDK, for example in your backend, use the [Weather API](https://docs.maptiler.com/cloud/api/weather/).

## Use your own weather data

If you have your own weather data, such as output from a weather model, you can animate it the same way:

1.  **Process the data into raster tiles.** Weather data usually comes in NetCDF or GRIB2 format. Convert it into tiles that store the values as RGB colors; one tileset can hold up to three variables, one per color channel. See [How to process NetCDF and GRIB2 data](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/how-to-process-data-in-netcdf-and-grib2-formats/).
2.  **Upload the tiles to MapTiler.** Upload one tileset for each point in time. See [Uploading your data](https://docs.maptiler.com/guides/adding-data/upload-files/).
3.  **Display them with the Weather JS module.** Use a `TileLayer`, add each tileset as one time frame, and set how to decode and color the values. The module animates smoothly between frames. See the [population density example](https://docs.maptiler.com/sdk-js/examples/weather-custom-dataset-population-density/), which uses the same approach for non-weather data.
