"""Ilex walk-worn track on the same 47-mask brush; one shared fig palette."""
from pathlib import Path
import argparse,hashlib,json,collections
import numpy as np
from PIL import Image
from hns_io import T,l,lv,words,attribute,render,maprender,palette,unpack,H
from brush import KEYS,NEIGHBORS,neighbors,canonical,N,E,S,W,NE,SE,SW,NW
HERE=Path(__file__).resolve().parent
FIG=HERE/'native'
LEGIT={0x286,0x287,0x28e,0x28f,0x297}
# Two test areas of actual ordinary walkable Ilex grass. No terrain or events removed.
ROW={(x,8) for x in range(41,55)}|{(x,9) for x in (52,53,54)}
CORNER={(x,27) for x in range(54,59)}|{(58,26),(58,25),(57,25),(56,25)}
FILL=ROW|CORNER
COVERED=0x1000
yy,xx=np.indices((16,16))
u=np.minimum(xx,15-xx)
v=np.minimum(yy,15-yy)
xs=np.where(xx<8,W,E);ys=np.where(yy<8,N,S)
ds=np.where(yy<8,np.where(xx<8,NW,NE),np.where(xx<8,SW,SE))
def shape(bits):
 a=(bits&xs)!=0;b=(bits&ys)!=0
 return (a|(u>=3))&(b|(v>=3))&~(~a&~b&(u+v<8))&~(a&b&((bits&ds)==0)&(u+v<2))
def paint(cells,detail=0):
 canvas=np.zeros((48,48),bool)
 for x,y in cells:
  i=(x+1)*16;j=(y+1)*16
  canvas[j:j+16,i:i+16]=shape(neighbors(cells,x,y))
 z=canvas[16:32,16:32]
 def around(r):
  return [canvas[16+dy:32+dy,16+dx:32+dx] for dx,dy in ((r,0),(-r,0),(0,r),(0,-r))]
 hard=z & np.logical_and.reduce(around(2))
 edge=z&~hard
 # Two-pixel feather gives room for a small leaf shape to sit across
 # the edge without painting a second continuous outline.
 verge=~z&np.logical_or.reduce(around(1)+around(2))
 a=np.zeros((16,16),np.uint8);a[z]=9
 # Open up a few short fringes, never the centre or a connector end.
 for y,x in [(2,6),(3,6),(4,5),(4,12),(5,12),(9,3),(12,9),(12,10),(13,9)]:
  if detail:x=15-x
  if edge[y,x]:a[y,x]=0
 # Small recognisable 2–4px leaves, with shaded undersides. These are
 # deliberately grouped in a few clumps, not an even stipple.
 leaves=[(4,2,0),(6,3,1),(9,3,0),(12,2,1),(13,4,0),(2,6,1),(6,5,0),
         (12,7,1),(2,10,0),(4,10,1),(5,12,0),(8,12,1),(11,13,0),(13,11,1)]
 for x,y,k in leaves:
  if detail:x=15-x
  if not(edge[y,x] or verge[y,x]):continue
  ink=(8,10,10) if k==0 else (4,5,10)
  pixels=[(0,0,ink[1]),(1,0,ink[1]),(1,1,ink[0]),(0,1,ink[2])]
  if k:pixels=[(dy,dx,c) for dx,dy,c in pixels]
  for dx,dy,c in pixels:
   i,j=x+dx,y+dy
   if 1<=i<15 and 1<=j<15 and (edge[j,i] or verge[j,i]):a[j,i]=c
 # Leaf drifts: two short asymmetric patches in each straight run. Place
 # their bigger shapes at the actual verge and leave the tread mostly bare.
 for x,y,k in [(4,3,0),(10,12,1),(4,10,1),(12,5,0)]:
  if detail:x=15-x
  if not(edge[y,x] or verge[y,x]):continue
  drift=([(0,-1,8),(0,0,10),(1,0,10),(2,0,10),(1,1,8),(2,1,9),(3,1,10)]
         if k==0 else [(-1,0,4),(0,0,5),(0,1,10),(1,1,10),(2,1,8),(0,2,8),(1,2,10)])
  for dx,dy,c in drift:
   i,j=x+(dx if not detail else -dx),y+dy
   if 1<=i<15 and 1<=j<15 and (edge[j,i] or verge[j,i]):a[j,i]=c
 # Quiet tread: only occasional compact scuffs in the centre.
 for x,y in ([(8,7),(6,10),(10,9)] if not detail else [(6,6),(10,10),(8,8)]):
  if hard[y,x]: a[y,x]=8
 return a
def brush(bits,d=0):
 return paint({(0,0)}|{xy for bit,xy in NEIGHBORS.items() if bits&bit},d)
