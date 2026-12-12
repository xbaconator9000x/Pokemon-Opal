# Goldeon follower: fixed-axis two-arc ring

This is the indexed export of the approved 3D motion, not the earlier tilted
hoop or glint demo. The two rigid segments cover 22–160° and 202–320° in a
single plane perpendicular to the outgoing tail axis. They advance 45° per
phase; the plane, projected oval and centre do not precess. The foreground
portion crosses over the fixed tail; the rear portion is occluded by it.
West and mirrored east are the clearest; actual front/rear at 1× are smaller
and lose some arc length naturally behind the tail. The 3D reference has more
subpixel information than these GBA sprites.

## Assets

- `Goldeon-Fixed-Axis-Atlas.png`: indexed 256×192, six gait rows (South A/B,
  North A/B, West A/B) and eight phases across, each exactly 32×32.
- `Goldeon-Fixed-Axis-Phases.4bpp`: equivalent 6×8×512 bytes in GBA tile order;
  matches the Heart & Soul `gbagfx -mwidth 4 -mheight 4` output byte-for-byte.
- Standalone `*-Fixed[0-7].png` cells and unchanged approved RGB555 palette.
- `art.py` and `approved/` allow complete regeneration with Python 3 and Pillow.
- `Goldeon-Fixed-Art-QA.json` gives the per-direction fixed projective basis,
  affected windows, approved source fingerprints and geometry-mask counts.
- `Goldeon-Fixed-Axis-Native-Proof.json`: exact-route emulator validation.

## Integration

The stock six-frame follower table is not replaced by this 48-cell atlas.
Select the normal direction/gait index as usual, then combine it with a
separately-clocked phase: `frame = gait * 8 + phase`. Keep native east mirroring
and apply the transform to Goldeon only. The private native test queued one
512-byte VBlank copy into the existing reserved compressed-follower tile prefix,
used it for this frame’s OAM, and immediately restored the sprite’s original
logical tile selection. No new sprite, palette or VRAM allocation was needed.
A production port must gate on Goldeon’s own species/follower identity, use
normal source symbols, and test on its target build. No donor overrides or
ROM, saves, or address-specific hook code are supplied with these assets.

## QA

Compared against the 40-frame approved reference at 1× and in an enlarged
nearest-neighbour QA view (eight chosen source phases, 5 source frames apart).
All 48 4bpp frames preserve the exact approved palette and changes stay only
inside the small author-defined ring/tail-occlusion mask. The private Violet
run verified all eight VRAM phases in all four directions, including the stock
east mirror, with ongoing rotation after the player stops. The 796-frame run
and unmodified-ring control matched map/facing/stock gait; 339 of 398 sampled
LCD frames differed only in the ring (maximum 31 pixels). The zoom and full
walk GIF render only actual captured LCD frames.
