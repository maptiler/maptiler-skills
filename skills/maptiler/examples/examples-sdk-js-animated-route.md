# Source: https://docs.maptiler.com/sdk-js/examples/animated-route/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Animations and Animated Routes | JavaScript maps SDK"
description: "Animates a path or route on the map based on keyframes or GeoJSON data."
---

# Animations and Animated Routes

This example shows how to animate a path or route on the map based on keyframes or GeoJSON data. Animated line styling and camera following make it ideal for visualizing routes, playback tracks, or timeline-based geographic events.

### NPM module setup

```bash
npm install --save @maptiler/sdk
```

#### main.js

```js
import { config, Map, MapStyle, AnimatedRouteLayer, MaptilerAnimation, resamplePath, parseGeoJSONFeatureToKeyframes, Marker, LngLat } from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

config.apiKey = "YOUR_MAPTILER_API_KEY";
  const map = new Map({
    container: "map",
    style: MapStyle.HYBRID,
    center: [-17.0123, 32.7579],
    zoom: 9.59,
    terrain: true,
    centerClampedToGround: false,
    hash: true,
  });

  function getElementsByIds(ids) {
    return ids.map((id) => document.getElementById(id));
  }

  const BORDER_COLOR = "#333333";
  const FILL_COLOR = "#FFD600"; // High-visibility Sun Yellow
  const INACTIVE_LINE_COLOR = [100, 116, 139, 1.0]; // Rocky Slate Blue
  const ACTIVE_LINE_COLOR = [255, 87, 34, 1.0]; // Vibrant Safety Orange

  map.on("load", async function () {
    const response = await fetch("/sdk-js/examples/animated-route/data/seixal-funchal.geojson");
    const pathGeojson = await response.json();
    const ROUTE_SOURCE_ID = "routes";

    map.addSource(ROUTE_SOURCE_ID, {
      type: "geojson",
      data: pathGeojson,
      lineMetrics: true, // this is needed for the animated route
    });

    map.addLayer({
      id: ROUTE_SOURCE_ID,
      type: "line",
      source: ROUTE_SOURCE_ID,
      layout: {
        "line-join": "round",
        "line-cap": "round",
        visibility: "visible",
      },
      paint: {
        "line-color": `rgba(${INACTIVE_LINE_COLOR.join(",")})`,
        "line-width": 2,
        "line-gap-width": 1,
      },
    });

    const animatedRouteLayer = new AnimatedRouteLayer({
      source: {
        id: ROUTE_SOURCE_ID,
        layerID: ROUTE_SOURCE_ID,
      },
      duration: 150000,
      // delay: 1000,
      iterations: 1,
      pathStrokeAnimation: {
        activeColor: ACTIVE_LINE_COLOR,
        inactiveColor: INACTIVE_LINE_COLOR,
      },
      cameraAnimation: {
        follow: true,
        pathSmoothing: {
          resolution: 1000,
          epsilon: 100,
        },
      },
    });

    map.addLayer(animatedRouteLayer);

    animatedRouteLayer.addEventListener("playbackratechange", (e) => {
      const playbackRateElement = document.getElementById("playbackRate");
      if (!playbackRateElement) return;
      playbackRateElement.innerText = e.playbackRate.toFixed(1) + "x";
    });

    const [playButton, pauseButton, fasterButton, slowerButton] = getElementsByIds([
      "play",
      "pause",
      "faster",
      "slower",
      "time",
    ]);

    const prologueAnimation = new MaptilerAnimation({
      keyframes: getPrologueKeyframes(),
      duration: 10000,
      iterations: 1,
    });

    const epilogueAnimation = new MaptilerAnimation({
      keyframes: getEpilogueKeyframes(),
      duration: 10000,
      iterations: 1,
    });

    let activeAnimation = prologueAnimation;

    const { coordinates: pathCoordinates } = pathGeojson.features[0].geometry;

    const markerPathFeature = {
      type: "Feature",
      geometry: {
        type: "LineString",
        // we have to resample the path placing the points at approximately equal distances
        // to ensure that the marker movement is continuous and not jumpy
        coordinates: resamplePath(pathCoordinates, 10),
      },
      properties: {},
    };

    const markerMovementKeyframes = parseGeoJSONFeatureToKeyframes(
      markerPathFeature,
      {
        pathSmoothing: false,
      },
    );

    // now we create the marker movement animation
    const markerMovementAnimation = new MaptilerAnimation({
      keyframes: markerMovementKeyframes,
      duration: 150000,
      iterations: 1,
    });

    // we're going to chain these animations together to create a loop
    prologueAnimation.addEventListener("animationend", () => {
      activeAnimation.pause();
      activeAnimation = animatedRouteLayer.animationInstance;
      prologueAnimation.reset();
      animatedRouteLayer.animationInstance?.reset();
      activeAnimation.play();
      markerMovementAnimation.play();
    });

    animatedRouteLayer.addEventListener("animationend", () => {
      activeAnimation.pause();
      markerMovementAnimation.pause();
      markerMovementAnimation.reset();
      activeAnimation = epilogueAnimation;
      epilogueAnimation.reset();
      epilogueAnimation.play();
    });

    epilogueAnimation.addEventListener("animationend", () => {
      activeAnimation.pause();
      activeAnimation = prologueAnimation;
      prologueAnimation.reset();
      prologueAnimation.play();
    });
    // update the map on every frame
    prologueAnimation.addEventListener("timeupdate", (e) => {
      const { lng, lat, zoom, bearing, pitch, elevation } = e.props;
      map.jumpTo({
        center: [lng, lat],
        zoom,
        bearing,
        pitch,
        elevation,
      });
    });

    // update the map on every frame
    epilogueAnimation.addEventListener("timeupdate", (e) => {
      const { lng, lat, zoom, bearing, pitch, elevation } = e.props;
      map.jumpTo({
        center: [lng, lat],
        zoom,
        bearing,
        pitch,
        elevation,
      });
    });

    const element = createMarkerElement();

    const hikerMarker = new Marker({
      element,
      offset: [0, -20],
      subpixelPositioning: true,
    });

    hikerMarker.setLngLat(new LngLat(pathCoordinates[0][0], pathCoordinates[0][1]));

    map.addMarker(hikerMarker);

    const poiMarkers = createPOIMarkers(map);

    markerMovementAnimation.addEventListener("timeupdate", (e) => {
      const { lng, lat } = e.props;

      hikerMarker.setLngLat(new LngLat(lng, lat));

      poiMarkers.forEach((marker) => {
        const markerPosition = marker.getLngLat();
        const distance = markerPosition.distanceTo(new LngLat(lng, lat));
        if (distance < 2000) {
          marker.setOpacity("1");
        } else {
          marker.setOpacity("0");
        }
      });
    });

    playButton?.addEventListener("click", () => {
      activeAnimation.play();
      if (activeAnimation === animatedRouteLayer.animationInstance) {
        markerMovementAnimation.play();
      }
    });

    pauseButton?.addEventListener("click", () => {
      markerMovementAnimation.pause();
      activeAnimation.pause();
    });

    fasterButton?.addEventListener("click", () => {
      if (!animatedRouteLayer.animationInstance) return;
      const currentSpeed = animatedRouteLayer.animationInstance.getPlaybackRate();
      animatedRouteLayer.animationInstance.setPlaybackRate(currentSpeed + 0.2);
      markerMovementAnimation.setPlaybackRate(currentSpeed + 0.2);
    });

    slowerButton?.addEventListener("click", () => {
      if (!animatedRouteLayer.animationInstance) return;
      const currentSpeed = animatedRouteLayer.animationInstance.getPlaybackRate();
      animatedRouteLayer.animationInstance.setPlaybackRate(currentSpeed - 0.2);
      markerMovementAnimation.setPlaybackRate(currentSpeed - 0.2);
    });
  });

  function getPrologueKeyframes() {
    return [
      {
        delta: 0,
        easing: "QuadraticInOut",
        props: {
          pitch: 0,
          bearing: 0,
          zoom: 9.59,
          lng: -16.908952,
          lat: 32.649586,
          elevation: 0,
        },
      },
      {
        delta: 1,
        props: {
          bearing: -156.49466366292853,
          zoom: 13.14256413193706,
          pitch: 58.769725012060896,
          lng: -17.107004,
          lat: 32.824355,
          elevation: 0,
        },
      },
    ];
  }

  function getEpilogueKeyframes() {
    return [
      {
        delta: 0,
        easing: "QuadraticInOut",
        props: {
          bearing: -35.240997486619506,
          zoom: 13.0753,
          pitch: 63.5,
          lng: -16.908952,
          lat: 32.649586,
          elevation: 1276,
        },
      },
      {
        delta: 1,
        props: {
          pitch: 0,
          bearing: 0,
          zoom: 8.59,
          lng: -16.908952,
          lat: 32.649586,
          elevation: 0,
        },
      },
    ];
  }

  function createMarkerElement() {
    const html = `
  <div style="width: 30px; height: 30px; border-radius: 50% 50% 50% 0%; border: 2px solid ${BORDER_COLOR}; background: ${FILL_COLOR}; color: ${BORDER_COLOR}; display: flex; justify-content: center; align-items: center; transform: rotateZ(-45deg);">
    <svg style="transform: rotateZ(45deg);" xmlns="http://www.w3.org/2000/svg" width="2em" height="2em" viewBox="0 0 100 100">
      <title xmlns="">hiker</title>
      <path fill="currentColor" fill-rule="evenodd" d="M46.43 7.5c4.055 0 7.337 3.379 7.337 7.434s-3.282 7.433-7.337 7.433s-7.434-3.379-7.434-7.433S42.376 7.5 46.43 7.5m.483 15.543c2.79-.087 4.947 1.649 6.082 3.476l7.723 12.84l13.516 5.696c3.861 1.64 2.027 6.757-2.317 5.599a5 5 0 0 0-.483-.29l-9.075 20.08s2.896 6.662 6.565 14.193c3.572 7.626-5.117 10.909-8.303 3.861l-3.185-7.144l-4.634 10.137l-1.931-.869l5.406-11.778l-9.075-19.79c-.386.096-.772 0-1.255 0c0 0-10.523 23.941-13.42 30.217c-2.799 6.275-11.101 2.51-8.302-3.67c2.8-6.178 16.123-36.202 16.123-36.202l-9.903.162c-1.5.013-1.859-.226-1.954-1.35c-.153-2.97-.415-9.958.272-13.197c.886-4.175 1.415-8.77 4.344-10.137s8.013 2.414 8.013 2.414c.772-2.51 3.186-4.248 5.793-4.248m5.985 15.06V49.69l8.303 18.15l8.302-18.247l-12.067-5.02c-.58-.29-1.062-.676-1.449-1.255z" color="currentColor"/>
  </div>
