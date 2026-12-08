# Moss and deadwood
Three original forest props: 32×32 moss boulder, 32×16 east–west trunk, and
16×32 diagonal trunk. The rock is a broad exposed slab with one moss-covered
side, not a remix of the breakable-rock sprite. The trunks have a dark
underedge, green moss pockets and exposed end grain. Shadows use the same
two stock turf colours used for the small fern shadows.

The first slab was rejected at native scale because it read as a flat lump.
Raised the visible face, kept the moss on one side, then widened the diagonal
log and clarified its exposed end. Compared proportions and edge shading
with the actual Ilex map, rock texture with the approved dry creek preview,
and verified the final set at 1× in the fern and boardwalk fixture.

No palette bank additions or edits: stone and turf are drawn in existing
primary bank 0; leaves and bark use the exact existing fig bank 10. Append-only
graphics/descriptors; boardwalk and fern placements are untouched. Compared
converter output to stock gbagfx. Two mGBA routes match the fern-only controls.
Props were placed beside, not on, the tested routes. Their blocking footprint
is deliberately not set in this art fixture and must be assigned for real map
integration. No production merge or repository push.

Rebuild using `HNS_SOURCE=/path/to/Heart-and-Soul python moss.py` with Python,
Pillow and NumPy. Stock source pinned to 751823abaf677020bcd72c45fe3e7cb2b8a576e4.
Requires the included ferns-out baseline. No ROMs, saves or reference photos
are included.
