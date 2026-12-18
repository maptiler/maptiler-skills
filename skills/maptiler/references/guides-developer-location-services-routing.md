# Source: https://docs.maptiler.com/guides/developer/location-services/routing/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Plan routes | Guides"
description: "Calculate routes and turn-by-turn directions for your app."
---

# Plan routes

Routing finds the way between two or more places and describes how to get there, step by step. Use it to show your users how to get to your shop, or let them plan trips by car, truck, bicycle, or on foot.

MapTiler routing is available through the [**Directions API**](https://docs.maptiler.com/cloud/api/routing/).

## How it works

The Directions API calculates a route from a start to a destination, optionally through stops along the way. You choose how to travel and select relevant options, such as avoiding tolls, setting the truck’s size and weight, or setting the walking speed.

For each route, you get:

-   The route’s geometry, which your app can use to show the route on a map
-   The total travel time and distance
-   Turn-by-turn instructions in over 25 languages
-   Up to 3 alternative routes, if you ask for them

Routing works worldwide, with two limitations to keep in mind:

-   Travel times don’t take traffic into account, live or historical.
-   Truck routes respect the restrictions available in [OpenStreetMap](https://www.openstreetmap.org/about) data.

### Routes on your map

Routing data is independent of the map, so you can draw routes on any map, including your own custom maps. Generally, [_Streets_](https://cloud.maptiler.com/maps/streets-v4/) works well for car and truck routes, and [_Outdoor_](https://cloud.maptiler.com/maps/outdoor-v4/) for walking and cycling routes.

## How to integrate

Pick the option that fits what you’re building:

-   **Route planner on your map:** add the [**Routing control**](https://docs.maptiler.com/sdk-js/modules/routing/) to your [MapTiler SDK JS](https://docs.maptiler.com/sdk-js/) map. Your users get a ready-made panel to search places, pick how to travel, and see the route with turn-by-turn directions. 👉 [Add interactive route planning to your map](https://docs.maptiler.com/sdk-js/examples/routing-control-simple/)
-   **Routing in JavaScript, without a map:** use [**MapTiler Client JS**](https://docs.maptiler.com/client-js/#-routing). It wraps the Directions API in ready-made functions and works both in the browser and in Node.js.
-   **Routing from your backend, in any language:** call the [**Directions API**](https://docs.maptiler.com/cloud/api/routing/) directly. For example, a shop’s website can show directions to the shop from a few preset places, like the train station or the nearest parking lot, without letting visitors search for routes anywhere else.

## Use cases

Check out the [code examples](https://docs.maptiler.com/sdk-js/examples/?q=routing) to see how to add routing to your map app, from a simple route planner to a fully customized one.

## Usage and billing

Routing is billed per request, and each route request counts as 8 requests. To learn more, see [Sessions vs requests](https://docs.maptiler.com/guides/account/sessions-vs-requests/).