`;
    const wrapper = document.createElement("div");
    wrapper.innerHTML = html.trim();
    return wrapper;
  }

  const routePoints = [
    {
      name: "Seixal",
      position: [-17.108631134033203, 32.821253855363125],
      img: "/routes/img/seixal.jpg",
    },
    {
      name: "Seixal Jungle",
      position: [-17.116012573242188, 32.815627602890586],
      img: "/routes/img/seixal-jungle.jpg",
    },
    {
      name: "Fanal Forest",
      position: [-17.14094638824463, 32.80906319137108],
      img: "/routes/img/fanal.jpg",
    },
    {
      name: "Cascata das 25 Fontes",
      position: [-17.125368118286133, 32.765660959792896],
      img: "/routes/img/25-fontes.jpg",
    },
    {
      name: "Cascata do Risco",
      position: [-17.125303745269775, 32.761420620845456],
      img: "/routes/img/risco.jpg",
    },
    {
      name: "Levada do Paul",
      position: [-17.12618350982666, 32.74768775443496],
      img: "/routes/img/serra-paul.jpg",
    },
    {
      name: "Pico Ruivo",
      position: [-16.942806243896484, 32.75869587094758],
      img: "/routes/img/serra-paul-2.jpg",
    },
    {
      name: "Pico do Areeiro",
      position: [-16.928086280822754, 32.73555920531017],
      img: "/routes/img/areeiro.jpg",
    },
    { name: "Funchal", position: [-16.908952, 32.649586], img: "/routes/img/coral.jpg" },
  ];

  function createPOIMarkerElement(name, img) {
    const id = name.replace(/ /g, "-").toLowerCase();
    const html = `
  <div id="marker-${id}" style="width: 2.5rem; transform: rotateZ(-45deg); height: 2.5rem; border-radius: 50% 50% 50% 0%; border: 2px solid ${BORDER_COLOR}; background: green; color: ${BORDER_COLOR}; display: flex; justify-content: center; align-items: center;">
    <div style="transform: rotateZ(45deg); border-radius: 50%; border: 0.5rem; width: 100%; height: 100%; background-image: url(${img}); background-size: contain; background-position: center; background-repeat: no-repeat;">
    </div>
  </div>
