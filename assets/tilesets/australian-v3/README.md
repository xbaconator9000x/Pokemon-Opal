# Pokémon Opal — Australian outdoor tilesets V3 (art revision)

## View before importing
- `previews/V3_native_art.png` — actual indexed game-resolution art, enlarged 2× without interpolation.
- `previews/V3_in_context.png` — the same V2 demonstration layouts rendered from native H&S 2.0.6 tile references and the new V3 secondary graphics.
- Separate original sprite PNGs in `sprites/<bank>/`, 4-bit indexed with palette index 0 transparent.
- `previews/V3_corner_proof.png` and the 47-shape catalogs are the unchanged V2 terrain transition proof.

V3 replaces the weak procedural V2 vegetation and building art with original image-generated designs converted to native indexed pixels. Every one of the original 530 metatile IDs remains in its original position, including all 329 terrain transition tiles. All non-target metatile words, terrain palette slots, autotile lookup tables and metatile attributes are identical to V2. The V2 archive and original source files remain in the repository.

| New native artwork | Dimensions (pixels) |
|---|---|
| Ghost gum | 32 × 48 |
| River red gum | 48 × 48 |
| Golden wattle | 32 × 32 |
| Grass tree | 32 × 32 |
| Spinifex / native tussock / coastal grass | 16 × 16 |
| Bottlebrush | 16 × 16 |
| Pandanus | 32 × 32 |
| Queenslander | 64 × 64 |
| Galvanised rainwater tank | 16 × 32 |

Different banks may reuse a silhouette with a regional palette. The house occupies exactly the same 4×4 metatile footprint as V2; its metadata now identifies the whole assembly as `queenslander` with x/y coordinates. Original V2 terrain geometry is retained, including native H&S recoloured forest/cliff tiles; the stock coral overlays are unchanged.

## Native layout and install
- Compatible source: Heart & Soul 2.0.6 (non-RRPM HNS layout), upstream commit `167aa6d537b109bb229c231ddce4616974c4da71` with `gTileset_Johto_General_Hns` primary. The pinned graphics and palette hashes are provided.
- Each secondary uses a 128×192 4-bit indexed PNG with at most 384 hardware tile indices, 13 JASC palettes (primary 0–6; secondary 7–12), little-endian native metatile words and preserved attributes.
- `python install_hns.py /path/to/pokehns-expansion` plans registration. Add `--apply` to add V3 bank definitions alongside V2. No maps or V2 files are overwritten.
- Select primary `gTileset_Johto_General_Hns` and one of `gTileset_Opal_BushlandV3_Hns`, `gTileset_Opal_RedCentreV3_Hns`, `gTileset_Opal_TropicalCoastV3_Hns`, `gTileset_Opal_CountryTownV3_Hns`. Because IDs are preserved, V2 maps can be tested with the corresponding V3 secondary simply by switching the bank.
- The mask tables have the same conventions as V2: N=1, E=2, S=4, W=8, NE=16, SE=32, SW=64, NW=128. Diagonal bits count only with both adjoining cardinals. Shoreline metatiles sit on the land side; water fill sits in water cells. The seven families are complete 47-mask sets. They are not automatically included in a particular Porymap smart-brush config.

## Validation and limitations
The image conversion uses integer pixel dimensions, binary transparency and a maximum of 15 nontransparent palette entries per sprite. All four native PNGs are verified as actual four-bit indexed PNGs. The primary source images and palette bytes match the previous pinned source hashes. The original V2 terrain word and palette values and full attribute bytes were compared directly; they are unchanged. Every family contains all 47 normalized masks. All graphic references and palettes stay within HNS bounds. See `validation.json` for native tile counts.

The new V3 graphics have not yet been tested in an emulator or Porymap; no actual collision/elevation, occlusion, custom animation, warp or playable map is supplied. V2 was tested through H&S's converter; the V3 revision was structurally validated but was not run through the native converter again in the recovered workspace.

## Art method
Original art was generated in two design sheets (Australian flora + Queenslander; river red gum + bottlebrush + rainwater tank), then exported by region into native 16-pixel-grid sprite dimensions, with hard pixel sampling and BGR555-compatible palette assignment. The indexed sprite exports are the editable native sources: the much larger design sheets are not required to use, review, or alter the pack.
