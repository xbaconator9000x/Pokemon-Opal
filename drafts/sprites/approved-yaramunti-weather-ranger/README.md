# Gondara sprite pickup: Yaramunti and the Weather Ranger

## Yaramunti
Saved art selection: the **new overworld follower only**, generated using the original battle front as sole visual reference. No replacement front, back, animation or menu icon is included. The original battle art and its palette remain unchanged.

- 32px: six 32×32 cells in south idle/step, north idle/step, west idle/step order. East mirrors west. Pinned converter passed; rendered in mGBA using an isolated standard-size Pidgey slot.
- 64px: six 64×64 cells in the same order. Pinned converter passed; oversized registration and distance were not verified in the game.
- The saved palette is for the new follower preview only. Heart & Soul typically loads the species battle palette for dynamic followers. Before integration, confirm a follower-only palette or a mapping that preserves the existing battle art and its palette.

## Weather Ranger
Saved approved design: ochre hat, teal coat and orange satchel. The pack contains opponent front, player-side rear atlas, and nine-cell walk atlas, each with its own palette and raw converted tiles.

The rear atlas has four slots but only two unique poses. The walk atlas has three idle directions and one distinct step per direction; alternates are reused. Front/rear portraits and walk appeared in an isolated mGBA build. Throw animation was not verified and the overworld coat colour shifted in the test. Keep the art as a baseline, not as a finished animation.

This directory is an asset backup only. No ROM, save, game capture or production integration is included.