`;
    const wrapper = document.createElement("div");
    wrapper.innerHTML = html.trim();
    wrapper.style.opacity = "0";
    return wrapper;
  }

  function createPOIMarkers(map) {
    return routePoints.map((point) => {
      const marker = new Marker({
        element: createPOIMarkerElement(point.name, point.img),
        offset: [0, -32],
        opacity: "0",
        subpixelPositioning: true,
      });
      marker.setLngLat(new LngLat(point.position[0], point.position[1]));
      map.addMarker(marker);
      return marker;
    });
  }
```

#### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="robots" content="noindex">
  <title>Animations and Animated Routes | NPM example</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div class="controls-container">
    <div class="controls">
      <button id="play">Play</button>
      <button id="pause">Pause</button>
      <button id="faster">Faster</button>
      <button id="slower">Slower</button>
      <div id="playbackRate" class="padded">1.0x</div>
    </div>
    <div id="keyframeName" class="padded" style="display: none"></div>
  </div>
  <div id="map"></div>
  <script type="module" src="./main.js"></script>
</body>
</html>
```

#### style.css

```css
body {
  margin: 0;
  padding: 0;
}

#map {
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100%;
}

.controls-container {
  position: absolute;
  top: 16px;
  left: 16px;
  gap: 8px;
  z-index: 1;
}

