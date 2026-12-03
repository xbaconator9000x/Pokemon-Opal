"""Rebuild the Harbour City HNS secondary tileset from the included indexed artwork.
Requires Python 3, Pillow, numpy. No upstream graphics are needed to rebuild this original bank.
"""
from pathlib import Path
import json, struct, collections, argparse
from PIL import Image, ImageDraw, ImageFont
import numpy as np
ROOT=Path(__file__).resolve().parent
P={int(k):[tuple(v) for v in vals] for k,vals in json.loads((ROOT/'palette_design.json').read_text()).items()}
S=ROOT/'sprites'; BANK=ROOT/'data/tilesets/secondary/opal_harbour_city_v1'; BANK.mkdir(parents=True,exist_ok=True)
PRE=ROOT/'previews'; PRE.mkdir(exist_ok=True)
NUM_RAW=384; BASE=640; QUADS=((0,0),(8,0),(0,8),(8,8))
bits={'N':1,'E':2,'S':4,'W':8,'NE':16,'SE':32,'SW':64,'NW':128}
masks=[m for m in range(256) if all(not(m&b) or (m&a)==a for b,a in [(16,3),(32,6),(64,12),(128,9)])]
assert len(masks)==47
def image(a,pi):
 q=Image.fromarray(np.asarray(a,dtype=np.uint8)).convert('P')
 q.putpalette([v for c in P[pi] for v in c]+[0]*720); q.info['transparency']=0
 return q
def water():
 a=np.full((16,16),2,np.uint8)
 # periodic low-contrast diagonal wave clusters, native pixel detail
 for y in range(16):
  for x in range(16):
   d=(x-(0,0,1,1,2,3,4,5,7,9,11,12,13,14,15,15)[y])%16
   if d in (0,1):a[y,x]=3
   if d==15 and y in (5,6,7):a[y,x]=1
 return a
