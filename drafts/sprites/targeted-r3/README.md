# R3 isolated sprite review candidate

Read [the R3 review](../../../docs/sprites/TARGETED_R3_REVIEW.md) before using any file. These are source-linked alternatives for the original GBA pokemonHnS revision `751823abaf677020bcd72c45fe3e7cb2b8a576e4`, not approved production assets.

| Path | Purpose |
|---|---|
| `yulgard/back.png` | Entirely new indexed 64×64 player-side back drawn from a transparent canvas with the existing Yulgard palette; front unchanged. |
| `lifegiver/anim_front.png`, `front.png` | Open membrane redrawn; static front matches the first animated frame. Folded second frame and gold body pixels unchanged from R1. |
| `lifegiver/normal.pal`, `shiny.pal` | CRLF JASC palettes with only entries 12–14 changed to pale blue/violet/pink; original battle back frill also changes intentionally. |
| `yartamuti/overworld.png` | R1 softened internal side-leg lines and 8 px west-cell retreat, mirrored east. Vertical cells unchanged. |
| `make_art.py`, `yartamuti/soften_legs.py` | Recreate original-art PNGs from the R1 inputs. The art script checks folded-frame identity and palette-index scope. |
| `install_side_offset.py` | **Disposable fixture experiment**: `python install_side_offset.py HNS_CHECKOUT GROUDON=28` or `... SPEAROW=10 TAILLOW=12` after setting up a named Water/Fire fixture. The slot names are test aliases. The small follower moving-turn overlap remains unresolved; do not install this script as a production patch. |

Use the separately reviewed [R1 menu palette installer](../targeted-r1/lifegiver/register_icon_palette.py) in a clean disposable checkout for the Lifegiver party icon. It leaves shared slots 0–2 unchanged. Build with the pinned importer, keeping ROMs, saves, upstream game screenshots and private preview references outside this repository.
