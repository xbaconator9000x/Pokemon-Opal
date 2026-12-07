# Yulgard: approved battle back, follower and party icon

Saved from the [front-only sprite workflow](../../../docs/sprites/FRONT_ONLY_WORKFLOW.md). The sole image reference was `supplemental/individual/front_1.png` from [Opal_People_HNS_v4.zip](../../../assets/archives/Opal_People_HNS_v4.zip), SHA-256 `38094d10d1976ae60e4828ae6ff9b15de16419920f05cbd4ceac6b87ef32fef0` for that PNG. The approved original battle front and all existing production assets are unchanged. The newly generated comparison fronts and the trial party icon are deliberately excluded.

- `back.png`: 64×64 player-side battle portrait.
- `follower.png`: 192×32 with south idle/step, north idle/step, west idle/step. The engine mirrors west for east. The GIF demonstrates the cadence using the same two poses in each facing.
- PNGs are indexed with transparent index 0. `normal.pal` records the original front palette used to pack these views; it is not a request to replace the production palette. Confirm species palette mapping and the shiny variant before integration.

The approved views passed the pinned Heart & Soul graphics converter (`751823abaf677020bcd72c45fe3e7cb2b8a576e4`) and were displayed in a disposable mGBA build using the Pidgey test slot. Final Gondara registration, live shiny coverage and field spacing under final registration remain open. This is an asset backup, not a release or game change. 

## Approved party icon

`icon.png` is the separately drawn, 32×64 indexed party sheet based on the three-quarter pose blockout, not the excluded trial icon. It has two distinct 32×32 frames (idle and step), transparency at index 0, and uses shared Heart & Soul palette **slot 2** (`icon-slot.txt`). `icon.4bpp` contains the exact 1,024 converter bytes. Both frames were matched to mGBA captures in the Pidgey test slot on the pinned Heart & Soul build. This is an approved asset backup only; the existing game sprite registration and all original archives are untouched.
