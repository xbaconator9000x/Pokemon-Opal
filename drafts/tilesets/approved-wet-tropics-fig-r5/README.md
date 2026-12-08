# Approved Opal wet-tropics fig (R5)

Archival source for the signed-off wet-tropics fig: two low crown shapes, deeper leaf shade, a rounded cast shadow with exact stock grass outside it, and a small contact shadow under the flared roots. This commit contains no game merge, stock tileset bank, ROM, save state or reference photos.

`fig.py` and `hns_io.py` regenerate the approved 51 metatiles and 104 added 8×8 patterns against Heart & Soul at `751823abaf677020bcd72c45fe3e7cb2b8a576e4`. Palette slot 10 is one previously unused bank in the Ilex review scene. The root pass retained the approved RGB555 palette. Only the two central foot pieces changed from R4.

With Python, NumPy and Pillow, run:

```sh
export HNS_SOURCE=/absolute/path/to/pinned/Heart-and-Soul
python fig.py
/path/to/gbagfx native/secondary.png native/secondary.4bpp
/path/to/gbagfx native/10.pal native/10.gbapal
sha256sum -c native-sha256.txt
python verify_r2.py
```

The exporter reproduced all seven native outputs byte for byte. The saved mGBA coordinate traces for both the repeat row and forest corner match stock, with the original collision and behaviours. Evidence is from a disposable Ilex layout; production integration still requires an isolated secondary bank, destination palette/border audit, and a check of adjacent transitions.

The separate stock crown-cap variant `0x284` can still leave a lime seam when it appears over a fig. Handle that placement specifically before promotion rather than changing every stock cap. This archive preserves the approved root-shadow revision as reviewed.
