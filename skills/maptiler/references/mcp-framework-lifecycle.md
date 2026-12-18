<!-- Source URI: maptiler://skills/framework-lifecycle -->
<!-- Synced from maptiler-docs MCP (resource) -->

# MapTiler Framework Lifecycle & SPA Rules

Authoritative guidelines for integrating MapTiler SDK JS in modern Single Page Application (SPA) frameworks: React, Next.js, Vue, Svelte, and Angular. Sourced from the official MapTiler agent skill repository.

---

## Universal Lifecycle Rules

1. **Mandatory WebGL Teardown**:
   Every map instance created inside a component mount hook MUST be destroyed when the component unmounts using `map.remove()`, and its reference set to `null`. Failing to call `map.remove()` leads to WebGL memory leaks and eventually triggers the browser error `"Too many active WebGL contexts"`.

2. **Creation Runs Exactly Once**:
   Never include reactive state (props, variables, query params) in the initialization hook's dependency array. Re-running the creation hook destroys the canvas, loses camera state (center, zoom, pitch), and causes visible canvas flashing.

3. **Dynamic Updates via Isolated Hooks / Methods**:
   When reactive state changes (e.g. style toggling, centering, filtering), call SDK mutator methods (`map.setStyle()`, `map.flyTo()`, `map.setPaintProperty()`) in a separate, dedicated effect or watcher.

4. **Container CSS Dimensions**:
   The container element must have explicit non-zero dimensions (`width: 100%`, `height: 100vh` or fixed `height: 500px`) and `position: relative` or `position: absolute`.

---

## React & Next.js

### Standard React Component (`Map.jsx`)

```jsx
import { useEffect, useRef } from 'react';
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

maptilersdk.config.apiKey = import.meta.env.VITE_MAPTILER_API_KEY;

export default function MapComponent() {
  const mapContainer = useRef(null);
  const map = useRef(null);

  useEffect(() => {
    // 1. Strict-Mode double-mount guard
    if (map.current) return;

    // 2. Initialize map instance
    map.current = new maptilersdk.Map({
      container: mapContainer.current,
      style: maptilersdk.MapStyle.STREETS,
      center: [14.4178, 50.1167], // [lng, lat]
      zoom: 12,
    });

    // 3. Mandatory cleanup on unmount
    return () => {
      map.current?.remove();
      map.current = null;
    };
  }, []); // Strictly empty dependency array

  return (
    <div style={{ width: '100%', height: '100vh', position: 'relative' }}>
      <div ref={mapContainer} style={{ width: '100%', height: '100%' }} />
    </div>
  );
}
```

### Stale Closures in Event Listeners
When a map event listener (e.g. `click`, `draw.create`) needs to read current React state without re-creating the map, mirror the state in a `useRef`:
```jsx
const [activeTool, setActiveTool] = useState('select');
const activeToolRef = useRef(activeTool);
activeToolRef.current = activeTool;

useEffect(() => {
  if (map.current) return;
  map.current = new maptilersdk.Map({ ... });

  map.current.on('click', () => {
    // Read from ref, never from state directly
    console.log('Current tool:', activeToolRef.current);
  });
}, []);
```

### Next.js App Router Conventions
- Add `"use client";` at the top of the map component file.
- Use the environment variable `NEXT_PUBLIC_MAPTILER_API_KEY`.
- For Server-Side Rendered (SSR) pages, dynamically import the map component with SSR disabled:
  ```jsx
  import dynamic from 'next/dynamic';
  const Map = dynamic(() => import('@/components/Map'), { ssr: false });
  ```

---

## Vue 3 (Composition API)

```vue
<template>
  <div class="map-wrap">
    <div ref="mapContainer" class="map"></div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref } from 'vue';
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

maptilersdk.config.apiKey = import.meta.env.VITE_MAPTILER_API_KEY;

const mapContainer = ref(null);
let map = null;

onMounted(() => {
  map = new maptilersdk.Map({
    container: mapContainer.value,
    style: maptilersdk.MapStyle.STREETS,
    center: [14.4178, 50.1167],
    zoom: 12,
  });
});

onUnmounted(() => {
  if (map) {
    map.remove();
    map = null;
  }
});
</script>

<style scoped>
.map-wrap {
  position: relative;
  width: 100%;
  height: 100vh;
}
.map {
  width: 100%;
  height: 100%;
}
</style>
```

---

## Svelte 4 / Svelte 5

```svelte
<script>
  import { onMount, onDestroy } from 'svelte';
  import * as maptilersdk from '@maptiler/sdk';
  import '@maptiler/sdk/dist/maptiler-sdk.css';

  maptilersdk.config.apiKey = import.meta.env.VITE_MAPTILER_API_KEY;

  let mapContainer;
  let map;

  onMount(() => {
    map = new maptilersdk.Map({
      container: mapContainer,
      style: maptilersdk.MapStyle.STREETS,
      center: [14.4178, 50.1167],
      zoom: 12,
    });
  });

  onDestroy(() => {
    if (map) {
      map.remove();
      map = null;
    }
  });
</script>

<div bind:this={mapContainer} class="map"></div>

<style>
  .map {
    position: absolute;
    width: 100%;
    height: 100vh;
  }
</style>
```

---

## Angular

```typescript
import { Component, OnInit, ViewChild, ElementRef, AfterViewInit, OnDestroy } from '@angular/core';
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

@Component({
  selector: 'app-map',
  template: '<div #mapContainer class="map-wrap"></div>',
  styles: ['.map-wrap { width: 100%; height: 100vh; position: relative; }']
})
export class MapComponent implements OnInit, AfterViewInit, OnDestroy {
  @ViewChild('mapContainer') mapContainer!: ElementRef<HTMLElement>;
  map?: maptilersdk.Map;

  ngOnInit(): void {
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';
  }

  ngAfterViewInit(): void {
    this.map = new maptilersdk.Map({
      container: this.mapContainer.nativeElement,
      style: maptilersdk.MapStyle.STREETS,
      center: [14.4178, 50.1167],
      zoom: 12,
    });
  }

  ngOnDestroy(): void {
    this.map?.remove();
  }
}
```
