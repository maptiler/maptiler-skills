# Source: https://docs.maptiler.com/guides/map-design/worldview/language/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Change language in a map | Guides | Map design"
description: "How to change the map language in MapTiler Cloud."
---

# Change language in a map

This page explains how to **change language** in a map. This is done in the MapTiler Map Designer **Settings panel** (Alt+S).

## Change language

In MapTiler Map Designer, go to **Settings (Alt+S)** and see the **Worldview section**.

There are 3 main language options to choose from: **Defined by style**, **English**, and **Local**.

![language-options.png](https://docs.maptiler.com/guides/map-design/worldview/language/20883123960977_9c0e3a4150.webp)

1\. **Defined by style= default setting** for all MapTiler main styles.

2\. **English** = uses English names to make the map understandable for the potential majority of users

3\. **Local =** uses the **native language** of each country (attribute `name` instead of, for example, English naming `name:en`).

The other options allow picking any preferred language. When selecting any other option than Defined by style, MapTiler Map Designer displays **Translation** –⁠ second naming where you can again choose any other language. 

## MapTiler SDK

You can control the map language from [MapTiler SDK](https://www.maptiler.com/sdk-javascript/). This way, you can implement **language changing based on the IP address** of users, among other things. See the documentation and examples below:

-   [Languages](https://docs.maptiler.com/sdk-js/api/languages/)
-   [How to change the default map labels language](https://docs.maptiler.com/sdk-js/examples/language-map/)
-   [Change a map’s language](https://docs.maptiler.com/sdk-js/examples/language-switch/)
-   [How to change the map label language based on the visitor’s location](https://docs.maptiler.com/sdk-js/examples/ip-map-language/)
