# Source: https://docs.maptiler.com/updates/geocoding/geocoding-latest/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "MapTiler Geocoding – release 2.15.26 | Guides"
description: "Statistical report for MapTiler Geocoding"
---

# MapTiler Geocoding – release 2.15.26

This report provides a snapshot of our [Geocoding](https://docs.maptiler.com/cloud/api/geocoding/) services. We regularly update the indexes to integrate the latest data and introduce new search features.

-   Status: **Production**
-   Production deployment date: **2026-12-16**
-   Index version (data portal): **2.15.26**

## Main changes

-   **Japanese addresses to the building:** A Japanese address was returned at the district level at best. A convenience store in Morioka came back as `1 盛岡市` (“Morioka 1”), a description that fits a building in most blocks of the city. Addressed in this release – **174,528** Japanese addresses are now searchable down to the individual building, in Japanese and in English. Of 100 randomly selected addresses, those resolved to the correct building rose from **0** to **88**.
-   **Incomplete place names:** Search results sometimes contained an empty component, returning names such as `バギバギ, , 宮古市` with a doubled separator. Addressed in this release – place names are returned without the gap in Japan, Brazil, Australia, Latvia, Indonesia, and South Korea.
-   **House numbers with suffixes:** An address written with a suffix, such as `Gudrunstraße 102/1`, could return a different building and a different postal code. Addressed in this release – the same queries now resolve to the intended address in Vienna, Auckland, Tallinn, and other cities where this notation is used.
-   **Caribbean place hierarchy:** Searching for `Oranjestad` returned `Oranjestad, Nederland`, omitting the country the place belongs to. Addressed in this release – results now read `Oranjestad, Aruba, Nederland`, and the same applies to Curaçao and Sint Maarten.
-   **Global data refresh:** Full rebuild of the global indexes, adding **798,746** net new features. This includes **633,173** new POIs, **90,860** new addresses, **41,142** new places, **21,140** new natural and landform features, **6,270** new roads, and **3,323** new postal codes.

## Global and regional changes

-   **Global:** Full data refresh from recent OpenStreetMap updates and database improvements.
-   **Japan:** Addresses resolve to the individual building, with kanji, half-width, and full-width digits all returning the same result.
-   **Austria:** Addresses written with a house-number suffix return the intended building and postal code.
-   **Aruba, Curaçao, Sint Maarten:** Results include the constituent country in the place hierarchy.

## Required actions

**None.** This release is fully backward-compatible. All index updates apply automatically. API parameters, index names, and response shapes are unchanged.

## Update history

You can find the history of all updates on the [MapTiler Geocoding updates](https://docs.maptiler.com/updates/geocoding/) page.
