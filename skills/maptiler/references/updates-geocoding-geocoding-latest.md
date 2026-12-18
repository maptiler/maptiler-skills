# Source: https://docs.maptiler.com/updates/geocoding/geocoding-latest/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "MapTiler Geocoding – release 2.15.25 | Guides"
description: "Statistical report for MapTiler Geocoding"
---

# MapTiler Geocoding – release 2.15.25

This report provides a snapshot of our [Geocoding](https://docs.maptiler.com/cloud/api/geocoding/) services. We regularly update the indexes to integrate the latest data and introduce new search features.

-   Status: **Production**
-   Production deployment date: **2026-11-11**
-   Index version (data portal): **2.15.25**

## Main changes

-   **Faster reverse geocoding:** Reverse geocoding responses are faster in this release. The average response time went from **188.78 ms** to **132.43 ms**, and 95% of requests now complete in **160 ms** or less, down from **240 ms**. Applications that resolve coordinates to addresses at high volume benefit the most.
-   **Global data refresh:** Full rebuild of the global indexes, adding **522,485** net new features. This includes **438,834** new POIs, **41,034** new addresses, **16,354** new places, **11,280** new natural and landform features, **8,206** new postal codes, and **3,163** new roads.

## Global and regional changes

-   **Global:** Full data refresh from recent OpenStreetMap updates and database improvements.
-   **Hungary:** Central Hungary (Közép-Magyarország) is no longer returned as an administrative region, following a change in OpenStreetMap.

## Data trends and impact

The table below provides a comparison of feature counts between the previous and new database versions, and explain what the change means in practice.

| **Layer / file** | **Previous version (2.15.24)** | **New version (2.15.25)** | **Diff** | **Impact** |
| --- | --- | --- | --- | --- |
| `address` | 30,436,318 | 30,477,352 | +41,034 | Added verified address points. |
| `poi` | 67,481,344 | 67,920,178 | +438,834 | Updated points of interest from OpenStreetMap. |
| `place` | 5,155,538 | 5,171,892 | +16,354 | Continued growth of populated place coverage. |
| `major_landform` | 4,157,621 | 4,168,901 | +11,280 | Updated natural and landform features. |
| `road` | 1,163,836 | 1,166,999 | +3,163 | Added new road geometries and routing linkages. |
| `postal_code` | 4,734,350 | 4,742,556 | +8,206 | Added new postal zones. |
| `neighbourhood` | 83,861 | 85,325 | +1,464 | Updated neighborhood data. |
| `locality` | 153,421 | 153,687 | +266 | Updated local administrative hierarchies. |
| **Total** | **113,867,386** | **114,389,871** | **+522,485** | Overall database growth of **+0.459%**. |

_Only layers with meaningful changes are listed individually. The total reflects the entire global database._

## Required actions

**None.** This release is fully backward-compatible. All index updates apply automatically. API parameters, index names, and response shapes are unchanged.

## Update history

You can find the history of all updates on the [MapTiler Geocoding updates](https://docs.maptiler.com/updates/geocoding/) page.
