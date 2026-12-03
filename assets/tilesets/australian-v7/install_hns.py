"""Opt-in installer for the H&S 2.0.6 hns-layout source tree. Does not edit maps."""
from pathlib import Path
import argparse, shutil, json, re
ROOT=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('checkout',type=Path);p.add_argument('--apply',action='store_true');a=p.parse_args()
h=a.checkout.resolve()
banks=sorted((ROOT/'data/tilesets/secondary').iterdir())
files={x:h/x for x in ('src/data/tilesets/graphics.h','src/data/tilesets/metatiles.h','src/data/tilesets/headers.h','include/tilesets.h')}
for f in files.values():
 if not f.is_file():raise SystemExit(f'Missing source: {f}')
field=(h/'include/fieldmap.h').read_text()
defs={k:[int(x) for x in re.findall(r'^#define\s+'+k+r'\s+(\d+)',field,re.M)] for k in ('NUM_TILES_IN_PRIMARY','NUM_METATILES_IN_PRIMARY','NUM_PALS_IN_PRIMARY')}
# last occurrence is active define in the pinned H&S source; the others are documentation in a block comment.
assert [v[-1] for v in defs.values()]==[640,640,7], 'Unexpected active split; restore HNS split before installing'
primary=h/'data/tilesets/primary/johto_general_hns'
assert (primary/'tiles.png').is_file()
import hashlib
for fn,expected in json.loads((ROOT/'primary_reference_sha256.json').read_text()).items():
 if hashlib.sha256((primary/fn).read_bytes()).hexdigest()!=expected:raise SystemExit(f'Primary reference {fn} differs; inspect base tile IDs and palettes before installing.')
start='// BEGIN OPAL AUSTRALIAN TILESETS V7';end='// END OPAL AUSTRALIAN TILESETS V7'
add={n:[] for n in files}
for b in banks:
 n='Opal_'+''.join(x.title() for x in b.name.removeprefix('opal_').split('_'))+'_Hns';rel=f'data/tilesets/secondary/{b.name}'
 add['src/data/tilesets/graphics.h']+= [f'const u32 gTilesetTiles_{n}[] = INCBIN_U32("{rel}/tiles.4bpp.fastSmol");',f'const u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{']+[f'    INCBIN_U16("{rel}/palettes/{j:02}.gbapal"),' for j in range(13)]+['};','']
 add['src/data/tilesets/metatiles.h'] += [f'const u16 gMetatiles_{n}[] = INCBIN_U16("{rel}/metatiles.bin");',f'const u16 gMetatileAttributes_{n}[] = INCBIN_U16("{rel}/metatile_attributes.bin");','']
 add['src/data/tilesets/headers.h'] += [f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = TRUE,\n    .isSecondary = TRUE,\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = NULL,\n}};','']
 add['include/tilesets.h'] += [f'extern const struct Tileset gTileset_{n};']
 target=h/rel
 if target.exists():
  for s in b.rglob('*'):
   if s.is_file() and (not (target/s.relative_to(b)).is_file() or (target/s.relative_to(b)).read_bytes()!=s.read_bytes()):
    raise SystemExit(f'Existing non-identical tileset directory: {target}; not overwriting')
plan={}
for n,f in files.items():
 text=f.read_text();block=start+'\n'+'\n'.join(add[n])+'\n'+end+'\n'
 if start in text:
  if block not in text:raise SystemExit(f'Existing custom source block differs: {n}')
  continue
 # The three data headers end in the HNS/FRLG conditional and the public header in its include guard.
 pos=text.rfind('#endif')
 if pos<0:raise SystemExit(f'Unexpected header format: {n}')
 if n!='include/tilesets.h' and 'IS_FRLG || IS_HNS' not in text[pos:]:raise SystemExit(f'Unexpected HNS conditional: {n}')
 plan[f]=text[:pos]+block+'\n'+text[pos:]
print(f'{len(banks)} secondary banks; {len(plan)} header updates; no existing maps modified.')
if not a.apply:
 print('Dry run only. Pass --apply to install into a clean working tree.');raise SystemExit
for b in banks:
 target=h/'data/tilesets/secondary'/b.name
 if not target.exists():shutil.copytree(b,target)
for f,new in plan.items():f.write_text(new)
print('Installed. Create new layouts using gTileset_Johto_General_Hns and one new secondary; set layout_version=hns.')
