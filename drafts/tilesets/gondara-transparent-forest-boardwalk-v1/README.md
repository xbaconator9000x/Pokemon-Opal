# Gondara transparent forest and boardwalk assets

Reusable native indexed art for the Opal forest. For the ground, keep using the
destination map's grass or dirt. The checkerboard in previews is not image data.

- `forest/`: eight transparent props (two figs, three ferns, a moss boulder,
  and two fallen logs). RGB555 palettes and separate contact shadows are included.
- `boardwalk/source/`: all 47 canonical 16×16 masks and three texture variants.
  The deck is terrain; the edges are transparent. See the mask key in that
  folder and keep the timber palette with it.
- `boardwalk/qa/`: the boardwalk source-to-placement cross-reference and LCD
  comparison result in text. 14 placed cells matched the fixed pilot (12 direct,
  two beneath canopy), and all 1,261 sampled visible timber pixels matched mGBA.

The earlier mixed deck-canopy metatiles and grass/sand/water fills are layout
data, not source props. The unfinished beach is excluded. No ROM, save,
supplied reference photo, or production map change is included.

Earlier source archives in this branch remain unchanged.
