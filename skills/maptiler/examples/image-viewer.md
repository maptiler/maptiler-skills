# Recipe: Non-Georeferenced Images (`maptilersdk.ImageViewer` + Images API)

> Display floor plans, campus layouts, artwork or scans uploaded to MapTiler Cloud as zoomable tiles with pan/zoom, without a map, projection or coordinates. Pass the image's `imageUUID` (its ID in MapTiler Cloud). Use a regular `Map` instead when the image is georeferenced.

---

## Standalone HTML + Native ESM

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler SDK JS — ImageViewer</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; background: #0b1118; }
    .status { position: absolute; top: 14px; left: 14px; z-index: 10; background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 8px 12px; border-radius: 8px; font-size: 13px; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="status" id="status">Loading image…</div>
  <script type="module">
    import * as maptilersdk from 'https://cdn.maptiler.com/maptiler-sdk-js/v5.1.0/maptiler-sdk.min.mjs';

    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const status = document.getElementById('status');
    try {
      const imageViewer = new maptilersdk.ImageViewer({
        container: 'map',
        imageUUID: 'YOUR_MAPTILER_IMAGE_ID', // ID of the image in MapTiler Cloud (Images API)
        // Also: center [x, y] in image pixels, zoom, minZoom, maxZoom, bearing, fitToBoundsControl, navigationControl;
        // SDK 5.1+: cutline (crop polygon in image pixels), outsideCutlineStyle
      });

      imageViewer.on('imageviewerready', () => { status.textContent = 'Image ready'; });
      imageViewer.on('imagevieweriniterror', (e) => { status.textContent = `Image failed to load: ${e.error?.message ?? 'check imageUUID / API key'}`; });
    } catch (err) {
      status.textContent = `ImageViewer error: ${err.message}`;
    }
  </script>
</body>
</html>
```

- Pixel-space markers: `ImageViewerMarker` (see the docs example `examples-sdk-js-image-viewer-marker.md`).
- `imagevieweriniterror` carries `{ error }`; ready/error listeners receive the `ImageViewerEvent` itself (SDK v5).
- Prepare images: Cloud upload, or tile large images first (see the raster tiling guides). See [../references/sdk-js-image-viewer.md](../references/sdk-js-image-viewer.md) and [../references/cloud-api-images.md](../references/cloud-api-images.md).
