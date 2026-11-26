# Weather resource rules

Reviewed against Weather Master v4.29 and StyleSource V9.32. Apply the active versions and current user instructions. This resource guide prepares images; keep forecast facts, script rules and QA in the active Weather sources.

| Role | Style and map references | Brand |
|---|---|---|
| Cover, Thumbnail, First Frame | `ImageCTRHot.png` for visual style. Map required when the verified geometry is accessible. Use REGION for regional basemap, PROVINCE for province geometry, BOTH when the design requires both. | `SanhaTham_Logo_Transparent.png` |
| Regional | Select actual map mode according to the boundaries and labels needed. Use CTR style only if the active brief calls for it. | `SanhaTham_Logo_Watermark.png` |
| Summary, Onepage, Information | Map only when the selected layout and active rules require it. CTR style only when applicable. | `SanhaTham_Logo_Watermark.png` |

Use one original brand file per image. Respect an explicit NO LOGO or NO WATERMARK. Do not replace a disabled or missing asset with the other logo, generated text or a drawn likeness. If a required logo cannot be supplied to the generator in the same context, use `STOP_IMAGE_GENERATION`. If required map geometry is inaccessible, record `MISSING_REFERENCE` and do not represent the map prompt as ready or draw guessed boundaries. Follow role-specific exceptions in the active Master.

Use the CTR image for layout, typography, contrast and visual hierarchy. Use the map files for shape, orientation, geographic placement and supported boundaries. Keep north up and the same scale on both axes. The regional map may not separate all forecast zones; avoid inventing boundaries, or use verified anchors and callouts. In particular, `e` denotes ภาคตะวันออก and `se` denotes ภาคใต้ฝั่งตะวันออก (อ่าวไทย).

For 9:16 and 16:9 covers with maps, write concrete `MAP_WEATHER_ASSIGNMENT` and `MAP_ICON_ASSIGNMENT` per affected region and forecast period. Assign area and icon colors by the verified weather: blue for cool, gold for heat, cyan for rain, amber for heavy rain and red for verified very heavy rain or a supported warning according to StyleSource. Keep “บางแห่ง” attached and use a scoped highlight or callout. Use neutral gray for information not shown. Place a visible icon on the region or beside its label with a leader line. An icon placed only in the timeline does not meet the map requirement.

Use a pinned local Git revision when available. For connector or raw access, use the same commit for the set and preserve its provenance. When using uploaded Project Sources with no known commit, record the attachment names and mark the revision unknown. Distinguish `METADATA_ONLY`, `PIXELS_INSPECTED`, and `UNAVAILABLE`. Independently record generator delivery as `NOT_SENT`, `SENT` if the tool accepted actual references, or `UNCONFIRMED` if only a URL/name was supplied. Record observations rather than assuming the render passed.
