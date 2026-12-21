# Olliwat Snag bag icon

Original artwork for Gondara's sausage item. This is the bag icon only; it does not register an item, consume it or change Olliwat's form rules.

- `snag.png`: 24 × 24 indexed PNG, 8 visible colours, transparent index 0.
- `snag-preview.png`: native-size and 4× comparison on a light bag background.
- `draw_snag.py`: editable drawing source (Pillow).

[Target icon loader](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/src/item_icon.c) loads nine 4bpp tiles (288 bytes) before padding to a 32 × 32 hardware canvas. Checked against stock Heart & Soul item PNGs. The native Heart & Soul `gbagfx` produced a 288-byte tile set and 32-byte GBA palette, and both survived compression and decompression byte-for-byte. Not tested in a ROM.
