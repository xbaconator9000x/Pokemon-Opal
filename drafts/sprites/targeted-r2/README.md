# Targeted R2 alternatives · not approved for integration

Read the [R2 review](../../../docs/sprites/TARGETED_R2_REVIEW.md) before using these files. The original approved packs, R1 files and production engine are unchanged.

| File | Scope and status |
|---|---|
| `yulgard/back.png` | Indexed 64×64 back-only alternative, 611 pixels changed from R1. Actual battle view failed the rear-quarter visual criterion. Front untouched. |
| `lifegiver/anim_front.png` | Indexed 64×128 open-fan alternative, 42 first-frame pixels changed from R1. Folded frame and both palettes unchanged. Native battle silhouette improvement too subtle. |
| `make_art.py` | Recreates exactly the two PNGs from R1 inputs; asserts palette and folded-frame retention. |
| `install_display_offset.py` | Disposable original-engine draw-offset experiment, e.g. `python install_display_offset.py HNS_CHECKOUT GROUDON=16`. Works only against pinned source and test species slots. Do **not** integrate: north remains intersecting and the small follower doorway test did not complete. |

The confirmed Lifegiver icon palette fix is [the separate R1 installer](../targeted-r1/lifegiver/register_icon_palette.py), not part of the rejected R2 offset/art trials. Keep emulator screenshots, ROMs, saves and upstream graphics outside this repository.