.controls {
  display: flex;
}

.padded,
button {
  display: inline-flex;
  align-items: center;
  border-radius: 8px;
  background-color: white;
  padding: 8px;
  border: 1px solid #ccc;
  font-size: 16px;
  margin-right: 4px;
}

button {
  cursor: pointer;
}
```

### Basic JavaScript setup

```html
<html lang="en">

<head>
  <meta charset="UTF-8" />
  <meta http-equiv="X-UA-Compatible" content="IE=edge" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Animations and Animated Routes</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    body {
      margin: 0;
      padding: 0;
    }

    #map {
      position: absolute;
      top: 0;
      bottom: 0;
      width: 100%;
    }

    .controls-container {
      position: absolute;
      top: 16px;
      left: 16px;
      gap: 8px;
      z-index: 1;
    }

    .controls {
      display: flex;
    }

    .padded,
    button {
      display: inline-flex;
      align-items: center;
      border-radius: 8px;
      background-color: white;
      padding: 8px;
      border: 1px solid #ccc;
      font-size: 16px;
      margin-right: 4px;
    }

    button {
      cursor: pointer;
    }
  </style>
</head>

<body>
  <div class="controls-container">
    <div class="controls">
      <button id="play">Play</button>
      <button id="pause">Pause</button>
      <button id="faster">Faster</button>
      <button id="slower">Slower</button>
      <div id="playbackRate" class="padded">1.0x</div>
    </div>
    <div id="keyframeName" class="padded" style="display: none"></div>
  </div>
  <div id="map"></div>
  <script type="module">
    import * as maptilersdk from "https://cdn.maptiler.com/maptiler-sdk-js/v5.0.0/maptiler-sdk.min.mjs";
    maptilersdk.config.apiKey = "YOUR_MAPTILER_API_KEY";
    const map = new maptilersdk.Map({
      container: "map",
      style: maptilersdk.MapStyle.HYBRID,
      center: [-17.0123, 32.7579],
      zoom: 9.59,
      terrain: true,
      centerClampedToGround: false,
      hash: true,
    });

    function getElementsByIds(ids) {
      return ids.map((id) => document.getElementById(id));
    }

    const BORDER_COLOR = "#333333";
    const FILL_COLOR = "#FFD600"; // High-visibility Sun Yellow
    const INACTIVE_LINE_COLOR = [100, 116, 139, 1.0]; // Rocky Slate Blue
    const ACTIVE_LINE_COLOR = [255, 87, 34, 1.0]; // Vibrant Safety Orange

    map.on("load", async function () {
      const response = await fetch("/sdk-js/examples/animated-route/data/seixal-funchal.geojson");
      const pathGeojson = await response.json();
      const ROUTE_SOURCE_ID = "routes";

      map.addSource(ROUTE_SOURCE_ID, {
        type: "geojson",
        data: pathGeojson,
        lineMetrics: true, // this is needed for the animated route
      });

      map.addLayer({
        id: ROUTE_SOURCE_ID,
        type: "line",
        source: ROUTE_SOURCE_ID,
        layout: {
          "line-join": "round",
          "line-cap": "round",
          visibility: "visible",
        },
        paint: {
          "line-color": `rgba(${INACTIVE_LINE_COLOR.join(",")})`,
          "line-width": 2,
          "line-gap-width": 1,
        },
      });

      const animatedRouteLayer = new maptilersdk.AnimatedRouteLayer({
        source: {
          id: ROUTE_SOURCE_ID,
          layerID: ROUTE_SOURCE_ID,
        },
        duration: 150000,
        // delay: 1000,
        iterations: 1,
        pathStrokeAnimation: {
          activeColor: ACTIVE_LINE_COLOR,
          inactiveColor: INACTIVE_LINE_COLOR,
        },
        cameraAnimation: {
          follow: true,
          pathSmoothing: {
            resolution: 1000,
            epsilon: 100,
          },
        },
      });

      map.addLayer(animatedRouteLayer);

      animatedRouteLayer.addEventListener("playbackratechange", (e) => {
        const playbackRateElement = document.getElementById("playbackRate");
        if (!playbackRateElement) return;
        playbackRateElement.innerText = e.playbackRate.toFixed(1) + "x";
      });

      const [playButton, pauseButton, fasterButton, slowerButton] = getElementsByIds([
        "play",
        "pause",
        "faster",
        "slower",
        "time",
      ]);

      const prologueAnimation = new maptilersdk.MaptilerAnimation({
        keyframes: getPrologueKeyframes(),
        duration: 10000,
        iterations: 1,
      });

      const epilogueAnimation = new maptilersdk.MaptilerAnimation({
        keyframes: getEpilogueKeyframes(),
        duration: 10000,
        iterations: 1,
      });

      let activeAnimation = prologueAnimation;

      const { coordinates: pathCoordinates } = pathGeojson.features[0].geometry;

      const markerPathFeature = {
        type: "Feature",
        geometry: {
          type: "LineString",
          // we have to resample the path placing the points at approximately equal distances
          // to ensure that the marker movement is continuous and not jumpy
          coordinates: maptilersdk.resamplePath(pathCoordinates, 10),
        },
        properties: {},
      };

      const markerMovementKeyframes = maptilersdk.parseGeoJSONFeatureToKeyframes(
        markerPathFeature,
        {
          pathSmoothing: false,
        },
      );

      // now we create the marker movement animation
      const markerMovementAnimation = new maptilersdk.MaptilerAnimation({
        keyframes: markerMovementKeyframes,
        duration: 150000,
        iterations: 1,
      });

      // we're going to chain these animations together to create a loop
      prologueAnimation.addEventListener("animationend", () => {
        activeAnimation.pause();
        activeAnimation = animatedRouteLayer.animationInstance;
        prologueAnimation.reset();
        animatedRouteLayer.animationInstance?.reset();
        activeAnimation.play();
        markerMovementAnimation.play();
      });

      animatedRouteLayer.addEventListener("animationend", () => {
        activeAnimation.pause();
        markerMovementAnimation.pause();
        markerMovementAnimation.reset();
        activeAnimation = epilogueAnimation;
        epilogueAnimation.reset();
        epilogueAnimation.play();
      });

      epilogueAnimation.addEventListener("animationend", () => {
        activeAnimation.pause();
        activeAnimation = prologueAnimation;
        prologueAnimation.reset();
        prologueAnimation.play();
      });
      // update the map on every frame
      prologueAnimation.addEventListener("timeupdate", (e) => {
        const { lng, lat, zoom, bearing, pitch, elevation } = e.props;
        map.jumpTo({
          center: [lng, lat],
          zoom,
          bearing,
          pitch,
          elevation,
        });
      });

      // update the map on every frame
      epilogueAnimation.addEventListener("timeupdate", (e) => {
        const { lng, lat, zoom, bearing, pitch, elevation } = e.props;
        map.jumpTo({
          center: [lng, lat],
          zoom,
          bearing,
          pitch,
          elevation,
        });
      });

      const element = createMarkerElement();

      const hikerMarker = new maptilersdk.Marker({
        element,
        offset: [0, -20],
        subpixelPositioning: true,
      });

      hikerMarker.setLngLat(new maptilersdk.LngLat(pathCoordinates[0][0], pathCoordinates[0][1]));

      map.addMarker(hikerMarker);

      const poiMarkers = createPOIMarkers(map);

      markerMovementAnimation.addEventListener("timeupdate", (e) => {
        const { lng, lat } = e.props;

        hikerMarker.setLngLat(new maptilersdk.LngLat(lng, lat));

        poiMarkers.forEach((marker) => {
          const markerPosition = marker.getLngLat();
          const distance = markerPosition.distanceTo(new maptilersdk.LngLat(lng, lat));
          if (distance < 2000) {
            marker.setOpacity("1");
          } else {
            marker.setOpacity("0");
          }
        });
      });

      playButton?.addEventListener("click", () => {
        activeAnimation.play();
        if (activeAnimation === animatedRouteLayer.animationInstance) {
          markerMovementAnimation.play();
        }
      });

      pauseButton?.addEventListener("click", () => {
        markerMovementAnimation.pause();
        activeAnimation.pause();
      });

      fasterButton?.addEventListener("click", () => {
        if (!animatedRouteLayer.animationInstance) return;
        const currentSpeed = animatedRouteLayer.animationInstance.getPlaybackRate();
        animatedRouteLayer.animationInstance.setPlaybackRate(currentSpeed + 0.2);
        markerMovementAnimation.setPlaybackRate(currentSpeed + 0.2);
      });

      slowerButton?.addEventListener("click", () => {
        if (!animatedRouteLayer.animationInstance) return;
        const currentSpeed = animatedRouteLayer.animationInstance.getPlaybackRate();
        animatedRouteLayer.animationInstance.setPlaybackRate(currentSpeed - 0.2);
        markerMovementAnimation.setPlaybackRate(currentSpeed - 0.2);
      });
    });

    function getPrologueKeyframes() {
      return [
        {
          delta: 0,
          easing: "QuadraticInOut",
          props: {
            pitch: 0,
            bearing: 0,
            zoom: 9.59,
            lng: -16.908952,
            lat: 32.649586,
            elevation: 0,
          },
        },
        {
          delta: 1,
          props: {
            bearing: -156.49466366292853,
            zoom: 13.14256413193706,
            pitch: 58.769725012060896,
            lng: -17.107004,
            lat: 32.824355,
            elevation: 0,
          },
        },
      ];
    }

    function getEpilogueKeyframes() {
      return [
        {
          delta: 0,
          easing: "QuadraticInOut",
          props: {
            bearing: -35.240997486619506,
            zoom: 13.0753,
            pitch: 63.5,
            lng: -16.908952,
            lat: 32.649586,
            elevation: 1276,
          },
        },
        {
          delta: 1,
          props: {
            pitch: 0,
            bearing: 0,
            zoom: 8.59,
            lng: -16.908952,
            lat: 32.649586,
            elevation: 0,
          },
        },
      ];
    }

    function createMarkerElement() {
      const html = `
    <div style="width: 30px; height: 30px; border-radius: 50% 50% 50% 0%; border: 2px solid ${BORDER_COLOR}; background: ${FILL_COLOR}; color: ${BORDER_COLOR}; display: flex; justify-content: center; align-items: center; transform: rotateZ(-45deg);">
      <svg style="transform: rotateZ(45deg);" xmlns="http://www.w3.org/2000/svg" width="2em" height="2em" viewBox="0 0 100 100">
        <title xmlns="">hiker</title>
        <path fill="currentColor" fill-rule="evenodd" d="M46.43 7.5c4.055 0 7.337 3.379 7.337 7.434s-3.282 7.433-7.337 7.433s-7.434-3.379-7.434-7.433S42.376 7.5 46.43 7.5m.483 15.543c2.79-.087 4.947 1.649 6.082 3.476l7.723 12.84l13.516 5.696c3.861 1.64 2.027 6.757-2.317 5.599a5 5 0 0 0-.483-.29l-9.075 20.08s2.896 6.662 6.565 14.193c3.572 7.626-5.117 10.909-8.303 3.861l-3.185-7.144l-4.634 10.137l-1.931-.869l5.406-11.778l-9.075-19.79c-.386.096-.772 0-1.255 0c0 0-10.523 23.941-13.42 30.217c-2.799 6.275-11.101 2.51-8.302-3.67c2.8-6.178 16.123-36.202 16.123-36.202l-9.903.162c-1.5.013-1.859-.226-1.954-1.35c-.153-2.97-.415-9.958.272-13.197c.886-4.175 1.415-8.77 4.344-10.137s8.013 2.414 8.013 2.414c.772-2.51 3.186-4.248 5.793-4.248m5.985 15.06V49.69l8.303 18.15l8.302-18.247l-12.067-5.02c-.58-.29-1.062-.676-1.449-1.255z" color="currentColor"/>
    </div>
  `;
      const wrapper = document.createElement("div");
      wrapper.innerHTML = html.trim();
      return wrapper;
    }

    const routePoints = [
      {
        name: "Seixal",
        position: [-17.108631134033203, 32.821253855363125],
        img: "/routes/img/seixal.jpg",
      },
      {
        name: "Seixal Jungle",
        position: [-17.116012573242188, 32.815627602890586],
        img: "/routes/img/seixal-jungle.jpg",
      },
      {
        name: "Fanal Forest",
        position: [-17.14094638824463, 32.80906319137108],
        img: "/routes/img/fanal.jpg",
      },
      {
        name: "Cascata das 25 Fontes",
        position: [-17.125368118286133, 32.765660959792896],
        img: "/routes/img/25-fontes.jpg",
      },
      {
        name: "Cascata do Risco",
        position: [-17.125303745269775, 32.761420620845456],
        img: "/routes/img/risco.jpg",
      },
      {
        name: "Levada do Paul",
        position: [-17.12618350982666, 32.74768775443496],
        img: "/routes/img/serra-paul.jpg",
      },
      {
        name: "Pico Ruivo",
        position: [-16.942806243896484, 32.75869587094758],
        img: "/routes/img/serra-paul-2.jpg",
      },
      {
        name: "Pico do Areeiro",
        position: [-16.928086280822754, 32.73555920531017],
        img: "/routes/img/areeiro.jpg",
      },
      { name: "Funchal", position: [-16.908952, 32.649586], img: "/routes/img/coral.jpg" },
    ];

    function createPOIMarkerElement(name, img) {
      const id = name.replace(/ /g, "-").toLowerCase();
      const html = `
    <div id="marker-${id}" style="width: 2.5rem; transform: rotateZ(-45deg); height: 2.5rem; border-radius: 50% 50% 50% 0%; border: 2px solid ${BORDER_COLOR}; background: green; color: ${BORDER_COLOR}; display: flex; justify-content: center; align-items: center;">
      <div style="transform: rotateZ(45deg); border-radius: 50%; border: 0.5rem; width: 100%; height: 100%; background-image: url(${img}); background-size: contain; background-position: center; background-repeat: no-repeat;">
      </div>
    </div>
  `;
      const wrapper = document.createElement("div");
      wrapper.innerHTML = html.trim();
      wrapper.style.opacity = "0";
      return wrapper;
    }

    function createPOIMarkers(map) {
      return routePoints.map((point) => {
        const marker = new maptilersdk.Marker({
          element: createPOIMarkerElement(point.name, point.img),
          offset: [0, -32],
          opacity: "0",
          subpixelPositioning: true,
        });
        marker.setLngLat(new maptilersdk.LngLat(point.position[0], point.position[1]));
        map.addMarker(marker);
        return marker;
      });
    }
  </script>
</body>

</html>
```

## Related examples

### [Animate a point along a route](https://docs.maptiler.com/sdk-js/examples/animate-point-along-route/)

Examples

Smoothly animate a point along a route using Turf.

### [Customize camera animations](https://docs.maptiler.com/sdk-js/examples/camera-animation/)

Examples

Customize map camera animations using the AnimationOptions property.

### [Navigate the map with game-like controls](https://docs.maptiler.com/sdk-js/examples/game-controls/)

Examples

Navigate map using keyboard arrow keys with game controls.

### [Add live realtime data](https://docs.maptiler.com/sdk-js/examples/live-geojson/)

Examples

Use real-time GeoJSON data streams to move a symbol on your map.

## API reference

This example uses the following parts of the MapTiler SDK JS API:

-   [AnimatedRouteLayer](https://docs.maptiler.com/sdk-js/api/layers/#animatedroutelayer)
-   [MaptilerAnimation](https://docs.maptiler.com/sdk-js/api/maptiler-animation/)
