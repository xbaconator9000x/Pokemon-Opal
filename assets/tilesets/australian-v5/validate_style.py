"""Full native format and version-continuity validation. Requires the previous pack and pinned gbagfx."""
from pathlib import Path
from PIL import Image
import json,numpy as np,struct,subprocess,tempfile,hashlib,argparse
from collections import Counter
BASE=640
def readpal(p):return [tuple(map(int,v.split())) for v in p.read_text().splitlines()[3:]]
def split_raw(a):return [a[(i//16)*8:(i//16)*8+8,(i%16)*8:(i%16)*8+8].copy() for i in range(384)]
def a_sprite(root,e):return np.asarray(Image.open(root/e['source_art']))
def stats(im):
 a=np.asarray(im);m=a!=0
 adj=((m[:,1:]&m[:,:-1]).sum()+(m[1:,:]&m[:-1,:]).sum())
 dif=((m[:,1:]&m[:,:-1]&(a[:,1:]!=a[:,:-1])).sum()+(m[1:,:]&m[:-1,:]&(a[1:,:]!=a[:-1,:])).sum())
 return dict(opaque_colors=int(len(set(a[m]))),internal_color_transition_percent=round(100*float(dif)/int(adj),1))
def validate(root,old,gfx,install_verified):
 reports={};detail={}
 for newbank in sorted((root/'data/tilesets/secondary').iterdir()):
  oldbank=old/'data/tilesets/secondary'/newbank.name.replace('_v5','_v4').replace('_v2','_v1')
  newmeta=json.loads((newbank/'metatiles.json').read_text());oldmeta=json.loads((oldbank/'metatiles.json').read_text())
  assert len(newmeta)==len(oldmeta)
  before=(oldbank/'metatiles.bin').read_bytes();after=(newbank/'metatiles.bin').read_bytes()
  assert len(after)==len(newmeta)*16==len(before)
  assert (newbank/'metatile_attributes.bin').read_bytes()==(oldbank/'metatile_attributes.bin').read_bytes()
  assert json.loads((newbank/'autotiles.json').read_text())==json.loads((oldbank/'autotiles.json').read_text())
  if (newbank/'structures.json').exists():assert json.loads((newbank/'structures.json').read_text())==json.loads((oldbank/'structures.json').read_text())
  png=Image.open(newbank/'tiles.png');assert png.size==(128,192) and png.mode=='P' and (newbank/'tiles.png').read_bytes()[24]==4
  raw=split_raw(np.asarray(png));oldraw=split_raw(np.asarray(Image.open(oldbank/'tiles.png')))
  ws=[struct.unpack_from('<8H',after,i*16) for i in range(len(newmeta))]
  used={w&1023 for words in ws for w in words if w&1023>=BASE}
  assert all(w&1023<1024 and w>>12<=12 for words in ws for w in words)
  targets=0;unchanged=0;protected=set();seen=set();changed_pal={}
  pp=[readpal(newbank/'palettes'/f'{i:02}.pal') for i in range(13)]
  oldpp=[readpal(oldbank/'palettes'/f'{i:02}.pal') for i in range(13)]
  for pi in range(13):
   diff=[i for i,(a,b) in enumerate(zip(pp[pi],oldpp[pi])) if a!=b]
   if diff:changed_pal[pi]=diff
  for i,(e,prev) in enumerate(zip(newmeta,oldmeta)):
   assert e['id']==prev['id']==f'0x{BASE+i:03X}' and {k:v for k,v in e.items() if k!='source_art'}=={k:v for k,v in prev.items() if k!='source_art'}
   w=ws[i];o=struct.unpack_from('<8H',before,i*16)
   n=4 if 'source_art' in e else 8
   assert w[:n]==o[:n]
   protected.update((v&1023)-BASE for v in o[:n] if v&1023>=BASE)
   if n==8:unchanged+=1;continue
   targets+=1
   a=np.zeros((16,16),np.uint8)
   for v,(x,y) in zip(w[4:],((0,0),(8,0),(0,8),(8,8))):
    assert v&1023>=BASE
    r=raw[(v&1023)-BASE]
    if v&0x400:r=np.fliplr(r)
    if v&0x800:r=np.flipud(r)
    a[y:y+8,x:x+8]=r
   img=Image.open(root/e['source_art']);sprite=np.asarray(img);x=e['x']*16;y=e['y']*16
   assert np.array_equal(sprite[y:y+16,x:x+16],a)
   pi=w[4]>>12;ip=img.getpalette()
   for c in set(a.ravel())-{0}:
    assert tuple(v>>3 for v in ip[3*c:3*c+3])==tuple(v>>3 for v in pp[pi][c]),(newbank,e,c)
   if e['source_art'] not in seen:
    seen.add(e['source_art']);oldimg=Image.open(old/prev['source_art'])
    assert img.size==oldimg.size and img.mode=='P' and img.info.get('transparency')==0
    detail[newbank.name+'/'+Path(e['source_art']).name]={'before':stats(oldimg),'after':stats(img),'native_size':list(img.size)}
  assert all(np.array_equal(raw[i],oldraw[i]) for i in protected)
  # The earlier V4 has exactly unchanged terrain colours; harbour has a narrowly scoped recolour.
  if 'harbour' in newbank.name:
   assert changed_pal.get(7)==[10,11] and changed_pal.get(10)==[6,9]
   assert set(changed_pal)<= {7,8,9,10,11,12}
  else:assert set(changed_pal)<={7,8} if 'country' in newbank.name else not changed_pal
  expected=bytes(int(x)|int(y)<<4 for tile in raw for line in tile for x,y in zip(line[::2],line[1::2]))
  with tempfile.TemporaryDirectory() as td:
   dest=Path(td)/'tiles.4bpp';subprocess.run([str(gfx),str(newbank/'tiles.png'),str(dest)],check=True);assert dest.read_bytes()==expected and len(expected)==12288
   for pi in range(13):
    f=newbank/'palettes'/f'{pi:02}.pal';dst=Path(td)/f'{pi:02}.gbapal';subprocess.run([str(gfx),str(f),str(dst)],check=True)
    assert dst.read_bytes()==b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in pp[pi])
  auto=json.loads((newbank/'autotiles.json').read_text())['families'];assert all(len(v)==47 for v in auto.values())
  reports[newbank.name]={'metatiles':len(newmeta),'sprite_metatiles_validated':targets,'non_sprite_metatile_words_unchanged':unchanged,'protected_raw_patterns_identical':len(protected),'referenced_secondary_patterns':len(used),'secondary_pattern_capacity':384,'terrain_masks':sum(map(len,auto.values())),'palette_indices_changed':changed_pal,'native_gbagfx_4bpp_bytes':12288,'native_palette_conversions_matched':13,'gbagfx_byte_equal_to_independent_pack':True,'all_metatile_ids_attributes_and_autotile_mappings_unchanged':True}
 # Original example map layouts retain the same numeric ID, collision and elevation arrays.
 layouts=0
 for path in (root/'previews').glob('*.json'):
  before=old/'previews'/path.name
  if not before.exists():continue
  a=json.loads(path.read_text());b=json.loads(before.read_text())
  for k in ('metatile_ids','collision','elevation'):
   if k in a:assert a[k]==b[k]
  layouts+=1
 if (root/'previews/example_map.bin').exists():assert (root/'previews/example_map.bin').read_bytes()==(old/'previews/example_map.bin').read_bytes()
 result=dict(status='PASS',hns_ref='167aa6d537b109bb229c231ddce4616974c4da71',banks=reports,detail_metrics=detail,layouts_unchanged=layouts,installer_verified=install_verified,rom_build_tested=False,emulator_tested=False)
 (root/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
 print(root.name, 'validated', sum(x['metatiles'] for x in reports.values()), 'metatiles,',sum(x['terrain_masks'] for x in reports.values()),'terrain masks; art metrics:')
 for k,v in detail.items():
  if any(n in k for n in ('queenslander','sail_hall','harbour_ferry','harbour_footbridge','rainwater_tank')):print(k,v)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('root',type=Path);ap.add_argument('previous',type=Path);ap.add_argument('--gbagfx',type=Path,required=True);ap.add_argument('--installer-verified',action='store_true');x=ap.parse_args()
 validate(x.root.resolve(),x.previous.resolve(),x.gbagfx.resolve(),x.installer_verified)