def exporter(out):
 assert len(KEYS)==47
 atlas={k:brush(k) for k in KEYS}
 for bits in range(256):
  cells={(0,0)}|{xy for bit,xy in NEIGHBORS.items() if bits&bit}
  assert np.array_equal(paint(cells),atlas[canonical(bits)]),bits
 assert np.all(atlas[255]>0)
 out.mkdir(exist_ok=True)
 figmap=np.fromfile(FIG/'map.bin','<u2').reshape(l.shape)
 desc=np.fromfile(FIG/'metatiles.bin','<u2').reshape(-1,8)
 attr=np.fromfile(FIG/'attributes.bin','<u2')
 original=np.asarray(Image.open(FIG/'secondary.png'))
 raw=original.reshape(-1,8,16,8).transpose(0,2,1,3).reshape(-1,8,8)
 tiles=T.copy();tiles[640:640+len(raw)]=raw
 addtiles={};meta={}
 def pack(a):
  if not a.any():return 0
  k=a.tobytes()
  if k not in addtiles:
   i=640+len(raw)+len(addtiles)
   assert i<1024
   tiles[i]=a;addtiles[k]=i
  return addtiles[k]|10<<12
 intended=set(int(figmap[y,x]&1023) for x,y in FILL)
 assert intended<=LEGIT and len({int(attribute(v)) for v in intended})==1
 base=min(intended)
 assert all(np.array_equal(words(v),words(base)) for v in intended)
 assert all(not np.any(unpack(w)) for w in words(base)[4:])
 det={10,5,255,15,46,155,205,110,55}
 for key in KEYS+sorted(256+m for m in det):
  z=atlas[key] if key<=255 else brush(key-256,1)
  rec=list(words(base)[:4])+[pack(z[y:y+8,x:x+8]) for y,x in ((0,0),(0,8),(8,0),(8,8))]
  i=640+len(desc)+len(meta)
  assert i<1024
  meta[key]=(i,rec)
 changed=figmap.copy()
 for x,y in FILL:
  assert not (int(figmap[y,x])&0xc00)
  m=neighbors(FILL,x,y)
  if (x+3*y)%3==1 and m in det:m+=256
  changed[y,x]=(int(figmap[y,x])&0xfc00)|meta[m][0]
 assert np.array_equal(changed&0xfc00,figmap&0xfc00)
 assert np.count_nonzero(changed!=figmap)==len(FILL)
 attr2=np.concatenate([attr,np.full(len(meta),attribute(base)|COVERED,dtype='<u2')])
 desc2=np.vstack([desc,[v[1] for v in meta.values()]]).astype('<u2')
 assert np.array_equal(desc,desc2[:len(desc)]) and np.array_equal(attr,attr2[:len(attr)])
 for (x,y) in FILL:
  assert (int(attr2[int(changed[y,x]&1023)-640])&0x0fff)==attribute(int(figmap[y,x]&1023))
 desc2.tofile(out/'metatiles.bin');attr2.astype('<u2').tofile(out/'attributes.bin')
 changed.astype('<u2').tofile(out/'map.bin')
 padded=((len(raw)+len(addtiles)+15)//16)*16
 z=tiles[640:640+padded]
 i=z.reshape(-1,16,8,8).transpose(0,2,1,3).reshape(-1,128)
 im=Image.fromarray(i);im.putpalette([j*17 for j in range(16) for _ in range(3)]);im.save(out/'secondary.png',bits=4)
 flat=z.reshape(-1,64);(out/'secondary.4bpp').write_bytes((flat[:,::2]|flat[:,1::2]<<4).tobytes())
 (out/'10.gbapal').write_bytes((FIG/'10.gbapal').read_bytes());(out/'10.pal').write_bytes((FIG/'10.pal').read_bytes())
 # Native RGB555 comparison of the atlas in the particular site's turf.
 pal=dict(palette);native=np.fromfile(FIG/'10.gbapal','<u2');pal[10]=(np.stack((native&31,native>>5&31,native>>10&31),axis=1)*255//31).astype(np.uint8)
 def block(n):
  return desc2[n-640] if n>=640 else words(n)
 for label,(x,y) in [('row',(42,4)),('corner',(49,21))]:
  for m,tag in [(figmap,'fig'),(changed,'track')]:
   maprender((m[y:y+10,x:x+15]&1023),lambda i:render(block(i),pal,tiles)).save(out/f'{label}-{tag}.png')
 sheet=np.full((7*16,8*16,3),0,dtype=np.uint8)
 for i,m in enumerate(meta):sheet[(i//8)*16:(i//8+1)*16,(i%8)*16:(i%8+1)*16]=render(meta[m][1],pal,tiles)
 Image.fromarray(sheet).save(out/'atlas-1x.png')
 (out/'brush-rules.json').write_text(json.dumps({f'{k:02x}':v[0] for k,v in meta.items()},indent=2)+'\n')
 (out/'verification.json').write_text(json.dumps(dict(canonical_forms=47,detail_variants=len(det),new_raw_patterns=len(addtiles),added_palette_banks=0,total_secondary_tiles=padded,changed_cells=len(FILL),collision_elevation_behavior_preserved=True,path_layer_only="covered, beneath actors"),indent=2)+'\n')
 print((out/'verification.json').read_text())
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('out',type=Path);exporter(p.parse_args().out)
