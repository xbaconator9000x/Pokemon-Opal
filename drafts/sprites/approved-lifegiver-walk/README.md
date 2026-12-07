# Lifegiver: approved grounded follower walk

This is the approved six-cell quadrupedal walk. The frill is natural gold with an opal at the tail tip. All views were redrawn against one elevated camera guide, then aligned by planted paws instead of the tail tip.

- `follower.png`: 192×32 indexed PNG, transparent index 0. South idle/step, north idle/step, west idle/step. East mirrors west.
- `follower.4bpp`: 3,072 bytes from the pinned Heart & Soul converter at `751823abaf677020bcd72c45fe3e7cb2b8a576e4`.
- Use the [existing R5 palette files](../targeted-r5/lifegiver/) with the existing index order. The battle front was the original design anchor; no battle art was changed.
- Both poses in all four facings were matched to mGBA outputs in a disposable Pidgey follower slot. Standing west/east clearance was visible in the test. Final species registration, runtime shiny palette and clearance during live turns in the final game remain separate checks.

This commit is a backup only. It does not change ROM registration, existing archives, or party art.
