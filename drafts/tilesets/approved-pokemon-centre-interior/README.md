# Approved Gondara Pokémon Centre interior

Heart & Soul Violet City interior geometry with the approved burgundy,
ice-blue and off-white palette. The stock floor Poké Ball is retained; only
its centre gains the smaller white cross (12 × 11-pixel extent, no notch).

- `floor-cross-16x16.png`: indexed 16 × 16 floor metatile at room cell (7,6).
- `floor-cross.4bpp`: four GBA-native 8 × 8 quadrants in NW, NE, SW, SE
  order, low nibble for the first pixel. Fully opaque floor.
- `floor-bank12.gbapal`: 16 little-endian RGB555 colours, 32 bytes.
- `tile-patch.json`: stock map fingerprint, source metatile words and exact
  old/new palette entries. Recolour the cloned tilesets for this interior,
  not the global stock palettes. When wiring into the game, clone the source
  cell and retain its walkability, elevation and behaviour; don't replace
  the shared map metatile or alter other rooms.
- `preview.png`: the approved room concept with façade palette reference.

The indexed PNG and 4bpp metatile were verified to decode to identical
pixels. Backup only: no map or ROM modifications and no emulator test.
