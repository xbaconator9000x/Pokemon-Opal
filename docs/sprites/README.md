# Gondara sprite handoff · v1

Target the original GBA [pokemonHnS source, revision 751823a](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/README.md). This guide supersedes the expansion-specific technical assumptions in the earlier project notes. Keep approved silhouettes, sources and historic packs intact. Work in a new draft directory. Commit original art and review outputs only. Keep upstream fixtures, ROMs and saves local.

For new Pokémon views from an approved battle front, start with the [front-only sprite workflow](FRONT_ONLY_WORKFLOW.md). Use the format and runtime gates below regardless of generation method.

| Asset | Input and registration | Review at native size |
|---|---|---|
| Battle | 64×64 still front, 64×128 animated front stacked vertically, 64×64 back. Match the species' indexed normal and shiny palettes across the views. [Includes](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/src/data/graphics/pokemon.h), [animated fronts](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/src/anim_mon_front_pics.c) | Read the silhouette and held details at 1×. The player-side back should fill the foreground and crop naturally through the lower edge. Check composition beside an opponent in battle. |
| Party | 32×64 strip with two 32×32 frames. Use one of the three actual shared palettes, indices 0–2, and set the species table entry. [Palette selection](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/src/pokemon_icon.c), [palette files](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/graphics/pokemon/icon_palettes/icon_palette_0.pal) | Check that the eye, beak and leaves stay distinct against the party background in both frames. Record any palette remapping. |
| Follower | Standard birds use six 32×32 cells across. South idle/step, north idle/step, west idle/step. East mirrors west. Native conversion uses 4×4-tile metatiles. Dynamic followers ordinarily load the species battle palettes. [Conversion](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/spritesheet_rules.mk), [frame tables](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/src/data/object_events/object_event_pic_tables.h), [registration](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/src/data/object_events/object_event_graphics_info_followers.h), [animation](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/src/data/object_events/object_event_anims.h), [palette loader](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/src/event_object_movement.c) | Compare crown, back, beak direction, near/far feet and planted contact. Check idle and moving separately. An airborne form can bob. |
| Footprint | An upstream 16×16 1bpp example is [Spearow's footprint](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/graphics/pokemon/spearow/footprint.png). Record the selected species entry or leave integration open. | Confirm shape and contrast where displayed. |

## Follower reference index

Open each linked image locally with nearest-neighbour scaling. The last nonzero row is 30 in every frame of these four sheets, counting from zero. This is a comparison anchor for grounded birds.

- [Spearow](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/graphics/object_events/pics/pokemon/spearow.png) shows head and beak orientation on a compact six-cell body.
- [Pidgey](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/graphics/object_events/pics/pokemon/pidgey.png) shows small grounded footfalls and the crown in side view.
- [Taillow](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/graphics/object_events/pics/pokemon/taillow.png) shows how the long tail reads in a small lateral silhouette.
- [Farfetch’d](https://github.com/PokemonHnS-Development/pokemonHnS/blob/751823abaf677020bcd72c45fe3e7cb2b8a576e4/graphics/object_events/pics/pokemon/farfetchd.png) shows a heavier stance and an asymmetric prop. Its eight cells use FollowingSpecial. Inspect its own animation mapping before adapting an asymmetric design.

## Handoff and acceptance

1. Record the baseline archive identity, target commit, asset paths, palette selection and SHA of the candidate. Compare at native size before editing. Keep form and mechanic decisions separate.
2. Run the format gate against the pinned checkout. Record failures per form. Check dimensions, index 0, palette compatibility and native tile bytes. A missing input or importer result keeps the gate open.
3. Review both battle fronts, back crop, both icon poses, all follower facings, native and integer zoom, and normal/shiny colour readability. Look for foot sliding against a fixed floor line. After two visually ambiguous revisions, save both and ask for art direction.
4. Build in a disposable engine checkout. Record the ROM hash, build command, emulator version, map and test slot. In an indoor room with a player, doorway and furniture, idle in each direction, walk at least two tiles, stop and restart, turn at the furniture, overlap the player, then cross and return through the door. Capture the feet, sorting, shadow, clipping and palette before/after the transition. Test grounded and airborne forms separately.
5. Report format, visual review and emulator outcomes independently. A renderer can preview the gait. Emulator acceptance requires a capture from the candidate build. Leave unfinished checks open.

## First-pass kookaburra pilot

The [four-form candidate archive](../../drafts/sprites/kookaburra-v5/candidate.zip) contains native inputs and uncompressed converter outputs. It derives from Gondara Grass Starter V4, archive SHA-256 `98c01946c2bf4539bb708737882ac4af32048fcff6e8a3d483688cc4710165fe`. Each directory contains the still front, animated front, back, shared-palette icon, follower, shiny previews, JASC and hardware battle palettes and icon slot. Thick Fat identifies the chunky grounded final design. This pilot changes artwork only.

With Python 3, Pillow, a C compiler, libpng and zlib installed, run from this repository:

```sh
git clone https://github.com/PokemonHnS-Development/pokemonHnS.git ../pokemonHnS
git -C ../pokemonHnS checkout --detach 751823abaf677020bcd72c45fe3e7cb2b8a576e4
make -C ../pokemonHnS/tools/gbagfx
unzip drafts/sprites/kookaburra-v5/candidate.zip -d /tmp/gondara-kookaburra-v5
for form in stage_1 stage_2 stage_3 stage_3_snag; do
  python3 tools/sprites/validate.py ../pokemonHnS "/tmp/gondara-kookaburra-v5/$form" || exit 1
done
```

For another standard six-frame species, use the same per-form filenames and run the validator on its directory. When testing a temporary Spearow slot, copy front, anim_front, back and icon PNGs and both .pal files to graphics/pokemon/spearow/. Copy follower.png to graphics/object_events/pics/pokemon/spearow.png. Set the test species' gMonIconPaletteIndices entry to the recorded slot. Build from a clean disposable checkout for each candidate. The engine reads the normal indexed graphics and swaps palettes for shiny encounters. JASC input requires CRLF on this importer.

![Native and enlarged original follower poses](kookaburra-review.png)

**Format passed for all four forms.** Five indexed sheets plus two hardware palettes per form matched the source converter. The follower also matched the species-specific metatile make rule. Replacing a follower binary with 3072 zero bytes caused the validator to fail. All icons use shared slot 1. Normal and shiny followers use identical geometry. Grounded sheets moved three rows down from V4 while the airborne final retained its original height and motion.

**Art review remains open.** At 1× the first stage reads as a compact bird with an occluded far leg. The second stage has a narrow, upright side pose and limited room for foot separation. Its west step now retains a rear toe. Snag shows a broad belly, short stance and alternating contact. Native review supports the ground shift. Inspect the stage-two perspective and Snag waddle in motion before further pixel edits. Shared-palette icons lose some leaf and petal colour separation. The small-stage back views still need an in-battle check for foreground scale.

**First-pass runtime status (superseded below).** Local conversion, fixture staging and a synthetic indoor loop were exercised. The ROM build requires the ARM toolchain; there is no emulator capture. Run the indoor sequence above for each form, then inspect battle backs and party icons. Keep footprints open until a species registration selects one.

## Second pass and real indoor test

The [second candidate](../../drafts/sprites/kookaburra-v5/indoor-r2.zip) preserves the initial archive. The only art changes since the first candidate affect the west step of stage two and Snag and its mirrored east pose. Archive SHA-256: `6be5e9af92a30041d727a551eca8df841147f3f2b52591ac4529c9647ccb1b79`.

![Side-by-side native poses and enlarged gait, V4 through second pass](kookaburra-gait-r2.gif)

The first preview used a custom timeline for stopping and walking. For judging a stride, play the four walking commands 0,1,1,0 at six VBlanks per command (about 100 ms), including the repeated pose across the loop boundary. Use a clean fixture checkout for reference measurements. Check both lateral poses against a grounded bird with the same animation table. Farfetch’d uses a different table. Treat a detached contact pixel as a drawing defect. A foot can be hidden behind the body.

Stage two's first west step had an unsupported toe at (16,30). Snag's contact split into two clusters. The second pass plants a contiguous three-pixel stage-two foot, moving from columns 13–15 to 15–17. Snag's four-pixel foot moves from 12–15 to 14–17. Pidgey and Spearow also move contact two pixels while retaining a stable upper body. Stage two still reads upright; Snag's weight comes primarily from the wider trunk and short foot travel. The art decision is whether that amount of weight transfer is sufficient.

Run the format gate on each extracted directory, then run `python3 tools/sprites/check_gait.py CLEAN_HNS FORM` for stage two and Snag. The gate measures contact and checks the pinned source cadence. A human still reviews the crown, leg occlusion and apparent weight.

**Observed in mGBA 0.10.5.** All four forms traversed the first floor of the New Bark player house, walked west, east, north and south, paused and restarted beside the dining furniture, exited to town, and followed the player back across the threshold. All four reappeared after each transition. No persistent clipping was visible in the recorded route. The north/south poses overlap the player closely on adjacent tiles. Battle framing, the party UI, shiny variants across maps and map-specific sorting outside this route remain open.

### Repeat the private runtime fixture

Use a fresh disposable working directory containing a clean checkout named `hns` at the pinned revision. Extract the second candidate into `pilot-r2`. Run the [fixture setup](../../tools/sprites/setup_indoor_fixture.py) from that directory. The test slots are Pidgey, Spearow, Taillow and Hoothoot in stage order. Each uses the standard follower table. All seven compiled graphics/palette outputs for each slot matched the corresponding candidate bytes.

Build the checkout with `make -C hns -j8 modern`. The verified setup used Debian trixie packages gcc-arm-none-eabi 14.2.1, binutils-arm-none-eabi 2.44, newlib 4.5 and libretro-mgba 0.10.5. When using a scratch package root, put its usr/bin on PATH, set C_INCLUDE_PATH to its usr/include/newlib, and pass LIBPATH with -L entries for usr/lib/arm-none-eabi/newlib/thumb/nofp and the directory returned by `arm-none-eabi-gcc -mthumb -print-file-name=libgcc.a`. With static libpng 1.6.54, build both tools/gbagfx and tools/rsfont first using `make -C TOOL_DIR LIBS='-lpng -lz -lm'` and PKG_CONFIG_PATH pointing to the libpng installation. The private test ROM SHA-256 was `bff31d0b1506216965be9e12e5e3fb1bb733f71679611c12ff28fc1a9c183a46`.

Use Python, Pillow and NumPy for the [mGBA capture driver](../../tools/sprites/capture_indoor.py). Set MGBA_CORE to the path to mgba_libretro.so. From the disposable directory, run the following for each stage name, substituting the path to the driver:

```sh
python3 /path/to/capture_indoor.py stage_2 left=36 idle=18 right=36 idle=18 up=36 idle=18 down=36 idle=18 down=56 idle=90 down=36 idle=18 up=62 idle=90 up=36 idle=18
```

The driver starts each form from a fresh boot, selects its slot, and records the emulator framebuffer. Counts are emulated frames. Keep the resulting captures private. Only the original-art gait comparison is included here.

## Model and emulator defaults

- Default to **GPT-6 Sol (6.0), Standard** for new Gondara sprite Work/Codex tasks and visual reviews. Prefer it to 6.2 Sol for this project. If 6.0 Sol is unavailable, report the substitute; use Standard 6.2 Sol rather than silently escalating to Astra. Do not use Astra without explicit approval.
- Use scripts as the source of truth for repeatable checks. A lighter model such as Luna can run deterministic steps only if the selected workspace passes the same preflight. Do not assume emulator availability from the model name.
- Reuse the pinned Heart & Soul checkout and working disposable mGBA environment when possible. At the start of each task, record the target SHA, build toolchain and emulator/core availability, then confirm the capture driver can boot and return a framebuffer. If this fails, identify the missing dependency or workspace before blaming the model. Do not substitute a synthetic preview for emulator evidence.
- Record the model, speed, workspace, validated commit and unresolved checks in the handoff. Escalate only a specific blocker; don't redo checks whose input files and tools have not changed.
- If the workspace cannot run the emulator after preflight, use a bounded GitHub Actions run on the draft branch as the fallback. Pin the engine and emulator, reuse the same test fixture and pass criteria, and link the run and exact SHA. Keep ROMs, saves and upstream graphics out of published artifacts; report the test outcome and review permitted captures privately. Do not use paid capacity or start an unbounded retry loop.

## Battle and party acceptance · 6 December 2026

The second candidate's art pixels are unchanged. The original GBA source uses species-specific front coordinates, back coordinates and enemy elevation in addition to the PNG canvas. A disposable four-slot fixture used the [recorded registration values](../../drafts/sprites/kookaburra-v5/battle-registration-r3.json) and built with the pinned engine. The private test ROM SHA-256 was `8b329c5a930179000d0e5ef53cc7bb6b20d1e6457e4408b1f24d1a935e4f543e`. The earlier battle fixture bypassed normal option initialization and produced a false blue palette. Setting shiny chance and colour options to the standard zero values restored the normal and shiny battle palettes.

Actual mGBA 0.10.5 captures show opponent fronts and player backs for all four forms in normal and shiny. Stage one and two backs crop through the dialog edge and show the head, shoulder and leaf cape at an appropriate foreground scale. The airborne final has a larger, elevated opponent stance. Snag has a grounded broad belly and a close foreground back. The comparison controls were unmodified Natu, Farfetch'd, Swellow and Noctowl. A 1× review found no concrete battle pixel defect requiring a redraw. The chosen test registration belongs with eventual species integration and has not been added to production tables.

Two front poses were pixel matched from live frames for stage one, the airborne final and Snag, in both palettes. Stage two's first pose and back were pixel matched. Its second front pose is present in the native two-frame strip and importer output, but an exact match in the sampled battle frames was not established. Snag's back is visibly present in both captures, although the exact pixel match failed because the frame overlaps the dialog and battler UI. These two checks remain open for a targeted frame trace. The party screen showed the four icons with shared palette slot 1 in both normal and shiny parties. The game uses one icon palette for both.

Private review images are saved as `Gondara-battle-mGBA-r3.png` (Library `libfile_faf8931865f4819182e22bd58a17a0d9`) and `Gondara-party-mGBA-r3.png` (Library `libfile_c1f0ee60c2d88191b63f147d6a63bc9a`). These captures contain upstream control art, so keep them in private Library rather than the repository. The reusable [battle capture script](../../tools/sprites/capture_indoor.py) can launch the test ROM, but this fixture's battle shortcut is local to the disposable checkout.

## Follower clearance and draw order (required)

A follower must not slice through the player, hide them on a turn, or lose parts of its silhouette to the wrong layer. Prioritize east/west clearance, including starts, stops, corners and immediate reversals. A natural north/south overlap is fine if the player remains readable and the foreground/background order makes sense. Correct movement spacing and draw order before shrinking approved art.

For oversized floating followers such as Opalith, give elevated features (for example upper shards) the engine's foreground priority where they should clear a roof. Keep the lower body at normal world depth. Town-name banners and menus stay above the sprite, and intentionally foreground scenery still occludes where appropriate. Do not put the whole sprite above the map or player to hide a clipping bug.

At native size in mGBA, replay all four directions, tight 90° turns and 180° reversals in open space and beside roofs or other foreground objects. Check consecutive frames for the worst moment, not just the stopped pose. Test indoors and through doorways where the follower is supported; verify expected hide/reappear behavior for outdoor-only oversized followers. Record player visibility, intentional occlusion and any unexplained cutoff separately. A failed check blocks promotion even if the art converts and builds.

## Native-scale visual gate for follower art

Name the exact pinned engine reference and inspect its facing, body angle, size relative to the player, limb attachment and ground contact. Draw and review one pose at native 1× alongside the stock pose and a player frame before making walk frames. Reject an upright, bulky, detached or ambiguous silhouette internally; revise that pose before animation. Then inspect both animation frames for every supported facing at 1× and zoomed, including planted and lifted feet, tail continuity, and palette changes. Record the art judgment separately from indexed/importer checks and actual emulator captures. A successful conversion or build does not establish visual acceptance; an occluded game frame cannot prove facial detail. Keep stock comparators and ROM captures private when their rights do not permit public commit.
