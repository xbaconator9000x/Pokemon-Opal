# Gondara Pokédex pipeline

Backlog only. No species IDs, encounters, assets or engine changes have been assigned.

## Roster additions

| Entry | Scope |
| --- | --- |
| Audino | Add Audino. |
| Ground rabbit | Likely Diggersby. Confirm identity and whether Bunnelby is also wanted before adding either. |
| Geodude line | Add Geodude, Graveler and Golem. No alternate forms implied. |
| Onix line | Add Onix and Steelix. |
| Crystal Onix and Crystalix | Add both alongside the standard Onix line. Record Crystalix as the planned Crystal Onix evolution; type and trigger are open. |
| Starus line | Add separately from Staryu → Starmie. |
| Starmie line | Add Staryu and Starmie. |
| Eggecutive line | Add the requested Eggecutive line. **Do not add the Exeggutor line as part of this request.** |
| Noctales line | Add as named; confirm members from the project reference before implementation. |
| Bullgram line | Add separately from Tauros. |
| Tauros | Include standard Tauros and the Paldean breeds. |
| Miltank | Include standard Miltank and the three Gondaran forms below. |
| Unused beta Pokémon | Add the unused beta Pokémon represented in Team Rocket Edition. Audit the exact roster and overlap before assigning Gondara IDs. See the import work below. |

Keep the supplied names Starus, Eggecutive, Noctales and Bullgram as written. Confirm their members or reference assets before assigning IDs. Check roster count and overlap against the existing roughly 250-species target, without dropping any new picks on the basis of this note.

## Team Rocket Edition beta Pokémon

