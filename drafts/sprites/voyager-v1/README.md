# Voyager — approved sprite pack

The celestial manta from the [Opal legendary roster](../../../docs/Opal_Legendary_Roster.md). Water/Psychic, 600 BST in the design brief. This folder is an art handoff, not game integration.

| Asset | Native format |
| --- | --- |
| Battle front and back | 64×64 each, 4bpp; same BGR555 palette, transparent index 0 |
| Party icon | Two distinct 32×32 frames stacked vertically; stock H&S palette slot 0 |
| Overworld follower | Six 64×64 frames across: S0, S1, N0, N1, W0, W1; east mirrors west; use 8×8-tile metatiles |

The approved front is unchanged. Both battle views and the follower use the same 16-entry palette. Large followers must be enabled; stock H&S hides this class indoors.

**Checks:** Native-scale review against Heart & Soul references and 4bpp converter checks passed. A disposable Lugia-slot test in mGBA verified the follower in all four directions in Violet City, including east/west player clearance after two spacing revisions. Back, icon and follower each used one initial image generation and no rerolls. Battle and party views were not tested in-game. An animated battle front, shiny variants and species registration are not included. No ROMs, saves, upstream fixtures or game footage are stored here.
