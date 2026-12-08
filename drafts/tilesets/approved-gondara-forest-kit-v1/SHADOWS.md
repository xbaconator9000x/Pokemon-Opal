# Small fern cast shadows
Only the two ground shadows changed; the leaf pixels and the taller fern
stay identical. The hard near-black bases are replaced by rounded two-tone
turf shadows, using the exact existing stock shrub 0x005 colours from primary
palette 0 (indices 14 and 15). The fern overlay remains on fig palette 10.
The two colours are applied to the ground tile beneath the leaves, not mixed
into the palette bank or approximated with a different teal. The standalone
low artwork PNGs are composite previews; use the metatile data for import.

Paired native daylight mGBA walks matched, the stock converter reproduced the
packed tile bytes, and palette, map, collision and tall-fern data stayed intact.
Nothing was merged. No ROMs, saves, or supplied screenshots are included.
See FERNS.md for prerequisites and build instructions.
