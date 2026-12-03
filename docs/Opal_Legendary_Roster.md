# Opal legendary and mythical roster — concept v1 (2026-12-02)

First concept sheet: [original PNG](../assets/concept-art/Opal_Legendary_Roster_v1.png). User approved the lineup as a starting point for refinement; this is not final sprite art.
Original PNG SHA-256: 9720701ded5312de032aa740e47734bd34d000407e42285f67a8530d14844461.

## Roster
| Working role | Type | Target BST | Direction |
|---|---|---:|---|
| **Yulgard** (People / Keeper) | Psychic/Fighting | 580 | Black opal, wise strong humanoid guardian; knowledge, community, resilience |
| **Yartamuti** (Country / Guardian) | Ground/Rock | 580 | Yamuti-inspired Diprotodon megafauna, living red sandstone escarpment, opalescent eyes; visibly distinct from the planned wombat species |
| Life / Lifegiver | Fire/Grass | 580 | Golden frill-necked lizard, iridescent solar disc frill, foliage and renewal |
| Creation / Rainbow Serpent | Fairy/Dragon | 680 | Major cover legendary; wingless serpentine dragon with rainbow opal scales |
| Voyager | Water/Psychic | 600 | Sole mythical; celestial manta ray, blue/green/black/white palette, stars and safe passage |
| Opalith (working name) | Rock/Psychic | 650 | Postgame legendary, living opal prism with floating mineral fragments |

The trio's black/red/yellow palettes and People/Country/Life themes take inspiration from the Aboriginal flag. Gathering all three unlocks the Rainbow Serpent encounter. Voyager has an independent northern archipelago quest inspired by navigation and Torres Strait Islander flag symbolism. Opalith is a living geological phenomenon: in original fictional lore, energy from the serpent crystallised over time into conscious opal. Yulgard and Yartamuti are owner-selected development names; the other working names remain subject to development. Cultural consultation for language-derived naming remains outstanding.

## Refinement notes
- Yulgard (People): approved black-opal superhero design direction, regal, wise and powerful nonhuman humanoid; three swept-back crest blades, gold eyes, opal shoulder/forearm armour, and chest diamond. No racial caricature, generic ceremonial costume or sacred imagery.
- Country: distinct prehistoric Diprotodon megafauna rather than a modern wombat; tall pillar legs, elongated muzzle, paired incisors, stepped red sandstone ridges and continuous curved sedimentary strata. Opalescent eyes and a subtle flank seam provide the gem accent. No steel typing or metal armour.
- Life: retain the iridescent circular golden frill shining like the sun, Fire/Grass; clear leaf and fire cues.
- Rainbow Serpent: retain wingless coil and full spectrum, explore more ancient imposing head.
- Voyager: retain manta ray silhouette and starry blue/green fins.
- Opalith: retain living prism core, mineral fragments and alien geological aesthetic.
- Keep black/red/yellow dominant in the trio; reserve strongest full-spectrum opal for the Serpent and Opalith.
- Proposed Opalith ability Play of Colour: super-effective damage reduced by 25%, or explore type refraction; not final. Proposed stats HP/Atk/Def/SpA/SpD/Spe: 100/75/130/150/130/65 = 650.
- All remaining concept artwork is subject to sprite development. Yulgard has a complete technically validated GBA asset candidate; see the versioned graphics below.

