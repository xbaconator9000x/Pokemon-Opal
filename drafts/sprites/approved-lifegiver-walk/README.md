# Lifegiver: approved follower walk and party icon

This is the approved six-cell quadrupedal walk. The frill is natural gold with an opal at the tail tip. All views were redrawn against one elevated camera guide, then aligned by planted paws instead of the tail tip.

- `follower.png`: 192×32 indexed PNG, transparent index 0. South idle/step, north idle/step, west idle/step. East mirrors west.
- `follower.4bpp`: 3,072 bytes from the pinned Heart & Soul converter at `751823abaf677020bcd72c45fe3e7cb2b8a576e4`.
- Use the [existing R5 palette files](../targeted-r5/lifegiver/) with the existing index order. The battle front was the original design anchor; no battle art was changed.
- Both poses in all four facings were matched to mGBA outputs in a disposable Pidgey follower slot. Standing west/east clearance was visible in the test. Final species registration, runtime shiny palette and clearance during live turns in the final game remain separate checks.

This commit is a backup only. It does not change ROM registration, existing archives, or production party registration.

## Approved party icon

The angled redraw has a frill that wraps around the neck and a short curling tail with a pink opal tip. `icon.png` is the 32×64 indexed atlas (two distinct 32×32 frames, transparent index 0); `icon.4bpp` is the exact 1,024-byte converter output. Use stock Heart & Soul palette slot 1. Both poses were matched in mGBA in the Pidgey test slot alongside Torkoal and Bulbasaur. The first icon draft is excluded. This backup makes no in-game changes and leaves the legendary's working name unchanged.
