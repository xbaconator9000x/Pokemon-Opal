# Goldeon fixed-axis ring v2: lowered one native pixel

Derived from Opal draft commit 6fa239005c071c93d03a1f318c27b0fd26041fd0
(v1 atlas blob 0e95cffb56365dc9fe3f59c0f3feec1f9f1e4592). Still the approved
physical two-arc spin in a fixed plane. Every view's ring center was lowered
by one 32×32 native pixel without moving X or changing the plane, curvature,
arc lengths, rotation rate, palette or stock gait. East is mirrored as before.
South foreground ear pixels retain their occlusion priority. Every one of the
48 phase cells leaves the same underlying tail pixel visible through the aperture
for its view/gait; no ring fill paints that witness pixel at any angle.

## Assets

- `Goldeon-Fixed-Axis-Lowered-Atlas.png`: indexed 256×192, six gait rows
  (South A/B, North A/B, West A/B), eight 32×32 phased cells per row.
- `Goldeon-Fixed-Axis-Lowered-Phases.4bpp`: binary 6×8×512 bytes in GBA tile
  order; exact byte-for-byte match with Heart & Soul `gbagfx -mwidth 4 -mheight 4`.
- `Goldeon-Approved-Follower.gbapal`: unchanged 16-entry RGB555 palette,
  with transparent index zero. Standalone `*-Fixed[0-7].png` cells.
- `art.py` and `approved/` regenerate all images/tiles from the approved frame art.
- The art QC, eight-phase native proof, and exact v1 comparison are in JSON.

## Directional native review

Actual mGBA Violet LCD clips: north, south, and west each show one complete
physical turn in the raw phase order while Goldeon stands on the same tile.
Clips use a fixed crop and integer scaling only. Front-facing and rear-facing
are naturally subtler than profile due to opaque-tail occlusion. Across 398
sampled LCDs on the same 796-frame route, position/facing/stock gait stayed
the same as committed-spin and unanimated-ring controls; all eight VRAM
phases were present in every facing. The v1-v2 LCD difference is limited
to the ring's own small pixel area.

## Integration

Select the stock direction/gait and combine it with the independent 8-phase
cycle: `frame = gait * 8 + phase`. Do not replace the six-frame gait table.
The separately gated private fixture confirms frame selection/copy using the
existing compressed-source tile prefix. An engine port should be gated to
Goldeon with normal engine symbols and rerun the target QA. No donor override,
private ROM, save, or fixture hook is present in this source export.
