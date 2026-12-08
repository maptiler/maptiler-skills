# Recipe: Weather Wind & Forecast Time Scrubber (`@maptiler/weather`)

> Render an animated 60 FPS global wind velocity layer using `@maptiler/weather` (`v4.0.1`) on top of `MapStyle.BACKDROP` with an interactive forecast play/pause toggle and time scrubber.

---

## Standalone HTML + UMD Bundle

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MapTiler Weather JS — Wind Animation</title>
  <link href="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.0/maptiler-sdk.css" rel="stylesheet" />
  <style>
    html, body { margin: 0; padding: 0; width: 100%; height: 100%; font-family: system-ui, sans-serif; }
    #map { position: relative; width: 100%; height: 100vh; }
    .weather-hud {
      position: absolute; bottom: 20px; left: 50%; transform: translateX(-50%); z-index: 10;
      display: flex; align-items: center; gap: 12px; min-width: 340px;
      background: rgba(15, 23, 42, 0.92); color: #f8fafc; padding: 10px 14px; border-radius: 8px;
      font-size: 13px;
    }
    .weather-hud button {
      background: #0084FF; color: #fff; border: none; border-radius: 6px; padding: 6px 12px; cursor: pointer;
    }
    .weather-hud input[type="range"] { flex: 1; }
  </style>
</head>
<body>
  <div id="map"></div>
  <div class="weather-hud">
    <button id="play-pause-btn">Play</button>
    <input id="time-slider" type="range" min="0" max="100" value="0" />
    <span id="time-label">Loading...</span>
  </div>

  <script src="https://cdn.maptiler.com/maptiler-sdk-js/v4.2.0/maptiler-sdk.umd.min.js"></script>
  <script src="https://cdn.maptiler.com/maptiler-weather/v4.0.1/maptiler-weather.umd.min.js"></script>
  <script>
    maptilersdk.config.apiKey = 'YOUR_MAPTILER_API_KEY';

    const map = new maptilersdk.Map({
      container: 'map',
      style: maptilersdk.MapStyle.BACKDROP,
      center: [0, 40],
      zoom: 2,
      projection: 'globe',
      projectionControl: 'top-right',
    });

    const windLayer = new maptilerweather.WindLayer();
    const slider = document.getElementById('time-slider');
    const timeLabel = document.getElementById('time-label');
    const playBtn = document.getElementById('play-pause-btn');
    let playing = false;

    const refreshTime = () => {
      const date = windLayer.getAnimationTimeDate();
      timeLabel.textContent = date.toUTCString().slice(0, 22);
      slider.value = +date;
    };

    map.on('load', () => {
      map.setPaintProperty('Water', 'fill-color', 'rgba(0, 0, 0, 0.4)');
      map.addLayer(windLayer, 'Water');
    });

    windLayer.on('sourceReady', () => {
      slider.min = +windLayer.getAnimationStartDate();
      slider.max = +windLayer.getAnimationEndDate();
      refreshTime();
    });

    windLayer.on('tick', refreshTime);
    windLayer.on('animationTimeSet', refreshTime);

    slider.addEventListener('input', (e) => {
      windLayer.setAnimationTime(Math.floor(Number(e.target.value) / 1000));
    });

    playBtn.addEventListener('click', () => {
      playing = !playing;
      windLayer.animateByFactor(playing ? 3600 : 0);
      playBtn.textContent = playing ? 'Pause' : 'Play';
    });
  </script>
</body>
</html>
```
