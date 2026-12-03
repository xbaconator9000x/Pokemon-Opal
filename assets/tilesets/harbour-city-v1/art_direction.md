# Art direction and original source

Original landmark source artwork was made using image generation, referencing the existing Opal V4 native artwork (not an edit of its sprites). The game-ready assets here are the separate 4-bit indexed native PNGs under `sprites/` and the packed tileset.

Source prompt set, condensed to the actual design constraints:

- Sail Hall: original Australian-inspired overlapping ivory sail roofs, sandstone podium, dark blue glazing, entrance aligned to a 16 px map cell, front-facing walls and visible overhead roof surfaces; no isometric framing, no text, no cars, no roads. Restrained local palette and bold pixel clusters.
- Harbour Footbridge: original steel bow arch and stone pylons, left-to-right span, broad pedestrian-only flagstone walking surface, restrained slate-blue colors, rectangular alignment, cap and deck surfaces visible from above; no asphalt or vehicle markings. During native conversion the arch was retained and the deck/rail/pylon positioning was regularized so two entire 16 px rows stay open.
- Harbour ferry and props: a green-and-cream heritage passenger ferry facing the bottom of screen, prominent roof and wood decks, red lifering, heritage lamp and mooring bollards; front/roof orthographic view, restrained original pixel art, clear silhouettes at map resolution.

Native conversion: binary transparency, exact 16 px-grid envelopes, per-asset 15-color opaque limits, BGR555-appropriate source colors, nearest-color indexing without dithering, metatile alignment, deterministic 8 × 8 pattern deduplication and flip reuse. New original flagstone, quay, pier, pool ladder and water texture are constructed as native metatile components.
