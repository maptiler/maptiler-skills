# Source: https://docs.maptiler.com/guides/map-design/worldview/borders/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Show disputed borders | Guides | Map design"
description: "Show disputed borders from the view of a selected country."
---

# Show disputed borders

Some borders are disputed: two or more countries claim the same area, and each of them draws the border differently in its maps. By default, our maps show all disputed borders as dashed lines and don’t take sides. If you need to follow the official view of a specific country, you can change that.

## Select a country’s view

1.  In [Map Designer](https://docs.maptiler.com/guides/map-design/editor/), open **Settings** (Alt + S) and go to the **Worldview** section.
    
2.  In **Borders**, select a country. The borders claimed by this country are then drawn as regular borders.
    

To show all claims again, set **Borders** to `All disputed`.

Note

Missing a country’s point of view, or need to adjust one? [Contact our support](https://docs.maptiler.com/support/requests/).

## Match the visitor’s country

In your own app, the borders can change automatically to match the view of the visitor’s country. The [Geolocation API](https://docs.maptiler.com/cloud/api/geolocation/) detects the country, and your code applies the right view. 👉 [Disputed borders by visitor’s location](https://docs.maptiler.com/sdk-js/examples/ip-disputed-borders/) code example

## Show or hide specific borders

For more control, for example to hide a single claim, [filter](https://docs.maptiler.com/guides/map-design/editor/layers/filtering/) the **Disputed border** layer. It uses the [`country_border_disputed`](https://docs.maptiler.com/schema/planet-v4/#country_border_disputed) data with these attributes:

| Attribute | What it contains | Example |
| --- | --- | --- |
| `claimed_by` | Code of the country that claims the border (ISO 3166-1 alpha-2) | `IN` |
| `disputed_name` | Name of the disputed border or area, without spaces | `WesternSahara` |

To find the value for a specific border, open the **Data** tab of the **Disputed border** layer and click the border in the map.

Note

In older [v3 maps](https://docs.maptiler.com/updates/deprecated/#map-version), disputed borders are in the `boundary` data layer together with all other borders. Keep the filter `disputed` = `1` in place when you add your own.

## Style the borders

People expect disputed borders to look different from the regular ones, most often as a **dashed line**. To change the dashes, open the layer, go to **Advanced outline properties**, and set **Dasharray**. The first number is the length of the dash and the second is the length of the gap. To make the border less prominent, lower its opacity or add a blur.
