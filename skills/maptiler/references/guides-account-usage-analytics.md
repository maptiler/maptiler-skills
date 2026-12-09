# Source: https://docs.maptiler.com/guides/account/usage-analytics/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Usage analytics for sessions and requests | Guides | Maps apis | Maps platform"
description: "Monitor MapTiler API usage, tile requests, and map sessions."
---

# Usage analytics for sessions and requests

Your MapTiler account contains a section that gives you exact service usage. This page explains the analytics and advises how to use them.

1.  Go to [Analytics](https://cloud.maptiler.com/account/analytics) to see your usage visualized in interactive charts.
2.  Note that [**requests** and **sessions**](https://docs.maptiler.com/guides/account/sessions-vs-requests/) are displayed and billed separately.

## Periods and filtering

Usage data are aggregated into days or months. Only the whole day is always displayed. Daily statistics are available for the past 90 days or you can display monthly statistics for all the time. Charts display the list of used Services from [api.maptiler.com](https://api.maptiler.com) by default. Switching it to view divided by API keys or Service credentials is also possible.

![Frame 4.png](https://docs.maptiler.com/guides/account/usage-analytics/21424413719185_cba24b5538.webp)

## Estimated cost

The estimated amount for the current period is computed as the daily average (of the past 28 days) multiplied by the remaining days. It’s an “extra day” in a chart and it is added to daily periods for 30 or 90 days. Estime is not present in the exported file.

![Frame 6.png](https://docs.maptiler.com/guides/account/usage-analytics/21424413733777_c5d3d8db9a.png)

## Data export

On the right side, use the **Download** button to download a CSV file for a filtered view. For export automation, see the API section below.

![Frame 3.png](https://docs.maptiler.com/guides/account/usage-analytics/21424408623889_0d9ebc5f7d.webp)

## Filtering by API key

It is highly recommended to always use a designated API key for each of your websites or projects. It’s safer and makes it possible to analyze traffic separately. Don’t forget to [set the description and origin](https://docs.maptiler.com/guides/maps-apis/maps-platform/how-to-protect-your-map-key/) for each key.

![Frame 5.png](https://docs.maptiler.com/guides/account/usage-analytics/21424408635409_2b72ce8ac6.webp)

## API for analytics

The API endpoint is available for fetching usage data with Service credentials. There is a possibility to export data in CSV or JSON format. The detailed endpoint description is documented in the [API reference](https://docs.maptiler.com/cloud/admin-api).

![Frame 2.png](https://docs.maptiler.com/guides/account/usage-analytics/21424413762833_1c1f9a35b9.webp)
