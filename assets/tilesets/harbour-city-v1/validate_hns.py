"""Validate native HNS pack, including byte agreement against supplied actual gbagfx."""
from pathlib import Path
from PIL import Image
import argparse, collections, hashlib, json, struct, subprocess, tempfile, numpy as np
root=Path(__file__).resolve().parent
bank=root/'data/tilesets/secondary/opal_harbour_city_v1'
arg=argparse.ArgumentParser();arg.add_argument('--gbagfx',type=Path,required=True);arg.add_argument('--installer-verified',action='store_true',help='Record that the separate installer dry-run/apply/idempotence check was performed');args=arg.parse_args()
gfx=args.gbagfx.resolve()
a=np.asarray(Image.open(bank/'tiles.png'))
assert a.shape==(192,128) and Image.open(bank/'tiles.png').mode=='P' and np.max(a)<16
assert (bank/'tiles.png').read_bytes()[24]==4 # PNG IHDR bit depth
raw=[a[i//16*8:i//16*8+8,i%16*8:i%16*8+8] for i in range(384)]
expected=bytes(int(x)|int(y)<<4 for tile in raw for line in tile for x,y in zip(line[::2],line[1::2]))
assert len(expected)==12288
native=(bank/'metatiles.bin').read_bytes();attrs=(bank/'metatile_attributes.bin').read_bytes()
meta=json.loads((bank/'metatiles.json').read_text());parts=json.loads((bank/'structures.json').read_text())
assert len(meta)==290 and len(native)==16*len(meta) and len(attrs)==2*len(meta)
words=[struct.unpack_from('<8H',native,i*16) for i in range(len(meta))]
used={w&1023 for wlist in words for w in wlist}
assert min(used)==640 and max(used)<1024 and len(used)==384
for i,(entry,ws) in enumerate(zip(meta,words)):
 assert int(entry['id'],16)==640+i
 assert struct.unpack_from('<H',attrs,2*i)[0]==entry['behavior']|(entry['layer']<<12)
 assert all(640<=w&1023<1024 and 7<=w>>12<=12 for w in ws)
# The packed upper layer must decode to exactly each original 4-bit indexed sprite cell.
def decode(wlist):
 tile=np.zeros((16,16),np.uint8)
 for w,(x,y) in zip(wlist,((0,0),(8,0),(0,8),(8,8))):
  t=raw[(w&1023)-640]
  if w&0x400:t=np.fliplr(t)
  if w&0x800:t=np.flipud(t)
  tile[y:y+8,x:x+8]=t
 return tile
source_checks=0
for i,e in enumerate(meta):
 if 'source_art' not in e:continue
 art=Image.open(root/e['source_art']);assert art.mode=='P' and np.max(np.asarray(art))<=15
 s=np.asarray(art);x=e['x']*16;y=e['y']*16
 assert np.array_equal(decode(words[i][4:]),s[y:y+16,x:x+16]),e
 source_checks+=1
masks={m for m in range(256) if all(not(m&b) or m&a==a for b,a in [(16,3),(32,6),(64,12),(128,9)])}
assert len(masks)==47
auto=json.loads((bank/'autotiles.json').read_text())['families']
for family,ids in auto.items():
 assert {int(k) for k in ids}==masks and len(set(ids.values()))==47
 assert len({decode(words[v-640][:4]).tobytes() for v in ids.values()})==47
 assert all(meta[v-640]['mask']==int(k) and meta[v-640]['asset']==family for k,v in ids.items())
bridge=parts['harbour_footbridge']
assert bridge['width']==12 and bridge['height']==7
for y in (3,4):
 for x in range(12):
  i=bridge['cells'][y][x]-640;entry=meta[i]
  assert entry['walkable'] and entry['collision']==0 and entry['behavior']==0 and entry['layer']==1
  assert np.all(decode(words[i][4:])>0) # actual full pedestrian surface
hall=parts['sail_hall'];assert hall['width']==8 and hall['height']==6 and hall['walkable_cells']==[[4,5],[4,4]]
assert np.asarray(Image.open(root/'sprites/sail_hall.png'))[64:80,64:80].shape==(16,16)
ex=json.loads((root/'previews/example_layout.json').read_text())
flat=np.fromfile(root/'previews/example_map.bin',dtype='<u2').reshape(ex['height'],ex['width'])
assert np.array_equal(flat&1023,ex['metatile_ids'])
assert np.array_equal((flat>>10)&3,ex['collision'])
assert np.array_equal(flat>>12,ex['elevation'])
# Street-free footbridge route in both crossing rows, elevation 3, normal behavior.
for y in (9,10):
 assert all(ex['collision'][y][x]==0 and ex['elevation'][y][x]==3 for x in range(9,25))
# Verify default binary conversions against H&S gbagfx, not just PNG dimensions.
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp);out=tmp/'tiles.4bpp'
 subprocess.run([str(gfx),str(bank/'tiles.png'),str(out)],check=True)
 assert out.read_bytes()==expected
 for i in range(13):
  f=bank/'palettes'/f'{i:02}.pal'
  pal=[tuple(map(int,l.split())) for l in f.read_text().splitlines()[3:]]
  assert len(pal)==16
  out=tmp/(str(i)+'.gbapal')
  subprocess.run([str(gfx),str(f),str(out)],check=True)
  expected_pal=b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in pal)
  assert out.read_bytes()==expected_pal
result=dict(
 status='PASS',hns_ref='167aa6d537b109bb229c231ddce4616974c4da71',
 raw_tile_patterns=len(used),raw_tile_capacity=384,metatiles=len(meta),metatile_capacity=384,
 secondary_palette_slots=[7,8,9,10,11,12],png_size=[128,192],png_bit_depth=4,
 native_gbagfx_bytes=len(expected),native_gbagfx_equal_to_independent_encoder=True,
 bgr555_palettes_validated=13,source_sprite_metatile_roundtrips=source_checks,
 terrain_masks={k:len(v) for k,v in auto.items()},fully_unique_masks=True,
 checked_two_contiguous_16px_bridge_walk_rows=True,hall_entrance_aligned_16px=True,
 sample_map_width=ex['width'],sample_map_height=ex['height'],sample_map_binary_roundtrip=True,
 graphics_sha256=hashlib.sha256((bank/'tiles.png').read_bytes()).hexdigest(),
 metatiles_sha256=hashlib.sha256(native).hexdigest(),
 attributes_sha256=hashlib.sha256(attrs).hexdigest(),
 installer_dry_run_and_idempotent_apply_on_pinned_source_headers=args.installer_verified,
 emulator_tested=False,rom_build_tested=False)
(root/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
