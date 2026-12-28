# Source: https://docs.maptiler.com/guides/map-design/worldview/language/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Change the map language | Guides | Map design"
description: "Change the language of map labels or show two languages."
---

# Change the map language

You can show the labels in your map in one language, or in two languages at once. The change applies to the whole map.

## Set the language

1.  In [Map Designer](https://docs.maptiler.com/guides/map-design/editor/), open **Settings** (Alt + S) and go to the **Worldview** section.
    
2.  Select the **Language**. Apart from specific languages, there is a `Local` option, which shows each place in the language of its country: München in Germany, Praha in Czechia, and so on.
    
3.  To add a second language under the first one, select the **Translation**. For example, travel maps often combine the traveler’s language with `Local`, because that’s what people see on signs.
    

If a place has no name in the selected language, the map shows its local name.

Note

If the language is `Defined by style`, your map uses different languages in different layers. When you select a language, it replaces all of them.

## Change the language in your app

With MapTiler SDK JS, you can change the language while people use the map, for example to match the language of their browser. See the [list of languages](https://docs.maptiler.com/sdk-js/api/languages/) and these examples:

-   [Set the default language of map labels](https://docs.maptiler.com/sdk-js/examples/language-map/)
-   [Let people switch the language](https://docs.maptiler.com/sdk-js/examples/language-switch/)
-   [Choose the language by the visitor’s location](https://docs.maptiler.com/sdk-js/examples/ip-map-language/)
