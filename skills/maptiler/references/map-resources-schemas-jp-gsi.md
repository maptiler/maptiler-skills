# Source: https://docs.maptiler.com/schema/jp-gsi/
<!-- Synced from maptiler-docs MCP (get_schema) -->

# JP GSI (`jp-gsi` — vector)

Tileset containing vector tiles of Japan provided by the Geospatial Information Authority of Japan.

## Tileset Metadata

- **Layer Count:** 24

## Layers

### `AdmArea`

Schema definition for Japan administrative area polygons.

- Geometry: `Polygon` · Zoom: `14-17` · Block: `AdmArea`

**Fields:**

- **`vt_code`**: Type: `number` Values: `1104`, `1103`, `1188`, `1199`

### `AdmBdry`

Schema definition for Japan administrative boundary lines.

- Geometry: `LineString` · Zoom: `4-17` · Block: `AdmBdry`

**Fields:**

- **`vt_code`**: Type: `number` Values: `1221`, `1212`, `1211`

### `Anno`

Layer containing Annotation (Anno).

- Geometry: `Point` · Zoom: `4-17` · Block: `Anno`

**Fields:**

- **`vt_code`**: Type: `number` Values: `110`, `8105`
- **`vt_text`**: Type: `string`
- **`vt_arrng`**: Type: `number` Values: `1`, `2`, `0`, `3`, `4`, `-2147483648`
- **`vt_arrngagl`**: Type: `number` Values: `-356`, `375`
- **`vt_dsppos`**: Type: `string` Values: `RC`, `CT`, `LC`, `CB`, `LT`, `RB`, `RT`, `CC`, `LB`
- **`vt_flag17`**: Type: `number` Values: `0`, `1`, `2`

### `BldA`

Layer containing Building (BldA).

- Geometry: `Polygon` · Zoom: `14-17` · Block: `BldA`

**Fields:**

- **`vt_code`**: Type: `number` Values: `3102`, `3101`, `3111`, `3112`, `3103`
- **`vt_lvorder`**: Type: `number` Values: `0`, `4`, `1`, `2`, `3`, `6`, `20`, `10`

### `Cntr`

Layer containing Contour Line (Cntr).

- Geometry: `LineString` · Zoom: `8-17` · Block: `Cntr`

**Fields:**

- **`vt_code`**: Type: `number` Values: `7351`, `7353`, `7352`
- **`vt_alti`**: Type: `number` Values: `-150`, `3770`

### `Cstline`

Layer containing Coastline (Cstline).

- Geometry: `LineString` · Zoom: `4-17` · Block: `Cstline`

**Fields:**

- **`vt_code`**: Type: `number` Values: `5101`, `5103`

### `Isbt`

Layer containing Depth Contour (Isbt).

- Geometry: `LineString` · Zoom: `11-17` · Block: `Isbt`

**Fields:**

- **`vt_code`**: Type: `number` Values: `7371`, `7372`, `7373`
- **`vt_depth`**: Type: `number` Values: `0`, `420`

### `PwrTrnsmL`

Layer containing Power Transmission Line (PwrTrnsmL).

- Geometry: `LineString` · Zoom: `14-16` · Block: `PwrTrnsmL`

**Fields:**

- **`vt_code`**: Type: `number` Values: `8202`

### `RailCL`

Layer containing Railway Centerline (RailCL).

- Geometry: `LineString` · Zoom: `4-16` · Block: `RailCL`

**Fields:**

- **`vt_code`**: Type: `number` Values: `8201`
- **`vt_railstate`**: Type: `string` Values: `通常部`, `トンネル `, `トンネル`, `橋・高架`, `雪覆い`, `地下`, `運休中`
- **`vt_rtcode`**: Type: `string` Values: `新幹線`, `主要鉄道`, `JR`, `JR以外`, `索道`, `路面`, `地下鉄`, `特殊鉄道`, `側線`
- **`vt_sngldbl`**: Type: `string` Values: `複線以上`, `単線`, `側線`, `駅部分`, `非表示`
- **`vt_lvorder`**: Type: `number` Values: `1`, `2`, `0`, `3`, `5`, `4`, `6`
- **`vt_flag17`**: Type: `number` Values: `0`, `1`

### `RailTrCL`

Layer containing Track Centerline (RailTrCL).

- Geometry: `LineString` · Zoom: `14-17` · Block: `RailTrCL`

**Fields:**

- **`vt_code`**: Type: `number` Values: `2821`, `2811`, `2812`, `2813`, `2814`, `2801`, `2802`, `2804`, `2803`, `2841`, `2843`, `2842`, `2822`, `2831`, `2832`, `2833`, `2834`, `2806`, `2824`, `2823`, `2836`, `2844`
- **`vt_drworder`**: Type: `number` Values: `0`, `1`, `2`

### `RdCL`

Layer containing Road Centerline (RdCL).

- Geometry: `LineString` · Zoom: `4-17` · Block: `RdCL`

**Fields:**