def stone():
 a=np.full((16,16),9,np.uint8)
 for y in range(16):
  if y%8==0:a[y,:]=10
  elif y%8==1:a[y,:]=11
  for x in range(16):
   if (x+(8 if y//8%2 else 0))%16==0:a[y,x]=10
   elif (x+(8 if y//8%2 else 0))%16==1 and y%8>1:a[y,x]=11
 # small speckle to visually integrate H&S and Opal, not noise
 # No high-frequency flecks: the masonry seams provide the texture.
 return a
def grass():
 a=np.full((16,16),12,np.uint8)
 for x,y in [(2,5),(10,5),(2,13),(10,13)]:
  a[y,x]=13;a[y-1,x+1]=14
 return a
def wood():
 a=np.full((16,16),8,np.uint8)
 for y in range(16):
  for x in range(16):
   if y%4==0:a[y,x]=6
   elif y%4==1:a[y,x]=9
   elif (x+(8 if y//4%2 else 0))%16==0:a[y,x]=7
 return a
WATER=water(); STONE=stone(); GRASS=grass(); WOOD=wood()
def coverage(m,kind):
 # Solid foreground mask, quadrant-wise blob topology. The adjacent cardinal
 # cells determine the outside edges; if both are present, missing diagonal
 # produces a concave corner. Evaluate a 1px pad for consistent inner edging.
 a=np.ones((20,20),bool)
 for y in range(-2,18):
  for x in range(-2,18):
   if x<0 and y<0: inside=bool(m&128)
   elif x>=16 and y<0:inside=bool(m&16)
   elif x<0 and y>=16:inside=bool(m&64)
   elif x>=16 and y>=16:inside=bool(m&32)
   elif x<0:inside=bool(m&8)
   elif x>=16:inside=bool(m&2)
   elif y<0:inside=bool(m&1)
   elif y>=16:inside=bool(m&4)
   else:
    L=x<8; T=y<8; H=8 if L else 2; V=1 if T else 4
    D=128 if L and T else 16 if T else 64 if L else 32
    dx=x if L else 15-x;dy=y if T else 15-y
    # Piers/quays expose a sliver of water at their land-side perimeter.
    xmargin=1 if kind=='quay' else 2
    ymargin=1 if kind=='quay' else 2
    inside=(bool(m&H) or dx>=xmargin) and (bool(m&V) or dy>=ymargin)
    if (m&H) and (m&V) and not(m&D) and dx+dy<3:inside=False
    if not(m&H) and not(m&V) and dx+dy<xmargin+ymargin+1:inside=False
   a[y+2,x+2]=inside
 return a
def transition(m,kind):
 cov=coverage(m,kind);a=(GRASS if kind=='promenade' else WATER).copy();solid=WOOD if kind=='pier' else STONE
 for y in range(16):
  for x in range(16):
   X=x+2;Y=y+2
   if not cov[Y,X]:continue
   a[y,x]=solid[y,x]
   edge=any(not cov[Y+j,X+i] for i,j in [(0,-1),(0,1),(-1,0),(1,0)])
   near=any(not cov[Y+j,X+i] for i,j in [(0,-2),(0,2),(-2,0),(2,0)])
   # South faces are taller/darker than north faces in an overhead map.
   south=not cov[Y+1,X];south2=not cov[Y+2,X]
   if kind=='quay':
    if south:a[y,x]=5
    elif south2:a[y,x]=7
    elif edge:a[y,x]=8
    elif near:a[y,x]=7 if y%4==0 else 11
   elif kind=='pier':
    if south:a[y,x]=5
    elif edge:a[y,x]=10
    elif near:a[y,x]=7
   elif kind=='promenade':
    if edge:a[y,x]=10
    elif near:a[y,x]=11
 return a
class Packer:
 def __init__(self):
  self.raw=[];self.lookup={};self.words=[];self.attrs=[];self.meta=[];self.families={};self.parts={};self.preview={};self.add_raw(np.zeros((8,8),np.uint8))
 def add_raw(self,a):
  for flags,b in [(0,a),(0x400,np.fliplr(a)),(0x800,np.flipud(a)),(0xC00,np.flipud(np.fliplr(a)))]:
   k=b.tobytes()
   if k in self.lookup:return self.lookup[k]|flags
  idx=len(self.raw);self.raw.append(a.copy());self.lookup[a.tobytes()]=BASE+idx
  return BASE+idx
 def quad(self,a,pi):
  assert a.shape==(16,16)
  return [self.add_raw(a[y:y+8,x:x+8])|(pi<<12) for x,y in QUADS]
 def add(self,asset,bg,bp,top=None,tp=None,behavior=0,layer=0,**kwargs):
  idx=BASE+len(self.meta)
  w=self.quad(bg,bp)+self.quad(top if top is not None else np.zeros((16,16),np.uint8),tp if tp is not None else bp)
  self.words.append(w);self.attrs.append(behavior|(layer<<12))
  self.meta.append(dict(id=f'0x{idx:03X}',asset=asset,behavior=behavior,layer=layer,**kwargs))
  # Engine faithful 4x raw tile word decoder preview, including H/V flips.
  if len(self.raw)>NUM_RAW:raise ValueError(f"Raw tile budget exceeded at {asset}")
  self.preview[idx]=self.render(w)
  return idx
 def render(self,words):
  im=Image.new('RGB',(16,16))
  for l in range(2):
   for (x,y),word in zip(QUADS,words[l*4:(l+1)*4]):
    idx=(word&1023)-BASE;pi=word>>12
    a=self.raw[idx]
    if word&0x400:a=np.fliplr(a)
    if word&0x800:a=np.flipud(a)
    t=Image.fromarray(np.array(P[pi],np.uint8)[a]); alpha=Image.fromarray((a!=0).astype(np.uint8)*255)
    im.paste(t,(x,y),alpha if l else None)
  return im
 def terrain(self,kind,pi):
  self.families[kind]={str(m):self.add(kind,transition(m,kind),pi,mask=m) for m in masks}
 def sprite(self,name,pi,bg,bp,walkcells=(),behavior=0,policy='block'):
  im=Image.open(S/f'{name}.png')
  assert im.mode=='P' and im.width%16==im.height%16==0 and np.max(np.asarray(im))<=15
  a=np.asarray(im)
  cells=[]
  for y in range(im.height//16):
   row=[]
   for x in range(im.width//16):
    part=a[y*16:y*16+16,x*16:x*16+16]
    walk=(x,y) in walkcells
    # Transparent empty cells are ordinary surrounding ground/water, not blocked geometry.
    if not part.any():
     row.append(None);continue
    # Covered layer for pedestrian surfaces; art above the player on roof rows.
    lyr=1 if walk or (name in ('harbour_ferry','timber_bollard','sandstone_bollard','lifering')) else 0
    beh=0 if walk else behavior
    row.append(self.add(name,bg,bp,part,pi,behavior=beh,layer=lyr,x=x,y=y,walkable=walk,collision=0 if walk else 3,source_art=f'sprites/{name}.png'))
   cells.append(row)
  self.parts[name]={'width':im.width//16,'height':im.height//16,'cells':cells,'walkable_cells':[list(t) for t in walkcells]}
 def output(self):
  print('raw tile patterns:',len(self.raw),'metatiles:',len(self.meta))
  if len(self.raw)>NUM_RAW or len(self.meta)>384:raise ValueError('Bank capacity exceeded')
  a=np.zeros((192,128),np.uint8)
  for i,t in enumerate(self.raw):x=i%16*8;y=i//16*8;a[y:y+8,x:x+8]=t
  q=Image.fromarray(a).convert('P')
  q.putpalette([v for i in range(16) for v in (i*17,)*3]+[0]*720);q.save(BANK/'tiles.png',bits=4)
  (BANK/'metatiles.bin').write_bytes(b''.join(struct.pack('<8H',*w) for w in self.words))
  (BANK/'metatile_attributes.bin').write_bytes(struct.pack('<'+'H'*len(self.attrs),*self.attrs))
  (BANK/'metatiles.json').write_text(json.dumps(self.meta,indent=2)+'\n')
  (BANK/'autotiles.json').write_text(json.dumps(dict(mask_bits=bits,families=self.families),indent=2)+'\n')
  (BANK/'structures.json').write_text(json.dumps(self.parts,indent=2)+'\n')
  return len(self.raw),len(self.meta)
p=Packer()
p.terrain('quay',7);print('quay',len(p.raw));p.terrain('promenade',7);print('promenade',len(p.raw));p.terrain('pier',10);print('pier',len(p.raw))
water_id=p.add('harbour_water',WATER,7,behavior=0x15,layer=1)
pave_id=p.add('flagstone_fill',STONE,7,layer=1)
grass_id=p.add('park_grass',GRASS,7,layer=1)
pier_id=p.add('timber_pier_fill',WOOD,10,layer=1)
p.sprite('sail_hall',8,STONE,7,walkcells=[(4,5),(4,4)]);print('hall',len(p.raw))
p.sprite('harbour_footbridge',9,WATER,7,walkcells=[(x,y) for y in (3,4) for x in range(12)],behavior=0x15);print('bridge',len(p.raw))
p.sprite('bridge_approach',9,WATER,7,walkcells=[(0,1),(0,2)],behavior=0x15)
p.sprite('harbour_ferry',11,WATER,7,behavior=0x15);print('ferry',len(p.raw))
for name in ('heritage_lamp','timber_bollard','sandstone_bollard','lifering'):p.sprite(name,12,STONE,7)
# Dock furniture variants with timber decking under the same upper graphics.
for name in ('timber_bollard','lifering','heritage_lamp'):
 orig=p.parts[name];a=np.asarray(Image.open(S/f'{name}.png'));cells=[]
 for y in range(orig['height']):
  row=[]
  for x in range(orig['width']):
   part=a[y*16:y*16+16,x*16:x*16+16]
   row.append(p.add(name+'_pier',WOOD,10,part,12,layer=0,x=x,y=y,collision=3,source_art=f'sprites/{name}.png'))
  cells.append(row)
 p.parts[name+'_pier']=dict(width=orig['width'],height=orig['height'],cells=cells,walkable_cells=[])
# Compact bath ladder: one new 8×8 pattern reused with horizontal flip and two rows.
# It is decorative; enter water from a mapped approach or configured event.
ladderq=np.zeros((8,8),np.uint8)
ladderq[:,3]=2;ladderq[:,4]=5;ladderq[:,5]=3
ladderq[2,5:]=5;ladderq[3,5:]=3;ladderq[6,5:]=5;ladderq[7,5:]=3
ladder=np.block([[ladderq,np.fliplr(ladderq)],[ladderq,np.fliplr(ladderq)]])
image(ladder,9).save(S/'bath_ladder.png',bits=4,transparency=0)
p.sprite('bath_ladder',9,WATER,7,behavior=0x15)
p.output()
# Native map preview as actual assembled metatile IDs, not painted illustration.
def autotile(arr,kind,x,y):
 H=len(arr);W=len(arr[0])
 def has(a,b):
  connect={'quay':{'quay','pier','grass','promenade'},'pier':{'pier','quay'},'promenade':{'promenade','quay'}}[kind]
  return 0<=a<W and 0<=b<H and arr[b][a] in connect
 m=sum(bit for dx,dy,bit in [(0,-1,1),(1,0,2),(0,1,4),(-1,0,8)] if has(x+dx,y+dy))
 for dx,dy,b,req in [(1,-1,16,3),(1,1,32,6),(-1,1,64,12),(-1,-1,128,9)]:
  if m&req==req and has(x+dx,y+dy):m|=b
 return p.families[kind][str(m)]
def render_map(arr,filename,scale=3):
 im=Image.new('RGB',(len(arr[0])*16,len(arr)*16))
 for y,row in enumerate(arr):
  for x,id in enumerate(row):im.paste(p.preview[id],(x*16,y*16))
 im.resize((im.width*scale,im.height*scale),Image.Resampling.NEAREST).save(PRE/filename)
def stamp(arr,n,x,y):
 for j,row in enumerate(p.parts[n]['cells']):
  for i,t in enumerate(row):
   if t is not None:arr[y+j][x+i]=t
# Left/right harbour frontage. Straight pedestrian bridge joins both banks.
W,H=34,23
layout=[['water']*W for _ in range(H)]
for y in range(H):
 for x in range(W):
  if x<=9 or x>=24 or y>=20:layout[y][x]='quay'
# promontory, some recessed and convex quay edges and a pier.
for y in range(0,6):
 for x in range(10,13):layout[y][x]='quay'
for y in range(16,19):
 for x in range(10,14):layout[y][x]='pier'
for y in range(14,17):
 for x in range(20,24):layout[y][x]='pier'
# Green entrance park and paved walkway area in right bank.
for y in range(1,7):
 for x in range(26,33):
  layout[y][x]='grass'
  # A flagstone garden walkway with branching elbows, inner and outer corners.
  if x in (29,30) or y==4:layout[y][x]='promenade'
for y in range(15,19):
 for x in range(27,32):layout[y][x]='water'
arr=[[autotile(layout,t,x,y) if t in p.families else {'water':water_id,'grass':grass_id}[t] for x,t in enumerate(row)] for y,row in enumerate(layout)]
# Bridge deck across channel: x10-23, bridge center x11..22; approach x10 and23, y=8 (body y5-11)
stamp(arr,'harbour_footbridge',11,6)
stamp(arr,'bridge_approach',10,8);stamp(arr,'bridge_approach',23,8)
stamp(arr,'sail_hall',1,1)
stamp(arr,'harbour_ferry',14,13)
stamp(arr,'bath_ladder',29,15)
for x,y in [(1,7),(8,7),(1,13),(8,13),(25,8),(32,8),(25,14),(32,14)]:
 stamp(arr,'heritage_lamp',x,y)
for x,y,n in [(10,17,'timber_bollard_pier'),(13,17,'lifering_pier'),(20,15,'timber_bollard_pier'),(23,15,'lifering_pier'),(8,19,'sandstone_bollard')]:stamp(arr,n,x,y)
render_map(arr,'harbour_city_native.png',3)
# Generate 47-shape proofs, with IDs under each sample.
font=ImageFont.load_default();proof=Image.new('RGB',(8*80,3*6*65+42),(38,52,59));d=ImageDraw.Draw(proof)
for j,(kind,ids) in enumerate(p.families.items()):
 y0=j*(6*65+14);d.text((4,y0),kind.upper()+' - 47 masks',fill='white',font=font)
 for i,m in enumerate(masks):
  x=(i%8)*80;y=y0+14+i//8*65
  proof.paste(p.preview[ids[str(m)]].resize((48,48),Image.Resampling.NEAREST),(x+16,y))
  d.text((x+12,y+49),f'{m:02X}  {ids[str(m)]:03X}',fill='white',font=font)
proof.save(PRE/'corner_proof.png')
# Map proof and collision recommendations. No game maps installed.
# HNS map grid fields from include/global.fieldmap.h: 10-bit ID, 2-bit collision, 4-bit elevation.
collision=[[p.meta[id-BASE].get('collision',0) for id in row] for row in arr]
elevation=[[1 if p.meta[id-BASE]['behavior']==0x15 else 3 for id in row] for row in arr]
layout_data=dict(width=W,height=H,layout_version='hns',primary='gTileset_Johto_General_Hns',secondary='gTileset_Opal_HarbourCityV1_Hns',metatile_ids=arr,collision=collision,elevation=elevation,note='Example only. Set door warp and ferry event yourself; no maps installed.')
(PRE/'example_layout.json').write_text(json.dumps(layout_data,indent=2)+'\n')
(PRE/'example_map.bin').write_bytes(b''.join(struct.pack('<H',id|(collision[y][x]<<10)|(elevation[y][x]<<12)) for y,row in enumerate(arr) for x,id in enumerate(row)))
# Write the secondary palette JASC sources; primary palette slots are pinned by the installer.
(BANK/'palettes').mkdir(exist_ok=True)
for pi,colors in P.items():
 (BANK/'palettes'/f'{pi:02}.pal').write_text('JASC-PAL\n0100\n16\n'+'\n'.join(' '.join(map(str,c)) for c in colors)+'\n')
print('land masks:',{n:len(v) for n,v in p.families.items()})
