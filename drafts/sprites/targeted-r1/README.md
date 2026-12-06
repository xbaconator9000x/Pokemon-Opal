# Targeted sprite experiments · R1

This is a separate original-art candidate derived from the reviewed Yulgard, Yartamuti and solar Lifegiver packs, and from the approved Typus, Pinura and Purinina follower packs. It does not replace those sources or register any production species. Read [the review](../../../docs/sprites/TARGETED_R1_REVIEW.md) before integrating a file.

| File | Exact delta |
|---|---|
| `yulgard/back.png` | 30 indexed pixels changed around the bright eye, nape and upper back. Front art untouched. Exploratory; rear viewpoint remains unresolved. |
| `lifegiver/anim_front.png` | 164 top-frame pixels changed from large mint/pink/lilac patches to existing near-white index 7. The folded second frame, body, palette entries and battle back are untouched. Shiny uses the same near-white index. |
| `lifegiver/icon.png`, `icon_palette_5.pal`, `register_icon_palette.py` | Original two-frame icon and warm dedicated palette, plus a checkout-only palette registration. Adds valid entries for 3–5 to the original three-entry palette array, reusing slot 0 data for unused 3/4 and loading the supplied palette at slot 5. Slots 0–2 are unchanged. The script selects the named **test species** and changes only a disposable engine checkout. |
| `yartamuti/overworld.png` | Both west cells move 8 px right within their 64×64 cells; east mirrors left. Some interior dark leg-border pixels are softened. North and south cells are byte-identical to source, retaining the grounded foot row. This does not settle all player overlap. |
| `typus/overworld.png`, `pinura/overworld.png`, `purinina/overworld.png` | Experimental west-cell retreats of 2, 1 and 1 px respectively; east mirrors. All north/south cells and foot rows remain unchanged. Captured overlap persists, so these are comparison trials rather than integration recommendations. |

The supplied `.pal` files use CRLF, which the pinned GBA importer requires. All PNGs retain indexed 4bpp form, transparent index 0 and the source palette entries. Standard followers need `-mwidth 4 -mheight 4`; Yartamuti needs `-mwidth 8 -mheight 8` and a 64×64 Groudon/Lugia-style registration. The candidate is scoped to the original GBA pokemonHnS revision `751823abaf677020bcd72c45fe3e7cb2b8a576e4`.