## Yulgard naming and asset status (2026-12-03)
- **Yulgard**, owner-selected development name: coined from Wulgurukaba *yulga* (path) + English *guard*, evoking a guardian who guides and protects people. This is an invented name, not a Wulgurukaba translation. Local language custodians should be consulted before public release.
- Source for *yulga*: [Townsville City Council — Ngulu Marga Yulga Uriny Games Trail](https://www.townsville.qld.gov.au/facilities-and-recreation/parks-beaches-and-community-venues/riverway/ngulu-marga-yulga-uriny-games-trail).
- [V4 battle and icon assets](../assets/sprites/legendary/people/hns_v4/): technical validation passed; final artistic approval outstanding.
- [V5.1 follower assets](../assets/sprites/legendary/people/hns_v5_1_follower/): latest walking revision with corrected south-facing eye pixels. V5 received positive owner feedback; eye correction applied. ROM/emulator integration not tested. Preserve all earlier versions.

## Country concept refinement (2026-12-03)
- [Country refined V1 concept art](../assets/concept-art/Opal_Country_Refined_v1.png), original 1536 × 1024 RGB design generated as a new creature concept. SHA-256: `756e7c367d2977c3d0e461424b7c2d897f9883c315cf2575d69c5b23a817d20f`.
- Design direction: Ground/Rock, target 580 BST. Monumental quadruped with tall legs, elongated head, paired incisors, a stepped red sandstone escarpment along the shoulder/back, flowing red ochre strata and opal eyes. The silhouette is intended to remain distinct from the planned wombat species. Owner approved this concept direction for native art development; this concept illustration itself is not a native GBA sprite.
- Suggested fictional behaviour: stoic, ancient guardian whose footsteps can raise rock ridges. Battle mechanics unfinished. Cultural consultation remains outstanding.

## Yartamuti naming and asset status (2026-12-03)
- **Yartamuti**, owner-selected development name, coined from Adnyamathanha *yarta* (land/Country) and Yamuti (the cultural being informing the design). This is an invented name, not a translation. Consultation with appropriate custodians and permissions remain outstanding.
- [Adnyamathanha language lesson](https://portal.mobilelanguageteam.com.au/lessons/adnyamathanha-lesson-5/) and [Australian Museum: Yamuti, by Jacinta Koolmatrie](https://australian.museum/learn/first-nations/yamuti/).
- [Native H&S art V1](../assets/sprites/legendary/country/hns_v1/): complete battle, shiny reference, icon, footprint and follower art candidate; 26 PNGs, seven tiled graphics and five palettes validated. Native C conversion core output matched byte-for-byte, full PNG CLI and ROM/emulator tests not performed. Shiny slate-blue with warm opal eyes is proposed, not yet approved. Artistic approval pending.
- [Full downloadable archive](../assets/archives/Opal_Yartamuti_HNS_v1.zip), [preview](../assets/sprites/legendary/country/hns_v1/previews/Yartamuti_HNS_v1.png), [walking GIF](../assets/sprites/legendary/country/hns_v1/previews/Yartamuti_Walking_v1.gif).

## Yartamuti native art V2 (2026-12-04)
- [Native V2 artwork](../assets/sprites/legendary/country/hns_v2/): reworked battle sprites from original approved concept with proportionally longer megafauna body, flowing sandstone strata and improved rear portrait. Front and back remain 64×64; two-front-frame sheet 64×128. Slate-blue shiny remains proposed; V1 icon, footprint, shiny and separate follower palettes preserved byte-for-byte.
- Owner proposed oversized follower: V2 uses same pinned H&S configuration as Groudon/Lugia, 64×64 canvas, six frames in 384×64 strip and 12,288-byte raw sheet, `SIZE_64x64`, `overworld_ascending_frames(..., 8, 8)`, `-mwidth 8 -mheight 8`, `sAnimTable_Following`. Visible sizes south 40×40, north 37×41, west 44×39; ground anchor row 62. Original V1 is preserved as fallback.
- 26 indexed PNGs, seven raw graphics and five palettes passed native format validation and compiled conversion core comparisons. Full PNG CLI, ROM build/emulator/map clipping tests and owner artistic approval remain outstanding.
- [V2 full pack](../assets/archives/Opal_Yartamuti_HNS_v2.zip), [V2 preview](../assets/sprites/legendary/country/hns_v2/previews/Yartamuti_HNS_v2.png), [V1/V2 comparison](../assets/sprites/legendary/country/hns_v2/previews/Yartamuti_V1_V2_Comparison.png), [walking animation](../assets/sprites/legendary/country/hns_v2/previews/Yartamuti_Walking_v2.gif).

## Cultural context
The fictional game lore is not a claim about real Aboriginal or Torres Strait Islander traditions. The specific Yamuti story belongs to Adnyamathanha people; the possible Diprotodon connection is not established fact. Rainbow Serpent traditions differ across nations. Seek appropriate cultural consultation and permissions before using specific names, sacred stories, symbols or imagery in production. The Aboriginal and Torres Strait Islander flags are distinct.

Sources:
- https://www.pmc.gov.au/resources/australian-symbols-booklet/other-symbols-australia/symbols-australias-indigenous-peoples
- https://www.tsra.gov.au/the-torres-strait/torres-strait-flag/
- https://australian.museum/learn/first-nations/yamuti/
- https://australian.museum/learn/first-nations/barka/save-our-ngatyi/
- https://www.qcaa.qld.edu.au/about/k-12-policies/aboriginal-torres-strait-islander-perspectives/resources/seasons-stars