- **`vt_code`**: Type: `number` Values: `2701`, `2704`, `2703`, `2711`, `2721`, `2713`, `2731`, `2723`, `2714`, `2724`, `2702`, `2712`, `2722`, `2732`
- **`vt_rdctg`**: Type: `string` Values: `高速自動車国道等`, `主要道路`, `国道`, `不明`, `都道府県道`, `市区町村道等`, `その他`
- **`vt_drworder`**: Type: `number` Values: `4`, `2`, `3`, `44`, `49`, `48`, `40`, `24`, `47`, `29`, `28`, `26`, `46`, `27`, `43`, `23`, `54`, `45`, `55`, `41`, `25`, `51`, `21`, `42`, `50`, `53`, `22`, `52`, `20`, `34` *(+4 more)*
- **`vt_tollsect`**: Type: `string` Values: `不明`, `無料`, `有料`, `暫定無料`
- **`vt_motorway`**: Type: `number` Values: `9`, `0`, `1`
- **`vt_lvorder`**: Type: `number` Values: `0`, `1`, `2`, `3`, `4`
- **`vt_rnkwidth`**: Type: `string` Values: `3m未満`, `5.5m-13m未満`, `3m-5.5m未満`, `13m-19.5m未満`, `19.5m以上`, `不明`
- **`vt_width`**: Type: `number` Values: `131`, `7992`
- **`vt_flag17`**: Type: `number` Values: `0`, `1`

### `RdCompt`

Layer containing Road Configuration Line (RdCompt).

- Geometry: `LineString` · Zoom: `17-17` · Block: `RdCompt`

**Fields:**

- **`vt_code`**: Type: `number` Values: `2401`, `2411`

### `RdEdg`

Layer containing Road Edge (RdEdg).

- Geometry: `LineString` · Zoom: `17-17` · Block: `RdEdg`

**Fields:**

- **`vt_code`**: Type: `number` Values: `2201`, `2221`, `2223`, `2203`, `2204`, `2224`
- **`vt_drworder`**: Type: `number` Values: `0`, `1`, `2`, `3`, `4`, `5`

### `RvrCL`

Layer containing River Centerline (RvrCL).

- Geometry: `LineString` · Zoom: `8-17` · Block: `RvrCL`

**Fields:**

- **`vt_code`**: Type: `number` Values: `5301`, `5322`, `5302`, `5321`, `5331`

### `SpcfArea`

Layer containing Specific Area Boundary (SpcfArea).

- Geometry: `LineString` · Zoom: `11-17` · Block: `SpcfArea`

**Fields:**

- **`vt_code`**: Type: `number` Values: `6101`

### `StrctArea`

Layer containing Structure Area (StrctArea).

- Geometry: `Polygon` · Zoom: `14-17` · Block: `StrctArea`

**Fields:**

- **`vt_code`**: Type: `number` Values: `4302`, `4301`

### `StrctLine`

Layer containing Structure Line (StrctLine).

- Geometry: `LineString` · Zoom: `14-17` · Block: `StrctLine`

**Fields:**

- **`vt_code`**: Type: `number` Values: `4202`, `4201`

### `TpgphArea`

Japan GSI Topographic Notation Area layer schema documentation.

- Geometry: `Polygon` · Zoom: `8-17` · Block: `TpgphArea`

**Fields:**

- **`vt_code`**: Type: `number` Values: `7401`, `7403`, `7402`
- **`vt_flag17`**: Type: `number` Values: `1`, `0`

### `TpgphLine`

Japan GSI Topographic Notation Line layer schema documentation.

- Geometry: `LineString` · Zoom: `14-17` · Block: `TpgphLine`

**Fields:**

- **`vt_code`**: Type: `number` Values: `7532`, `7531`, `7509`, `7501`, `7502`, `7511`, `7521`, `7551`, `7512`, `7541`, `7572`, `7571`, `7561`

### `WA`

Japan GSI Water Area layer schema documentation.

- Geometry: `Polygon` · Zoom: `4-17` · Block: `WA`

**Fields:**

- **`vt_code`**: Type: `number` Values: `5242`, `5101`, `5231`, `5190`, `5201`, `5203`, `5202`, `5103`, `5102`, `5100`, `5200`

### `WL`

Japan GSI Waterline layer schema documentation.

- Geometry: `LineString` · Zoom: `16-17` · Block: `WL`

**Fields:**

- **`vt_code`**: Type: `number` Values: `5201`, `5203`, `5231`, `5233`

### `WRltLine`

Japan GSI Water Notation Line layer schema documentation.

- Geometry: `LineString` · Zoom: `4-17` · Block: `WRltLine`

**Fields:**

- **`vt_code`**: Type: `number` Values: `5902`, `5901`, `5911`
- **`vt_angle`**: Type: `number` Values: `0`, `360`

### `WStrA`

Japan GSI Water Structure Area layer schema documentation.

- Geometry: `Polygon` · Zoom: `8-17` · Block: `WStrA`

**Fields:**

- **`vt_code`**: Type: `number` Values: `5411`, `5401`

### `WStrL`

Japan GSI Water Structure Line layer schema documentation.

- Geometry: `LineString` · Zoom: `14-17` · Block: `WStrL`

**Fields:**

- **`vt_code`**: Type: `number` Values: `5515`, `5521`, `5501`, `5532`, `5511`, `5514`
- **`vt_flag17`**: Type: `number` Values: `1`, `0`, `2`
