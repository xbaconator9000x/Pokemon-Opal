"""Native overhead timber walk with a shared 47-mask deck and unchanged fig palette."""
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
ROW={(x,8) for x in range(40,54)} | {(x,9) for x in range(41,45)}
CORNER={(x,27) for x in range(54,59)}|{(58,26),(58,25),(57,25),(56,25)}
NORTH={(64,y) for y in range(14,24)}|{(63,y) for y in range(17,21)}
FILL=ROW|CORNER|NORTH
COVERED=0x1000
yy,xx=np.indices((16,16))
u=np.minimum(xx,15-xx)
v=np.minimum(yy,15-yy)
xs=np.where(xx<8,W,E);ys=np.where(yy<8,N,S)
ds=np.where(yy<8,np.where(xx<8,NW,NE),np.where(xx<8,SW,SE))
def shape(b):
 # The creek's topology, drawn with hard timber cuts. A missing
 # diagonal cuts a two-pixel inside bevel; a filled diagonal keeps it solid.
 a=(b&xs)!=0;e=(b&ys)!=0
 return (a|(u>=2))&(e|(v>=2))&~(~a&~e&(u+v<5))&~(a&e&((b&ds)==0)&(u+v<2))
def paint(cells,detail=0):
 canvas=np.zeros((48,48),bool)
 for x,y in cells:
  i=(x+1)*16;j=(y+1)*16
  canvas[j:j+16,i:i+16]=shape(neighbors(cells,x,y))
 z=canvas[16:32,16:32]
 top,left=canvas[15:31,16:32],canvas[16:32,15:31]
 # Planks are in global phase. Narrow and wide boards have staggered
 # butt joints: spots of end grain, not a horizontal seam across the deck.
 a=np.zeros((16,16),np.uint8)
 a[z]=10
 narrow=(xx%8==1)|(xx%8==2)
 seams=(xx%8==0)|(xx%8==3)
 ends=(narrow&(yy%8==2+4*(xx//8))) | (~narrow&~seams&(yy==6+7*(xx//8)))
 a[z&(seams|ends)]=9
 if detail:
  a[z&(xx%8==6)&((yy==4)|(yy==5))]=9
 # Derive the rounded log profile from the actual outside contour. An
 # erosion around a local neighbourhood keeps the highlight and the dark
 # lip continuous across tile boundaries, while widened fill has no trim.
 layer=canvas.copy()
 rings=[]
 for _ in range(3):
  inner=layer.copy()
  inner[1:-1,1:-1] &= layer[:-2,1:-1]&layer[2:,1:-1]&layer[1:-1,:-2]&layer[1:-1,2:]
  rings.append((layer&~inner)[16:32,16:32])
  layer=inner
 a[rings[0]]=8
 a[rings[1]]=10
 a[rings[2]]=9
 # Occasional dark bark joins on the lit curve; stagger across opposite sides.
 west,east=~canvas[16:32,14:30],~canvas[16:32,18:34]
 north,south=~canvas[14:30,16:32],~canvas[18:34,16:32]
 log_join=((yy==7)&west)|((yy==12)&east)|((xx==9)&north)|((xx==13)&south)
 a[rings[1]&log_join]=9
 # A short glint after each log joint leaves one rounded end visible.
 lip=((yy==8)&west)|((yy==13)&east)|((xx==10)&north)|((xx==14)&south)
 a[rings[2]&lip]=10
 a[~z&top&(yy>0)]=1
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
 assert len({z.tobytes() for z in atlas.values()})==47
 for diagonal,sides,corner in [(NE,N|E,(0,15)),(SE,S|E,(15,15)),(SW,S|W,(15,0)),(NW,N|W,(0,0))]:
  assert not shape(sides)[corner] and shape(sides|diagonal)[corner]
 # Shared deck edges cannot contain a break, except the 2px perimeter
 # trim against ground. A completely filled rectangle has no interior trim.
 square={(x,y) for x in range(5) for y in range(5)}
 for (x,y) in square:
  z=atlas[neighbors(square,x,y)]
  if (x+1,y) in square:
   r=atlas[neighbors(square,x+1,y)]
   assert np.all(z[2:14,-1]>0) and np.all(r[2:14,0]>0)
  if (x,y+1) in square:
   r=atlas[neighbors(square,x,y+1)]
   assert np.all(z[-1,2:14]>0) and np.all(r[0,2:14]>0)
 assert set(np.unique(atlas[255]))=={9,10}
 interior=np.tile(atlas[255],(4,1))
 for col in range(16):
  if col%8 in (0,3):continue
  joints=np.flatnonzero(interior[:,col]==9)
  assert len(joints)>=4 and max(np.diff(joints))<=16
 wide=atlas[N|S|E|NE|SE]
 assert 8 not in wide[4:12,-3:] # never a log along double-width seam
 vertical=atlas[N|S]
 assert tuple(vertical[5,2:5])==(8,10,9) and tuple(vertical[5,11:14])==(9,10,8)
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
 det={10,5,255}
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
 for label,(x,y) in [('row',(39,4)),('corner',(49,21)),('north',(57,14))]:
  for m,tag in [(figmap,'fig'),(changed,'track')]:
   maprender((m[y:y+10,x:x+15]&1023),lambda i:render(block(i),pal,tiles)).save(out/f'{label}-{tag}.png')
 sheet=np.full((7*16,8*16,3),0,dtype=np.uint8)
 for i,m in enumerate(meta):sheet[(i//8)*16:(i//8+1)*16,(i%8)*16:(i%8+1)*16]=render(meta[m][1],pal,tiles)
 Image.fromarray(sheet).save(out/'atlas-1x.png')
 (out/'brush-rules.json').write_text(json.dumps({f'{k:02x}':v[0] for k,v in meta.items()},indent=2)+'\n')
 (out/'verification.json').write_text(json.dumps(dict(canonical_forms=47,detail_variants=len(det),new_raw_patterns=len(addtiles),added_palette_banks=0,total_secondary_tiles=padded,changed_cells=len(FILL),collision_elevation_behavior_preserved=True,path_layer_only="covered deck stays beneath actors"),indent=2)+'\n')
 print((out/'verification.json').read_text())
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('out',type=Path);exporter(p.parse_args().out)