**Status: donor extraction verified; the Kurusu family is catalogued, not installed in Opal.** Pinned donor: DragonsDen's Team Rocket Edition, unofficial English 3.06 (32 MiB), SHA-256 `5a02069e9e1166290eb84ea98835158c54a91987ff81d26c210832b238a077ca`. The [creator's ancient/beta section](https://dragonsessentials.com/posts/nuevos-pokemon-statstiposhabilidades) groups historical beta-based designs with other Rocket creations. The staged set is 30 candidate records, not 30 confirmed official prototypes.

- Preserved front and back battle graphics, normal/shiny palettes, party icons and icon palettes for 30 donor slots. The 150 front/back/icon frames round-tripped byte-for-byte via Heart & Soul's graphics converter. Only 12 donor slots have a distinct shiny palette; seven have empty level-up tables. Follower assets are still unverified.
- Wrongsparce slots 1646 and 1663 share graphics and have different stats. Keep both donor records as evidence, but don't assign two Gondara species IDs by default. No exact name matches were found in the current roster additions; aliases still need review.
- [Kurusu family donor records](../data/dex/kurusu-family.json) contain complete base stats, abilities, catch and breeding details, evolution thresholds, 12/21/24 level-up moves, and the shared 70-move teachable list. These are the exact pinned donor values, not new balance choices or Opal IDs. No egg moves are present in the donor records. In a separate Heart & Soul fixture, both evolutions passed in-game Save and cold Continue; Opal itself has not been built or tested.
- First integration candidate: **Kurusu → Akua at Lv. 40 → Akueria at Lv. 64**. The donor and [creator's obtainability guide](https://dragonsessentials.com/posts/obtencion-de-todos-los-pokemon) agree. New optional shiny palettes for this line are staged separately from the original donor palettes and passed graphics conversion. No Pokédex IDs or encounters assigned.
- Keep the conflicting Qwoltfish and Guardia routes unassigned. Madaamu and Taaban have separate working Gondara rules below. For example, the pinned ROM uses Slowbro at Lv. 105 for Taaban, while the guide says Sacred Stone. Do not copy the donor's unexpected Sui → Sirfetch’d row into Opal.
- Public repo tracks the audit and text metadata only; the archive is private. Pokémon Opal's main branch is an asset and design repository, not a buildable game. Integration needs the actual Opal engine checkout before assigning species IDs, remapping move and item IDs, or claiming in-game verification.

1. **Inventory the donor.** Pin the edition, language, version and file hash. For each beta entry record the donor name and species ID, form or evolution family, and what is actually present: front and back battle frames, normal and shiny palettes, party icon, overworld/follower frames, stats, types, abilities, learnsets and evolution links. Flag alternate names and overlaps with entries already queued for Gondara rather than creating duplicate species.
2. **Extract and preserve the originals.** Save the original sprite frames and palettes unchanged, separately from Gondara working copies. Keep a manifest tying each asset and data record to its donor build and species ID, including known credits. Keep raw extracts private until redistribution rights are checked; do not commit ROMs or saves.
3. **Fill the gaps.** Mark each entry as sourced, missing or needing adaptation. Draw only the missing or incompatible sprite views and palettes, matching Opal’s Heart & Soul references at native size. Keep verified evolution methods where they fit; propose and document new triggers where Rocket has none or the trigger does not transfer. Do not pass new art or mechanics off as donor data.
4. **Integrate and verify in Opal.** Assign Gondara IDs after the overlap check. Verify palette and frame formats, front/back placement in battle, party icons and followers where applicable. Test each changed evolution both when its conditions are met and when they are not, then verify the evolved Pokémon survives save and reload. Keep extraction, completion of missing assets, and in-game integration as separate milestones.

### Madaamu and Taaban

[Verified donor records](../data/dex/madaamu-taaban.json) cover Madaamu and Taaban, with Kantonian Farfetch’d as a comparison. The pinned build and the public guide differ: the ROM has Sirfetch’d + Sacred Stone → Madaamu and Slowbro at Lv. 105 → Taaban, while the guide lists Farfetch’d + Sacred Stone and Slowbro + Sacred Stone respectively. Neither donor route is adopted for Gondara.

- **Madaamu, proposed:** Kantonian Farfetch’d evolves on levelling at Lv. 35 or above while holding a Leek. Limit this to its Kantonian form; Galarian Farfetch’d retains its Sirfetch’d route. The donor Madaamu is Grass/Flying with a 547 BST. Donor stats and moves are a reference, not a replacement for existing Farfetch’d data.
- **Taaban, proposed:** Use a Deep Sea Scale on Shellder. Using a Water Stone on Shellder still gives Cloyster. Gondaran Taaban would be a slow Water/Steel special tank, not the donor’s Water/Ghost defensive profile. Base stats, abilities, learnset changes and the item-use mechanic are unimplemented.

These are working Gondara rules, not assigned or tested evolution routes. No Opal species IDs or encounters are assigned.

## New designs

### Little penguin line (working brief)

- Stage 1: **Water**. Stage 2: **Water/Fairy**. Evolves with a **Shiny Stone**.
- Keep the little penguin’s small build and blue-and-white read. Avoid a naturalistic penguin repaint: give both stages one shared fantasy feature that changes the silhouette on evolution.
- Concept to test, not locked: Stage 1 blows a single pearl-bright bubble from a scalloped collar. Stage 2's collar opens into two translucent, scalloped wave fins, like a tiny fairy cape. Let the cape shape carry the evolution instead of adding lots of sparkles.

### Gondaran Miltank

- Use a form structure analogous to Paldean Tauros, not three evolution stages.
- Base Gondaran form: **Ground**. Alternate forms: **Ground/Psychic** and **Ground/Grass**.
- Preserve ordinary Miltank as a separate roster entry. Form names, access and implementation remain open.

### Quakka

- **Ground/Fairy**, quokka-inspired Chansey analogue for Pokémon Centres.
- Signature read: a big quokka smile and soft pink fur, with earthy accents on the paws, ears or belly. Keep it friendly and recognisable at overworld scale.
- Centre placement/behaviour, stats and encounter availability are not yet specified.

### Tyrogue branches (working brief)

Both new evolutions are pure **Fighting** and have a **455 BST**. See [Bruno’s Gondara Gym](gondara-gym-bruno.md) for how the player gets the belt and where Bruno discovered the two forms.

#### Dojo Belt

- **Type:** Held item and evolution item.
- **Proposed battle effect:** Either boosts Fighting-type move power by 10%, or boosts Tyrogue’s Special Attack and Special Defence by 10% while held. The choice is open. If using the Tyrogue bonus, compare the underlying non-battle stats for evolution so the held-item modifier and rounding don’t change the route.
- **With the belt:** On levelling up at Lv. 20 or above, compare Tyrogue’s Special Attack and Special Defence. Special Attack higher gives **Hitmonki**; Special Defence higher gives **Hitmondo**. Equal stats mean **no evolution and no fallback**.
- **Without the belt:** At Lv. 20 or above, Attack higher gives **Hitmonlee**, Defence higher gives **Hitmonchan**, and equal stats give **Hitmontop**. Each level-up checks only one set of routes.
- Whether the belt is consumed on evolution is open.

| Base stat | Hitmonki | Hitmondo |
| --- | ---: | ---: |
| HP | 50 | 110 |
| Attack | 35 | 75 |
| Defence | 53 | 95 |
| Special Attack | 120 | 35 |
| Special Defence | 110 | 105 |
| Speed | 87 | 35 |
| **Total** | **455** | **455** |

#### Hitmonki

**Ki Master Pokémon** · **5′03″ (1.6 m)** · **115.0 lb (52.2 kg)**

Internal ki martial arts and Bill from *Kill Bill* inform the design. Keep the older, swept-back hair and leotard from the approved concept. Ki is visible in attacks only, not part of the idle sprite.

> A composed master of internal energy that never wastes a movement. By channeling its ki into its fingertips, a single light tap can disrupt a foe's stamina from within.

- **Abilities:** Inner Focus (prevents flinching and blocks Intimidate); Mega Launcher (+50% power for eligible aura and pulse moves); hidden ability Sniper (increases critical-hit damage).
- **Five-Point Palm:** Fighting, status, 100% accuracy, 10 PP. Strikes pressure points with concentrated ki. On a successful hit, lower the target’s Speed by two stages and apply a three-count Perish countdown to that target only. Deals no direct damage. Switching out clears the countdown. If the target already has a Perish countdown, do not reset it; the Speed drop still applies.
- **Attacks:** Aura Sphere, Vacuum Wave, Focus Blast, Psychic, Psyshock, Shadow Ball, Dark Pulse, Energy Ball, Flash Cannon.
- **Utility:** Calm Mind, Nasty Plot, Focus Energy, Detect, Laser Focus, Substitute, Taunt.

#### Hitmondo

**Sumo Wall Pokémon** · **6′03″ (1.9 m)** · **680.0 lb (308.4 kg)**

Inspired by sumo wrestling and E. Honda. Keep the topknot, broad planted stance, mawashi and open-palm shove from the approved concept.

> Rooted to the ground like an immovable boulder, it absorbs relentless attacks without flinching. It clears the ring by hurling opponents backward with open-palm thrusts.

- **Abilities:** Stoic Mind (custom; immune to Psychic-type moves); Thick Fat (halves Fire- and Ice-type damage); hidden ability Heavy Metal (doubles weight).
- **Attacks:** Body Press, Heavy Slam, Circle Throw, Arm Thrust, Force Palm, Seismic Toss, Heat Crash.
- **Defence and utility:** Protect, Detect, Barrier, Iron Defense, Reflect, Light Screen, Toxic, Yawn, Slack Off, Whirlwind, Roar, Stealth Rock, Spikes.
- **Move Reminder:** Leech Seed (throws seeds hidden in its mawashi), Counter, Mirror Coat.

These are design entries, not implemented species. Exact learn levels and engine support for the listed moves and abilities are not verified.
