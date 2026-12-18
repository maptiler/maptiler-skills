# Recipe: React / Next.js Map Component (`@maptiler/sdk`)

> Production React / Next.js map component enforcing the 4 critical framework rules: single initialization under React Strict Mode, `useRef` non-reactive container, `stateRef` closure mirror, isolated style update hook, and WebGL `map.remove()` cleanup on unmount.

---

## `MapComponent.tsx`

```tsx
'use client'; // Keep for Next.js App Router; omit in Vite/CRA

import { useEffect, useRef } from 'react';
// SDK v5 loads the MapLibre worker from cdn.maptiler.com by default. For strict CSP / offline builds,
// bundle it instead — Vite: import '@maptiler/sdk/vite-worker'; Next.js: import '@maptiler/sdk/next-worker'
// here + wrap next.config.mjs with withMaptilerWorker from '@maptiler/sdk/next'.
import * as maptilersdk from '@maptiler/sdk';
import '@maptiler/sdk/dist/maptiler-sdk.css';

// Vite: import.meta.env.VITE_MAPTILER_API_KEY | Next.js: process.env.NEXT_PUBLIC_MAPTILER_API_KEY
maptilersdk.config.apiKey = import.meta.env.VITE_MAPTILER_API_KEY ?? 'YOUR_MAPTILER_API_KEY';

interface MapProps {
  center?: [number, number]; // [lng, lat]
  zoom?: number;
  darkMode?: boolean;
  onSelectPoint?: (lngLat: [number, number]) => void;
}

export default function MapComponent({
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
