# Recipe: React / Next.js Map Component (`@maptiler/sdk`)

> Production React / Next.js map component enforcing the critical framework rules: single initialization under React Strict Mode, `useRef` non-reactive container, `stateRef` closure mirror, isolated style update hook, and WebGL `map.remove()` cleanup on unmount.

---

## `MapComponent.tsx`

```tsx
'use client'; // Required for the Next.js App Router; harmless in Vite

import { useEffect, useRef } from 'react';
// SDK v5 loads the MapLibre worker from cdn.maptiler.com by default. For strict CSP / offline builds,
// bundle it instead — Vite: import '@maptiler/sdk/vite-worker'; Next.js: import '@maptiler/sdk/next-worker'
// here + wrap next.config.mjs with withMaptilerWorker from '@maptiler/sdk/next'.
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

interface MapProps {
  apiKey: string; // passed in, so the same file builds in Vite and in Next.js (see Usage)
  center?: [number, number]; // [lng, lat]
  zoom?: number;
  darkMode?: boolean;
  onSelectPoint?: (lngLat: [number, number]) => void;
}

export default function MapComponent({
  apiKey,
  center = [14.4178, 50.1167],
  zoom = 12,
  darkMode = false,
  onSelectPoint,
}: MapProps) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const mapRef = useRef<maptilersdk.Map | null>(null);

  // Mirror callback/state props in a ref to prevent stale closures without re-initializing WebGL
  const onSelectRef = useRef(onSelectPoint);
  onSelectRef.current = onSelectPoint;

  // 1. Initialize once (empty dependency array + Strict-Mode ref guard)
  useEffect(() => {
    if (mapRef.current || !containerRef.current) return;
    maptilersdk.config.apiKey = apiKey;

    const map = new maptilersdk.Map({
      container: containerRef.current,
      style: darkMode ? maptilersdk.MapStyle.STREETS.DARK : maptilersdk.MapStyle.STREETS,
      center,
      zoom,
      navigationControl: 'top-right',
    });

    map.on('click', (e) => {
      onSelectRef.current?.([e.lngLat.lng, e.lngLat.lat]);
    });

    mapRef.current = map;

    return () => {
      mapRef.current?.remove();
      mapRef.current = null;
    };
  }, []);

  // 2. Dynamic style updates without destroying the map instance
  useEffect(() => {
    if (!mapRef.current) return;
    mapRef.current.setStyle(
      darkMode ? maptilersdk.MapStyle.STREETS.DARK : maptilersdk.MapStyle.STREETS
    );
  }, [darkMode]);

  return <div ref={containerRef} style={{ width: '100%', height: '100vh' }} />;
}
```

## Usage

```tsx
// Next.js App Router — app/page.tsx (key in .env.local as NEXT_PUBLIC_MAPTILER_API_KEY)
import MapComponent from './MapComponent';

export default function Page() {
  return <MapComponent apiKey={process.env.NEXT_PUBLIC_MAPTILER_API_KEY ?? 'YOUR_MAPTILER_API_KEY'} />;
}
```

```tsx
// Vite — src/App.tsx (key in .env as VITE_MAPTILER_API_KEY)
import MapComponent from './MapComponent';

export default function App() {
  return <MapComponent apiKey={import.meta.env.VITE_MAPTILER_API_KEY ?? 'YOUR_MAPTILER_API_KEY'} />;
}
```

- In Next.js import the component directly. `dynamic(…, { ssr: false })` in a page fails the build: it is only allowed inside a Client Component.
- To add layers from a prop or a data fetch, use `await mapRef.current.onReadyAsync()` first.
