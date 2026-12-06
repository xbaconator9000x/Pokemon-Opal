# Targeted R4 review candidates

These indexed sprites are isolated alternatives. Run `python make_candidates.py` from any directory to reproduce them from the pinned approved assets and R3 candidate. Do not install them over approved packs without a separate art decision. The pinned original non-Expansion GBA Heart & Soul source is `PokemonHnS-Development/pokemonHnS` at `751823abaf677020bcd72c45fe3e7cb2b8a576e4`.

- `yulgard/back.png`: blank-canvas rear battle drawing staged to the original Mewtwo back's pose, head turn and foreground crop; original front unchanged. This is a perspective alternative for review, not an approval.
- `yartamuti/overworld.png`: R3 side registration retained; smaller down-view opal glints and teeth, and body-tone internal upper-leg joins. Exterior, feet and side spacing stay intact.
- `water/*/overworld.png`: approved silhouettes and indexed palettes retained; internal and selected lower outline joins soften using the species' existing dark ramp. Battle art unchanged.
- `lifegiver/*`: alternative based on the original natural warm frill with a compact, irregular, near-white opal tail tip. The folded pose and normal/shiny battle palettes are retained with cool entries reserved for the tail opal. The back crop has no exposed tail tip, so no bulb appears there. The overworld change touches four side tail pixels only. The separately confirmed menu palette registration fix remains independent in R1/R3.

Private mGBA review panels are named `R4_Yulgard_Mewtwo_pose`, `R4_Yartamuti_down_side`, `R4_Water_followers`, `R4_Lifegiver_natural_frill` and `R4_Lifegiver_follower`; they are deliberately not committed because game frames include upstream artwork. See [R4 review](../../../docs/sprites/TARGETED_R4_REVIEW.md) for the acceptance layers and test limits.
