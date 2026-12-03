"""Repack source_art-backed metatile upper layers from indexed sprite PNGs.
Unchanged metatiles and lower layers keep exact original words and raw patterns;
palette slots referenced by those protected words must remain identical.
Works in place on a versioned native Opal pack. Requires Pillow and numpy.
"""
from pathlib import Path
import argparse,json,struct,collections
import numpy as np
from PIL import Image
BASE=640
def palread(p):return [tuple(map(int,v.split())) for v in p.read_text().splitlines()[3:]]
def palwrite(p,pal):p.write_text('JASC-PAL\n0100\n16\n'+'\n'.join(' '.join(map(str,c)) for c in pal)+'\n')
def spritepal(im):return [tuple(im.getpalette()[i:i+3]) for i in range(0,48,3)]
def bits(c):return tuple(x>>3 for x in c)
def split_raw(a):return [a[(i//16)*8:(i//16)*8+8,(i%16)*8:(i%16)*8+8].copy() for i in range(384)]
def word_decode(raw,word):
 a=raw[(word&1023)-BASE]
 if word&0x400:a=np.fliplr(a)
 if word&0x800:a=np.flipud(a)
 return a
def bank_repack(root,b):
 png=Image.open(b/'tiles.png');raw=split_raw(np.array(png));oldraw=[a.copy() for a in raw]
 m=json.loads((b/'metatiles.json').read_text());binary=(b/'metatiles.bin').read_bytes()
 words=[list(struct.unpack_from('<8H',binary,i*16)) for i in range(len(m))]
 oldwords=[w[:] for w in words]
 target=[i for i,e in enumerate(m) if 'source_art' in e];targets=set(target)
 protected_words=[w for i,ws in enumerate(words) for j,w in enumerate(ws) if i not in targets or j<4]
 protected={(w&1023)-BASE for w in protected_words if w&1023>=BASE}
 protected_pal={w>>12 for w in protected_words}
 desired={};imgs={};coverage=collections.defaultdict(set)
 for i in target:
  e=m[i];p=root/e['source_art'];img=Image.open(p);assert img.mode=='P'
  pi={w>>12 for w in words[i][4:]};assert len(pi)==1;pi=next(iter(pi))
  sp=spritepal(img)
  if pi in desired:assert [bits(x) for x in desired[pi]]==[bits(x) for x in sp],(b.name,p,pi)
  desired[pi]=sp;imgs[i]=np.array(img);coverage[p].add((e['x'],e['y']))
 for p,coords in coverage.items():
  a=np.array(Image.open(p))
  for y in range(a.shape[0]//16):
   for x in range(a.shape[1]//16):
    if (x,y) not in coords:assert not a[y*16:y*16+16,x*16:x*16+16].any(),(p,x,y,'art outside mapped cells')
 changed_pal=[]
 for pi,sp in desired.items():
  p=b/'palettes'/f'{pi:02}.pal';old=palread(p)
  if [bits(x) for x in sp]!=[bits(x) for x in old]:
   # index zero is transparent and visually irrelevant but do not change protected slots.
   assert pi not in protected_pal or [bits(x) for x in sp[1:]]==[bits(x) for x in old[1:]],(b.name,pi,'protected palette changed')
   if pi not in protected_pal:palwrite(p,sp);changed_pal.append(pi)
 # Pattern allocation uses both existing protected patterns and supported H/V flips.
 used=set(protected);lookup={}
 for idx in sorted(protected):lookup.setdefault(raw[idx].tobytes(),idx)
 available=iter([i for i in range(384) if i not in protected])
 def alloc(a):
  for flags,v in [(0,a),(0x400,np.fliplr(a)),(0x800,np.flipud(a)),(0xc00,np.flipud(np.fliplr(a)))]:
   k=v.tobytes()
   if k in lookup:return (BASE+lookup[k])|flags
  try:i=next(available)
  except StopIteration:raise ValueError(f'{b.name}: over the 384-pattern bank capacity')
  raw[i]=a.copy();lookup.setdefault(a.tobytes(),i);used.add(i)
  return BASE+i
 for i in target:
  e=m[i];x=e['x']*16;y=e['y']*16;pi=words[i][4]>>12;a=imgs[i][y:y+16,x:x+16]
  for j,(xx,yy) in enumerate([(0,0),(8,0),(0,8),(8,8)]):
   words[i][4+j]=alloc(a[yy:yy+8,xx:xx+8])|(pi<<12)
  decoded=np.block([[word_decode(raw,words[i][4]),word_decode(raw,words[i][5])],[word_decode(raw,words[i][6]),word_decode(raw,words[i][7])]])
  assert np.array_equal(decoded,a),(b.name,e)
 assert all(np.array_equal(raw[i],oldraw[i]) for i in protected)
 assert all(ws==oldwords[i] if i not in targets else ws[:4]==oldwords[i][:4] for i,ws in enumerate(words))
 # Clear unused slots: no referenced data is removed.
 a=np.zeros((192,128),dtype=np.uint8)
 for i in used:a[(i//16)*8:(i//16)*8+8,(i%16)*8:(i%16)*8+8]=raw[i]
 new=Image.fromarray(a).convert('P');new.putpalette(png.getpalette());new.save(b/'tiles.png',bits=4)
 (b/'metatiles.bin').write_bytes(b''.join(struct.pack('<8H',*w) for w in words))
 return {'metatiles':len(m),'sprite_metatiles':len(target),'non_sprite_metatiles_unchanged':len(m)-len(target),'protected_raw_patterns_unchanged':len(protected),'referenced_secondary_raw_patterns':len(used),'exclusive_sprite_palettes_changed':changed_pal}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('root',type=Path);a=ap.parse_args();r=a.root.resolve()
 res={b.name:bank_repack(r,b) for b in sorted((r/'data/tilesets/secondary').iterdir())}
 print(json.dumps(res,indent=2));(r/'repack_report.json').write_text(json.dumps(res,indent=2)+'\n')
