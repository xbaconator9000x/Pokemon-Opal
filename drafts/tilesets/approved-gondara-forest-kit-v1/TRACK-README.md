# Pokémon Opal: worn leaf-litter track pilot
A compacted earth tread with small leaf deposits along the verge. Separate from the proposed raised timber boardwalk. Drawn beside the approved R5 figs on a disposable Ilex map. No creek, terrain, rocks or new foliage was added. No production or repository changes.

The paint mask uses all 47 cardinal/diagonal path shapes, with 9 optional leaf variants. It can go from a narrow track to a two-tile patch and around inside/outside corners without a duplicated edge. `track/brush-rules.json` maps the canonical mask to the native metatile ID. The Hex masks 100 and above select an artistic variant of the corresponding low byte. These are source rules, not a PokéBacon installation. The 16×16 metatile art is rebuilt from 8×8 4bpp patterns.

Uses the exact existing fig palette 10, byte for byte. Leaves and earth reuse existing canopy and root shades, with no additional palette bank. The track uses a covered metatile to leave grass and the new tread under the player. It preserves the stock low attribute bits, collision, elevation, and local grass behaviour on all 26 replaced cells. All other cells, tileset descriptors and previous assets are preserved. Both independent mGBA walks match the approved before map exactly. This is not a test of transitions into other maps.

Rebuild with pinned H&S (751823abaf677020bcd72c45fe3e7cb2b8a576e4), Python, NumPy and Pillow. The supplied native/ data is the R5 fig draft input.
```sh
HNS_SOURCE=/absolute/path/to/pinned/Heart-and-Soul python foottrack.py track
```
The private emulator staging tool is checksum-pinned to the disposable base. Use an isolated layout and tileset bank elsewhere and recheck the palette, borders and cross-map movement. No ROM, save, user photo references or emulator state are included.
