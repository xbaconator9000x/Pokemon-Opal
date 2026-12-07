# Gondara Australian starter-town tileset

Approved art checkpoint for the New Bark-style starter town. The selected additional house is the **Fibro V2** Housing Commission cottage, not the earlier front-on fibro, sandstone, or red-brick studies.

- Environment: keep the dry grass, paths, shoreline and water, rocks, flowers and timber fences from the Australian New Bark art pass. Replace conifers with the gum stand and use the approved Elm lab, Queenslander and Fibro V2 art.
- Fibro V2: 80 × 80 indexed PNG, 76 × 51 painted bounds, 12 visible indices. The low roof ridge runs across the screen with a broad near-facing roof plane and short front wall below it. Use the existing Rust Queenslander palette (secondary slot 12); do not allocate a new palette.
- The town study uses banks 0, 1, 2, 4, 6 and 7–12. The six secondary banks are already occupied: dry ground (7), sage house (8), lab (9), retained props and terrain (10), gum stand (11), and rust/fibro (12). Preserve shared indices when importing.
- Art and graphics conversion checkpoint only. The latest Fibro V2 map image was a composited preview, not an emulator capture of this revision. No production map, collision, scripts, or ROM changes are included.
- Heart & Soul reference: `PokemonHnS-Development/pokemonHnS@751823abaf677020bcd72c45fe3e7cb2b8a576e4`.

The native files are in `art/`. The separate private archive also holds the retained terrain delta and full town preview. The earlier delta predates the redesigned trees and buildings; use the artwork in `art/` as the current selection.
