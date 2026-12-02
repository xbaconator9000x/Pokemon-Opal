"""H&S native metatile-template expansions for Pokémon Opal.
Existing H&S tile graphics are referenced by ID, never copied into secondary banks.
Original botanical / architectural graphics are hand-authored indexed pixel art.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from collections import defaultdict
from functools import lru_cache
import argparse, hashlib, json, math, random, struct, subprocess, tempfile
ROOT=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('hns',type=Path);p.add_argument('--gbagfx',type=Path);args=p.parse_args()
H=args.hns/'data/tilesets/primary/johto_general_hns'
for f,sha in json.loads((ROOT/'primary_reference_sha256.json').read_text()).items():
 assert hashlib.sha256((H/f).read_bytes()).hexdigest()==sha,f'Unexpected H&S primary source: {f}'
M=struct.unpack('<5120H',(H/'metatiles.bin').read_bytes()); A=struct.unpack('<640H',(H/'metatile_attributes.bin').read_bytes())
P=[list(tuple(map(int,l.split())) for l in (H/'palettes'/f'{i:02}.pal').read_text().splitlines()[3:19]) for i in range(7)]
PRIMARY=Image.open(H/'tiles.png')
def ramp(base, changes):
 q=P[base].copy()
 for i,c in changes.items():q[i]=tuple(bytes.fromhex(c)) if isinstance(c,str) else c
 return q
# Preserve all grass / native shadow indexes; match the saturation and contrast of H&S.
RED=ramp(5,{6:'f6c18a',7:'d99160',8:'ba7951',9:'a25d40'})
OCHRE=ramp(1,{9:'ffe0a6',10:'eabe81',11:'cc8e58',12:'a96345',13:'8c493b',14:'643843',4:'50353d'})
EUC=ramp(0,{1:'d3f6a4',2:'99d47b',3:'549b59',4:'365d32',5:'a19a87',6:'bdab8c',7:'655848',9:'e5d8b4',10:'ab9b86',11:'f6ebd7'})
WATTLE=ramp(0,{1:'d4e790',2:'a3c35d',3:'6d9a46',4:'386334',5:'9d8361',6:'c5a677',7:'6d593c',9:'f6df67',10:'d7ad42',11:'fff8c3'})
DRY=ramp(0,{1:'ede39a',2:'d2c56d',3:'a0a456',4:'686d39',5:'9d8265',6:'be9c6c',7:'6d5545',9:'e8cc95',10:'b48d65',11:'f8e7c4'})
REEF=ramp(4,{1:'e6ffff',2:'bdfff0',3:'99e6d5',4:'62c8c0',5:'2d929e',6:'2987a0',7:'4db0b7',12:'287690'})
BILLABONG=ramp(4,{1:'def6de',2:'a5e6cf',3:'9cdec1',4:'6bc7ad',5:'398d81',6:'397e77',7:'50a895',12:'386f72',13:P[0][13],14:P[0][12],15:P[0][14]})
GRASS_SHORE=ramp(5,{10:P[0][13],11:P[0][14],12:P[0][12]})
ROOF=ramp(3,{8:'d5e6db',9:'c5b687',10:'d5e6db',11:'b3c9c6',12:'8ca7ab',13:'64818a',14:'40535f',15:'8ca7ab'})
HOUSE=[(0,0,0),(246,238,213),(230,213,180),(205,180,139),(164,139,106),(123,98,90),(82,74,74),(180,213,230),(106,164,197),(74,115,164),(49,74,106),(222,230,230),(156,180,189),(106,131,139),P[0][14],P[0][15]]
CORAL=[(0,0,0),(255,230,177),(255,180,140),(238,123,115),(189,82,106),(123,65,90),(255,218,238),(214,156,206),(156,106,164),(90,74,131),(213,230,164),(131,197,148),(65,139,131),(57,106,115),(74,156,169),(41,115,140)]
# 8-neighbour normalized blob: N E S W NE SE SW NW. Diagonals are meaningful only when both cardinals are present.
N,E,S,W,NE,SE,SW,NW=1,2,4,8,16,32,64,128
def normalize(mask):
 for a,b,c in [(N,E,NE),(S,E,SE),(S,W,SW),(N,W,NW)]:
  if not (mask&a and mask&b):mask&=~c
 return mask
MASKS=sorted({normalize(m) for m in range(256)}); assert len(MASKS)==47
# Matrix and inside corners each originate in exact H&S source primary metatiles.
ROUGH=((0xd0,0xd1,0xd2),(0xd8,0xd9,0xda),(0xe0,0xe1,0xe2)),(0xfe,0xff,0x106,0x107)
SAND=((0xd3,0xd4,0xd5),(0xdb,0xdc,0xdd),(0xe3,0xe4,0xe5)),(0x102,0x103,0x104,0x105)
SHORE=((0x10c,0x10d,0x10e),(0x114,0x115,0x116),(0x11c,0x11d,0x11e)),(0x125,0x126,0x12d,0x12e)
def words(i):return M[i*8:i*8+8]
def swap(w,mp):return (w&0x0fff)|(mp.get(w>>12,w>>12)<<12)
def source_quadrants(mask,template):
 mat,inner=template
 out=[]
 for q,(a,b,c) in enumerate([(N,W,NW),(N,E,NE),(S,W,SW),(S,E,SE)]):
  # correct quadrant preserving native asymmetry and source flips
  if mask&a and mask&b:
   src=mat[1][1] if mask&c else inner[q]
  else:src=mat[1 if mask&a else (0 if q<2 else 2)][1 if mask&b else (0 if q%2==0 else 2)]
  out.append(src)
 return out
class Bank:
 def __init__(self,name,pals):
  self.name=name;self.pals=P+[pals.get(i,P[0]) for i in range(7,13)];self.native=[];self.attrs=[];self.info=[];self.tiles=[bytes(64)];self.cache={bytes(64):0};self.families={};self.groups=defaultdict(list)
 def raw(self,pixels,pal):
  a=bytes(pixels)
  if a not in self.cache:
   self.cache[a]=len(self.tiles);self.tiles.append(a)
  return (640+self.cache[a])|pal<<12
 def add(self,asset,w,at=0,**meta):
  j=len(self.native)+640
  self.native.append(tuple(w));self.attrs.append(at)
  self.info.append(dict(id=f'0x{j:03X}',asset=asset,behavior=at&255,layer=at>>12,**meta));self.groups[asset].append(j);return j
 def ref(self,asset,src,mp={},**meta):
  return self.add(asset,[swap(w,mp) for w in words(src)],A[src],source=f'0x{src:03X}',**meta)
 def family(self,name,template,mp={},shore=False,grass=False):
  self.families[name]={}
  for mask in MASKS:
   src=source_quadrants(mask,template)
   mat,inner=template
   canonical={E|S|SE:mat[0][0],E|S|W|SE|SW:mat[0][1],S|W|SW:mat[0][2],
    N|E|S|NE|SE:mat[1][0],255:mat[1][1],N|S|W|NW|SW:mat[1][2],
    N|E|NE:mat[2][0],N|E|W|NE|NW:mat[2][1],N|W|NW:mat[2][2],
    255^NW:inner[0],255^NE:inner[1],255^SW:inner[2],255^SE:inner[3]}
   if mask in canonical:src=[canonical[mask]]*4
   w=[swap(words(i)[q+4*l],mp) for l in range(2) for q,i in enumerate(src)]
   att=(0 if grass and mask==255 else 0x21 if mask==255 and shore else 0x17 if shore else 0)
   if not shore and any(A[i]>>12==1 for i in src):att|=0x1000
   j=self.add(name,w,att,mask=mask,source_quadrants=[f'0x{i:03X}' for i in src])
   self.families[name][mask]=j
 def sprite(self,name,img,pal,base=1,beh=0,top_priority=True,base_variants=None):
  assert img.mode=='P' and img.width%16==0 and img.height%16==0
  for y in range(img.height//16):
   for x in range(img.width//16):
    back=words(base_variants[y][x] if base_variants else base)
    over=[]
    for q in range(4):
     xx=x*16+(q%2)*8;yy=y*16+(q//2)*8
     over.append(self.raw(img.crop((xx,yy,xx+8,yy+8)).getdata(),pal))
    self.add(name,back[:4]+tuple(over),beh|(0x1000 if (top_priority and y<img.height//16-1) or (beh in (0x10,0x15) and A[base]>>12==1) else 0),x=x,y=y,original=True)
 def save(self):
  assert len(self.tiles)<=384,(self.name,len(self.tiles))
  assert len(self.native)<=384,(self.name,len(self.native))
  dest=ROOT/'data/tilesets/secondary'/self.name;dest.mkdir(parents=True,exist_ok=True);(dest/'palettes').mkdir(exist_ok=True)
  im=Image.new('P',(128,192));im.putpalette(sum((list(c) for c in self.pals[7]),[]))
  for i,t in enumerate(self.tiles):
   tile=Image.new('P',(8,8));tile.putdata(t);im.paste(tile,(i%16*8,i//16*8))
  im.save(dest/'tiles.png',bits=4)
  (dest/'metatiles.bin').write_bytes(struct.pack('<'+'H'*len(self.native)*8,*[v for w in self.native for v in w]))
  (dest/'metatile_attributes.bin').write_bytes(struct.pack('<'+'H'*len(self.attrs),*self.attrs))
  for i,pal in enumerate(self.pals):
   (dest/'palettes'/f'{i:02}.pal').write_text('JASC-PAL\n0100\n16\n'+'\n'.join(' '.join(map(str,c)) for c in pal)+'\n')
  (dest/'metatiles.json').write_text(json.dumps(self.info,indent=2)+'\n')
  (dest/'autotiles.json').write_text(json.dumps(dict(mask_bits=dict(N=N,E=E,S=S,W=W,NE=NE,SE=SE,SW=SW,NW=NW),families=self.families),indent=2)+'\n')
  # native converter verification, including source and palette bounds
  for w in (v for row in self.native for v in row):
   assert w>>12<13 and ((w&1023)<640 or (w&1023)-640<len(self.tiles))
  assert all((a>>12 in (0,1,2)) and a&0xf00==0 for a in self.attrs)
  n=Image.open(dest/'tiles.png');assert n.mode=='P' and n.size==(128,192) and (dest/'tiles.png').read_bytes()[24]==4
  expected=bytearray()
  for y in range(0,192,8):
   for x in range(0,128,8):
    v=list(n.crop((x,y,x+8,y+8)).getdata());expected.extend(v[j]|v[j+1]<<4 for j in range(0,64,2))
  if args.gbagfx:
   with tempfile.TemporaryDirectory() as td:
    f=Path(td)/'tiles.4bpp';subprocess.run([str(args.gbagfx.resolve()),str(dest/'tiles.png'),str(f)],check=True);assert f.read_bytes()==expected
    for i,pal in enumerate(self.pals):
     f=Path(td)/'pal.gbapal';subprocess.run([str(args.gbagfx.resolve()),str(dest/'palettes'/f'{i:02}.pal'),str(f)],check=True)
     assert f.read_bytes()==struct.pack('<16H',*[r>>3|(g>>3)<<5|(b>>3)<<10 for r,g,b in pal])
  return dict(bank=self.name,metatiles=len(self.native),new_raw_tile_patterns=len(self.tiles),families={n:len(a) for n,a in self.families.items()},native_gbagfx=bool(args.gbagfx))
 @lru_cache(None)
 def tile(self,w):
  t=w&1023;pal=self.pals[w>>12]
  if t<640:
   x=t%16*8;y=t//16*8;v=PRIMARY.crop((x,y,x+8,y+8)).getdata()
  else:v=self.tiles[t-640]
  out=Image.new('RGBA',(8,8));out.putdata([(*pal[i],255 if i else 0) for i in v])
  if w&1024:out=out.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  if w&2048:out=out.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  return out
 @lru_cache(None)
 def render(self,i):
  w=words(i) if i<640 else self.native[i-640];im=Image.new('RGB',(16,16),P[0][13])
  for q,v in enumerate(w):
   a=self.tile(v);im.paste(a,(q%2*8,q%4//2*8),a)
  return im
# Original botanical pixel art. Faceted, stepped foliage patches and two-tone native shadows.
def art(w,h):return Image.new('P',(w,h))
def poly(d,pts,c):d.polygon(pts,fill=c)
def line(d,pts,c,w=1):d.line(pts,fill=c,width=w)
# Hand-designed angular foliage contour stamps, with 4 solid shade bands.
CLUMPS=[
 [(0,2),(1,2),(1,0),(4,0),(4,1),(6,1),(6,3),(7,3),(7,5),(5,5),(5,6),(2,6),(2,5),(0,5)],
 [(0,2),(2,2),(2,0),(5,0),(5,1),(7,1),(7,4),(6,4),(6,6),(3,6),(3,5),(0,5)],
 [(0,1),(2,1),(2,0),(5,0),(5,2),(7,2),(7,4),(5,4),(5,6),(2,6),(2,4),(0,4)],
 [(0,2),(1,2),(1,1),(3,1),(3,0),(5,0),(5,2),(7,2),(7,4),(6,4),(6,6),(3,6),(3,5),(0,5)]
]
def canopy(im,contour,seed,rows,flowers=False):
 # Mask is independent of texture. Each tier is a hand-authored contiguous silhouette.
 mask=Image.new('1',im.size);ImageDraw.Draw(mask).polygon(contour,fill=1)
 base=art(*im.size);d=ImageDraw.Draw(base);d.polygon(contour,fill=4)
 r=random.Random(seed)
 # Asymmetric, overlapping leaf clusters. Irregular small and large planes alternate,
 # with dense highlights concentrated toward the upper left, deep shade toward lower right.
 for y,xs in rows:
  for x in xs:
   x+=r.choice([-2,-1,0,1]);y0=y+r.choice([-1,0,0,1])
   sx=r.choice([0.78,0.9,1,1.05,1.2]);sy=r.choice([0.65,0.85,1,1.15])
   pts=[(x+round(a*sx),y0+round(b*sy)) for a,b in CLUMPS[r.randrange(len(CLUMPS))]]
   poly(d,pts,3)
   # Midtone foliage clusters with small unconnected light patches, not a tiled grid.
   m=r.randrange(3)
   if m==0:high=[(1,1),(3,0),(4,1),(6,1),(6,3),(4,3),(4,5),(2,4),(1,3)]
   elif m==1:high=[(1,2),(2,0),(4,0),(4,2),(6,2),(6,4),(3,5),(3,3),(1,3)]
   else:high=[(1,1),(3,1),(3,0),(5,1),(6,2),(4,3),(5,4),(3,5),(1,4)]
   poly(d,[(x+round(a*sx),y0+round(b*sy)) for a,b in high],2)
   for _ in range(r.choice([1,2,2,3])):
    u=x+r.randrange(1,5);v=y0+r.randrange(0,4)
    if 0<=u<base.width and 0<=v<base.height and base.getpixel((u,v))==2:
     pts=[(u,v),(u+1,v),(u,v+1)]
     if r.randrange(2):pts.append((u-1,v))
     for px,py in pts:
      if 0<=px<base.width and 0<=py<base.height and base.getpixel((px,py)) in (2,3):d.point((px,py),fill=1)
   if flowers:
    for _ in range(r.choice([1,2,3])):
     u=x+r.randrange(0,6);v=y0+r.randrange(0,5)
     if 0<=u<base.width and 0<=v<base.height and base.getpixel((u,v)) in (1,2,3):
      d.point((u,v),fill=9)
      if r.randrange(3):d.point((u+1,v+1),fill=10);d.point((u,v-1),fill=11)
 # Keep lower-right silhouette and heavy internal occlusion dark; no pixel blur.
 im.paste(base,(0,0),mask)
def shadow(d,cx,y,rx):
 poly(d,[(cx-rx,y-3),(cx-rx+2,y-5),(cx-6,y-6),(cx+5,y-6),(cx+rx-2,y-4),(cx+rx,y-1),(cx+rx-2,y+1),(cx+5,y+2),(cx-6,y+2),(cx-rx,y)],14)
 poly(d,[(cx-rx+4,y-3),(cx-5,y-5),(cx+5,y-5),(cx+rx-4,y-3),(cx+rx-3,y),(cx+5,y+1),(cx-4,y+1),(cx-rx+3,y-1)],15)
def gum(wide=False):
 # Distinct Australian open-crowned gum, pale mottled trunk and continuous foliage masses.
 im=art(48 if wide else 32,48);d=ImageDraw.Draw(im);cx=im.width//2
 shadow(d,cx,43,14 if wide else 12)
 # forked trunk: wide rooted foot, three tapered branches, pale highlight
 poly(d,[(cx-6,43),(cx-4,40),(cx-3,33),(cx-3,25),(cx-8,20),(cx-11,16),(cx-8,15),(cx-3,20),(cx-1,22),(cx,14),(cx+3,13),(cx+3,24),(cx+8,20),(cx+12,15),(cx+13,17),(cx+9,23),(cx+4,28),(cx+3,36),(cx+4,40),(cx+7,43),(cx+3,44),(cx-1,42),(cx-4,44)],7)
 poly(d,[(cx-4,42),(cx-2,39),(cx-2,32),(cx-2,25),(cx-7,20),(cx-9,16),(cx-7,17),(cx-1,23),(cx+1,15),(cx+2,15),(cx+1,26),(cx+9,20),(cx+11,17),(cx+11,19),(cx+7,24),(cx+2,29),(cx+1,38),(cx+4,42),(cx+1,42),(cx-1,40),(cx-3,43)],9)
 line(d,[(cx-2,40),(cx-1,33),(cx-1,27),(cx,24),(cx,16)],11,1)
 line(d,[(cx+1,38),(cx+2,34),(cx+1,31)],10);line(d,[(cx-2,35),(cx,34)],5);line(d,[(cx-1,29),(cx,27)],5);line(d,[(cx,39),(cx-1,38)],5)
 if wide:
  canopy(im,[(2,15),(3,11),(7,10),(7,7),(12,7),(12,5),(17,5),(17,8),(21,8),(22,12),(25,13),(25,20),(22,20),(22,23),(16,25),(10,23),(6,24),(3,21),(1,21),(1,17)],31,[(6,[7,13]),(10,[2,8,14,18]),(15,[2,8,14,18]),(19,[6,13])])
  canopy(im,[(23,12),(25,9),(30,9),(30,6),(36,6),(36,8),(41,8),(41,11),(45,11),(46,14),(47,15),(47,22),(44,22),(43,25),(37,25),(35,23),(30,25),(26,23),(23,21),(22,17)],17,[(7,[29,35,39]),(11,[24,29,35,40]),(16,[23,29,35,40]),(20,[28,34,40])])
  canopy(im,[(12,5),(15,5),(15,2),(21,2),(21,0),(28,0),(28,2),(33,2),(33,5),(37,5),(37,11),(34,13),(33,17),(29,18),(26,16),(21,18),(16,16),(13,14),(11,10)],3,[(1,[20,26]),(5,[13,19,25,30]),(10,[12,17,23,29])])
 else:
  canopy(im,[(0,14),(2,14),(2,10),(5,10),(5,8),(10,8),(10,11),(14,11),(14,14),(17,15),(17,20),(14,20),(13,23),(9,23),(8,21),(4,22),(1,20),(0,18)],5,[(9,[3,8]),(13,[0,5,10]),(17,[2,7,12])])
  canopy(im,[(18,9),(22,9),(22,7),(27,7),(27,10),(30,10),(30,13),(31,13),(31,20),(28,20),(28,23),(23,23),(22,25),(17,23),(16,19),(15,16),(16,12)],7,[(8,[22,26]),(12,[16,21,26]),(17,[16,22,26]),(20,[20])])
  canopy(im,[(6,5),(9,5),(9,2),(14,2),(14,0),(20,0),(20,2),(24,2),(24,5),(27,5),(27,9),(25,12),(24,15),(19,16),(15,14),(11,16),(8,13),(6,12)],9,[(1,[13,18]),(4,[8,13,18,22]),(9,[7,12,17,21])])
 return im
def wattle():
 im=art(32,32);d=ImageDraw.Draw(im);shadow(d,16,27,12)
 poly(d,[(10,27),(13,24),(14,17),(10,13),(12,11),(16,16),(18,10),(20,11),(19,20),(24,15),(25,17),(19,23),(22,27),(18,28),(15,25),(13,28)],7)
 line(d,[(15,26),(16,22),(16,16)],6,2)
 canopy(im,[(1,10),(3,10),(3,6),(7,6),(7,3),(12,3),(12,1),(19,1),(19,3),(23,3),(23,5),(28,5),(28,8),(31,8),(31,16),(28,16),(28,20),(24,20),(22,23),(17,22),(16,20),(13,22),(8,20),(5,20),(3,17),(0,17),(0,13)],22,[(2,[8,13,18]),(6,[3,8,13,18,23]),(11,[0,5,10,15,20,25]),(16,[3,8,13,18,23])],True)
 return im
def grass_tree():
 im=art(32,32);d=ImageDraw.Draw(im);shadow(d,16,27,11)
 poly(d,[(11,27),(12,23),(12,17),(19,17),(20,23),(22,27),(18,29),(13,29)],7)
 line(d,[(14,26),(14,20),(15,16)],5,2);line(d,[(16,25),(16,20)],6);line(d,[(15,15),(15,0)],7,2);line(d,[(15,1),(15,12)],9)
 # Curved, angular leaf blades. Narrow but clustered and heavily shaded.
 for i,(x,y) in enumerate([(1,20),(0,16),(2,12),(4,7),(6,5),(10,3),(13,4),(18,4),(21,3),(26,6),(29,10),(31,14),(31,19),(27,24),(23,25),(7,25),(3,24)]):
  mid=(round((x+16)/2),max(5,y-5))
  line(d,[(16,17),mid,(x,y)],4,3)
  line(d,[(16,16),mid,(x,y)],3,2)
  line(d,[(mid[0],mid[1]-1),(x,y)],2)
  if i%3!=0:line(d,[(16,15),mid],1)
 return im
def tussock(seed=1):
 im=art(16,16);d=ImageDraw.Draw(im);shadow(d,8,12,7)
 for i,(x,y) in enumerate([(1,11),(0,8),(3,4),(4,7),(5,2),(7,4),(8,0),(9,3),(11,2),(13,5),(15,7),(14,11),(11,12),(4,13)]):
  mid=((x+8)//2,y+3)
  line(d,[(8,13),mid,(x,y)],4,2)
  line(d,[(8,12),mid,(x,y)],3)
  if i%3!=1:line(d,[mid,(x,y)],2)
  if i%3==0:d.point((x,y),fill=1)
 return im
def pandanus():
 im=art(32,32);d=ImageDraw.Draw(im);shadow(d,16,28,12)
 # Prop roots are the distinguishing feature. Keep clear gaps between them.
 for x in [5,9,13,20,25,28]:
  line(d,[(16,15),((16+x)//2,23),(x,29)],7,3)
  line(d,[(15,15),((15+x)//2,23),(x,28)],6)
 line(d,[(16,23),(16,8)],7,4);line(d,[(15,22),(15,10)],9,2)
 for i,(x,y) in enumerate([(0,15),(0,8),(4,3),(9,1),(15,0),(21,1),(28,3),(31,8),(31,15),(29,22),(22,24),(10,24),(3,22)]):
  m=(round((x+16)/2),max(2,4+y//4))
  poly(d,[(14,13),(m[0]-2,m[1]),(x,y),(m[0]+2,m[1]+2),(17,15)],4)
  line(d,[(16,12),m,(x,y)],3,2);line(d,[(m[0],m[1]-1),(x,y)],2)
  if i%3!=0:line(d,[(16,11),m],1)
 return im
def bottlebrush():
 im=art(16,16);d=ImageDraw.Draw(im);shadow(d,8,12,6)
 for (x,y) in [(2,8),(5,4),(10,5),(13,9),(8,2)]:
  line(d,[(8,13),(x,y)],4,2);line(d,[(8,12),(x,y)],3)
  poly(d,[(x-2,y),(x-2,y-3),(x-1,y-3),(x-1,y-4),(x+1,y-4),(x+1,y-3),(x+2,y-3),(x+2,y),(x+1,y+1),(x-1,y+1)],7)
  line(d,[(x-1,y-3),(x-1,y),(x+1,y)],10)
  d.point((x,y-2),fill=11)
 return im
def coral(kind=0):
 im=art(16,16);d=ImageDraw.Draw(im)
 poly(d,[(2,13),(4,11),(12,11),(15,13),(12,15),(4,15)],13)
 if kind==0:
  for path in [[(7,13),(7,7),(4,5),(4,2)],[(7,9),(11,7),(13,3)],[(7,10),(3,9),(1,6)],[(8,8),(8,2)],[(10,12),(12,11),(14,8)]]:
   line(d,path,5,3);line(d,path,3,2);line(d,[(x-1,y) for x,y in path],2)
   d.point((path[-1][0]-1,path[-1][1]),fill=1)
 else:
  for cx,cy in [(5,8),(10,6),(10,12)]:
   poly(d,[(cx-4,cy),(cx-3,cy-3),(cx+1,cy-4),(cx+4,cy-2),(cx+4,cy+1),(cx+2,cy+3),(cx-2,cy+3)],9)
   poly(d,[(cx-3,cy-1),(cx-1,cy-3),(cx+1,cy-3),(cx+3,cy-1),(cx+1,cy+1),(cx-2,cy+1)],7)
   line(d,[(cx-2,cy-2),(cx,cy-2),(cx,cy-1),(cx+2,cy-1)],6)
 return im
def veranda():
 # Original lower two rows under H&S corrugated roof. Same 64px footprint as H&S houses.
 im=art(64,32);d=ImageDraw.Draw(im)
 # weatherboard elevation: thin horizontal board lines and 1px dark structural outlines
 d.rectangle((7,0,56,19),fill=6);d.rectangle((8,0,55,18),fill=2)
 for y in (3,7,11,15):line(d,[(9,y),(54,y)],3)
 # two sash windows flanking single center door
 for x in (12,43):
  d.rectangle((x,3,x+10,14),fill=6);d.rectangle((x+1,4,x+9,12),fill=1);d.rectangle((x+2,5,x+8,11),fill=10)
  d.rectangle((x+2,5,x+7,9),fill=8);line(d,[(x+2,6),(x+7,6)],7);line(d,[(x+5,5),(x+5,11)],1);line(d,[(x+2,9),(x+8,9)],1)
 d.rectangle((27,3,36,19),fill=6);d.rectangle((28,4,35,18),fill=4);d.rectangle((29,5,34,13),fill=10);d.rectangle((30,6,33,10),fill=8);d.point((34,15),fill=1)
 # veranda decking with separate shade band, columns and cross braces
 d.rectangle((3,18,60,22),fill=6);d.rectangle((4,18,59,20),fill=3);line(d,[(4,18),(59,18)],1)
 for x in (5,24,39,58):
  d.rectangle((x,0,x+2,22),fill=6);line(d,[(x,0),(x,20)],1);line(d,[(x+1,2),(x+1,20)],2)
 for x0,x1 in [(7,25),(39,57)]:
  line(d,[(x0,10),(x1,10)],6,2);line(d,[(x0,9),(x1,9)],1)
  for x in range(x0+2,x1,4):line(d,[(x,11),(x,18)],1);line(d,[(x+1,11),(x+1,18)],4)
 # stumps, shade beneath building and front stair access
 poly(d,[(4,24),(11,23),(57,23),(61,25),(58,29),(8,29),(3,27)],15)
 for x in (9,21,43,53):d.rectangle((x,22,x+2,28),fill=6);line(d,[(x,22),(x,27)],4)
 d.rectangle((26,20,37,30),fill=6)
 for y in (21,24,27,30):line(d,[(27,y),(36,y)],1);line(d,[(27,y+1),(36,y+1)],3)
 return im
def tank():
 im=art(16,32);d=ImageDraw.Draw(im)
 poly(d,[(2,27),(5,24),(12,24),(15,27),(13,30),(4,30)],15)
 poly(d,[(1,8),(2,5),(5,3),(10,3),(14,6),(15,9),(15,25),(13,28),(3,28),(1,25)],6)
 d.rectangle((2,9,14,25),fill=13);d.rectangle((3,9,7,24),fill=12);d.rectangle((4,9,5,24),fill=11)
 for y in range(11,26,3):line(d,[(2,y),(14,y)],6);line(d,[(3,y-1),(13,y-1)],12)
 poly(d,[(2,8),(3,6),(6,4),(10,4),(13,6),(14,8),(11,10),(5,10)],11)
 line(d,[(5,5),(10,5),(13,7)],1);line(d,[(5,9),(11,9),(13,8)],13)
 d.rectangle((5,3,8,4),fill=6);d.rectangle((6,3,8,3),fill=12)
 return im
def banks():
 b=Bank('opal_bushland_v2',{7:EUC,8:WATTLE,9:BILLABONG,10:GRASS_SHORE,11:RED,12:ramp(0,{9:'ffb8a4',10:'e77366',11:'ffd0ad',7:'a53749'})})
 b.family('ochre_trail',ROUGH,{5:11})
 b.family('billabong_grass_bank',SHORE,{4:9,5:10},shore=True,grass=True)
 b.add('billabong_water',[swap(w,{4:9}) for w in words(0x12b)],0x1010,source='0x12B')
 for i in [0x00e,0x00f,0x012,0x013,0x014,0x015,0x022,0x023,0x024,0x025,0x026,0x027,0x01a,0x01b,0x01c,0x01d,0x01e,0x01f,0x028,0x029,0x02e,0x005]:
  b.ref('eucalypt_tone_native_forest',i,{0:7})
 b.sprite('ghost_gum',gum(),7);b.sprite('river_red_gum',gum(True),7);b.sprite('golden_wattle',wattle(),8)
 b.sprite('grass_tree',grass_tree(),7);b.sprite('native_tussock',tussock(),7,beh=2)
 b.sprite('bottlebrush',bottlebrush(),12)
 r=Bank('opal_red_centre_v2',{7:RED,8:OCHRE,9:DRY,10:BILLABONG,11:GRASS_SHORE,12:EUC})
 r.family('red_dirt',ROUGH,{5:7})
 # Existing H&S complete cliff/ledge parts remapped to sandstone colours, including stock corners,
 # vertical walls, ledges, outcrops and rock/sand equivalents (not generic rotated cliff quads).
 cliffids=[0x68,0x69,0x6a,0x6b,0x6c,0x6d,0x6e,0x6f,0x70,0x71,0x72,0x73,0x75,0x76,0x77,0x78,0x79,0x7a,0x7b,0x7c,0x7d,0x7e,0x7f,0x80,0x81,0x82,0x83,0x84,0x85,0x86,0x87,0x88,0x8a,0x8b,0x8c,0x8d,0x8e,0x8f,0x90,0x92,0x95,0x96,0x97,0x98,0x99,0x9a,0x9b,0x9d,0x9e,0x9f,0xa0,0xa2,0xa3,0xa4,0xa5,0xa6,0xa7,0xa8,0xa9,0xaa,0xab,0xac,0xad,0xae,0xaf,0xb0,0xb1,0xb2,0xb3,0xb4,0xb5,0xb6,0xb7,0xb8,0xb9,0xba,0xbb,0xbc]
 for i in cliffids:r.ref('sandstone_cliff_native',i,{1:8,5:7})
 for i in [0x68,0x69,0x6a,0x70,0x71,0x72,0x78,0x79,0x7a,0x83,0x84,0x85,0x86,0x87,0x8c,0x8d,0x8e,0x95,0x96,0x9d,0x9e,0x9f,0xb7]:
  r.add('sandstone_cliff_on_red_dirt',tuple(swap(w,{5:7}) for w in words(0xd9)[:4])+tuple(swap(w,{1:8}) for w in words(i)[4:]),A[i],source=f'0x{i:03X}')
 r.sprite('spinifex',tussock(),9,base=0xd9,beh=2)
 # The spinifex bases must use the new dirt palette, not the stock path.
 i=r.groups['spinifex'][0]-640;r.native[i]=tuple(swap(w,{5:7}) for w in r.native[i])
 r.sprite('dry_grass_tree',grass_tree(),9)
 r.sprite('outback_gum',gum(),12)
 c=Bank('opal_tropical_coast_v2',{7:REEF,8:BILLABONG,9:GRASS_SHORE,10:EUC,11:CORAL,12:WATTLE})
 c.family('coral_coast_sand_bank',SHORE,{4:7},shore=True)
 c.family('tropical_grass_bank',SHORE,{4:8,5:9},shore=True,grass=True)
 c.family('sand_trail',SAND)
 c.add('reef_water',[swap(w,{4:7}) for w in words(0x12b)],0x1015,source='0x12B')
 c.add('estuary_water',[swap(w,{4:8}) for w in words(0x12b)],0x1010,source='0x12B')
 c.sprite('pandanus',pandanus(),10)
 c.sprite('staghorn_coral',coral(0),11,base=0x12b,beh=0x15)
 c.sprite('plate_coral',coral(1),11,base=0x12b,beh=0x15)
 for nm in ('staghorn_coral','plate_coral'):
  i=c.groups[nm][0]-640;c.native[i]=tuple(swap(w,{4:7}) for w in c.native[i])
 c.sprite('coastal_grass',tussock(),12,base=0xdc)
 t=Bank('opal_country_town_v2',{7:ROOF,8:HOUSE,9:RED,10:EUC,11:WATTLE,12:DRY})
 t.family('country_dirt_lane',ROUGH,{5:9})
 for y,row in enumerate(((0x2c,0x2d,0x2d,0x2f),(0x34,0x35,0x35,0x37))):
  for x,src in enumerate(row):t.ref('corrugated_veranda_house',src,{3:7},x=x,y=y)
 t.sprite('veranda_lower',veranda(),8)
 t.sprite('rainwater_tank',tank(),8)
 t.sprite('wattle',wattle(),11)
 t.sprite('ghost_gum',gum(),10)
 t.sprite('grass_tree',grass_tree(),10)
 return b,r,c,t
class Scene:
 def __init__(self,bank,w,h,fill=1):
  self.bank=bank;self.w=w;self.h=h;self.grid=[[fill for x in range(w)] for y in range(h)]
 def set(self,x,y,mid):
  if 0<=x<self.w and 0<=y<self.h:self.grid[y][x]=mid
 def get(self,x,y):return self.grid[y][x]
 def patch(self,family,cells):
  # Treat outside scene as filled only if supplied in cells. Full mask normalized.
  cells=set(cells)
  for x,y in cells:
   mask=sum(bit for dx,dy,bit in [(0,-1,N),(1,0,E),(0,1,S),(-1,0,W),(1,-1,NE),(1,1,SE),(-1,1,SW),(-1,-1,NW)] if (x+dx,y+dy) in cells)
   self.set(x,y,self.bank.families[family][normalize(mask)])
 def sprite(self,name,x,y):
  for i in self.bank.groups[name]:
   a=self.bank.info[i-640]
   self.set(x+a['x'],y+a['y'],i)
 def ref(self,name,src,x,y):
  i=next(i for i in self.bank.groups[name] if self.bank.info[i-640]['source']==f'0x{src:03X}')
  self.set(x,y,i)
 def render(self):
  im=Image.new('RGB',(self.w*16,self.h*16))
  for y,row in enumerate(self.grid):
   for x,i in enumerate(row):im.paste(self.bank.render(i),(x*16,y*16))
  return im
 def save(self,name):
  im=self.render();im.save(ROOT/'previews'/f'{name}.png')
  (ROOT/'previews'/f'{name}.json').write_text(json.dumps(dict(primary='gTileset_Johto_General_Hns',secondary=self.bank.name,layout_version='hns',width=self.w,height=self.h,metatile_ids=self.grid,note='Visual demonstration; collision/elevation not assigned.'),indent=2)+'\n')
  return im
def demonstrate(b,r,c,t):
 a=Scene(b,24,18)
 # Actual stock H&S forest framing, new eucalypt palette version adjacent to new trees.
 for x in range(0,24,2):
  for src,dx,dy in [(0xe,0,0),(0xf,1,0),(0x1a,0,1),(0x1b,1,1),(0x24,0,2),(0x25,1,2)]:
   a.ref('eucalypt_tone_native_forest',src,x+dx,dy)
 # multi-width path, bends, a T, intersection and island of grass
 path={(x,y) for x in range(-1,25) for y in range(7,10)}
 path|={(x,y) for x in (10,11,12) for y in range(9,19)}
 path|={(x,y) for x in range(5,8) for y in range(4,8)}
 path-={(4,8),(5,8)}
 a.patch('ochre_trail',path)
 pond={(x,y) for x in range(15,23) for y in range(11,17)}-{(15,11),(22,11),(22,16),(15,16),(15,15),(16,15)}
 # Land-side shoreline: land neighbors painted using 47 masks, water itself is full water.
 land={(x,y) for x in range(-1,25) for y in range(-1,19)}-pond
 # Apply bank only around water (land center remains stock grass elsewhere).
 bank_near={pos for pos in land if any((pos[0]+dx,pos[1]+dy) in pond for dx in (-1,0,1) for dy in (-1,0,1))}
 for x,y in bank_near:
  mask=normalize(sum(bit for dx,dy,bit in [(0,-1,N),(1,0,E),(0,1,S),(-1,0,W),(1,-1,NE),(1,1,SE),(-1,1,SW),(-1,-1,NW)] if (x+dx,y+dy) in land))
  a.set(x,y,b.families['billabong_grass_bank'][mask])
 for x,y in pond:a.set(x,y,b.groups['billabong_water'][0])
 for n,x,y in [('ghost_gum',1,4),('river_red_gum',15,4),('golden_wattle',3,5),('golden_wattle',19,5),('grass_tree',22,5),('ghost_gum',0,11),('river_red_gum',5,11),('golden_wattle',3,14),('grass_tree',8,15),('ghost_gum',1,15)]:
  a.sprite(n,x,y)
 for x,y in [(3,11),(4,12),(8,10),(8,11),(9,11),(9,12),(5,15),(6,15),(7,15),(13,10),(14,10),(23,10),(2,6),(8,6),(23,17)]:
  a.sprite('native_tussock',x,y)
 for x,y in [(4,6),(9,6),(5,10),(14,17),(3,17)]:a.sprite('bottlebrush',x,y)
 yield '01_Bushland',a.save('01_Bushland')
 # A broad red earth landscape. The original H&S cliff art at native 16x16 is recolored,
 # not substituted by a generic wall or monolith.
 a=Scene(r,24,18)
 dirt={(x,y) for x in range(-1,25) for y in range(-1,19)}-{(x,y) for x in range(0,5) for y in range(12,18)}-{(x,y) for x in range(20,25) for y in range(11,19)}
 a.patch('red_dirt',dirt)
 # Use complete native reddish cliff source modules with stock IDs and matching shape.
 # The rectangular raised plateau is intentionally bordered in full.
 for y,seq in [(1,[0x80]+[0x81]*8+[0x82]),(2,[0x88]+[0x71]*8+[0x8a]),(3,[0x88]+[0x71]*8+[0x8a]),(4,[0x78]+[0x79]*8+[0x7a])]:
  for dx,src in enumerate(seq):a.ref('sandstone_cliff_on_red_dirt' if src in (0x78,0x79,0x7a) else 'sandstone_cliff_native',src,4+dx,y)
 # smaller rocky outcrops, actual H&S overlays on dirt and grass.
 for x,y,src in [(2,3,0xb7),(18,2,0xb7),(17,6,0xb7),(20,8,0xb7),(1,8,0xb7),(16,12,0xb7),(13,16,0xb7),(1,15,0x9f),(21,15,0x9f)]:
  a.ref('sandstone_cliff_native',src,x,y)
 for x,y in [(3,6),(5,7),(6,7),(7,7),(9,8),(13,7),(14,7),(14,8),(17,8),(18,8),(19,9),(3,9),(4,9),(5,10),(7,12),(8,12),(9,13),(10,13),(12,15),(16,14),(17,14),(19,14),(11,17),(17,16)]:
  a.sprite('spinifex',x,y)
 for x,y in [(1,12),(21,11)]:a.sprite('dry_grass_tree',x,y)
 for x,y in [(2,15),(21,15)]:a.sprite('outback_gum',x,y)
 yield '02_Red_Centre',a.save('02_Red_Centre')
 # Sand into water with both concave and convex edges, coves, an island and a sandbar.
 a=Scene(c,24,18,c.groups['reef_water'][0])
 land={(x,y) for x in range(-1,25) for y in range(-1,7)}
 land|={(x,y) for x in range(-1,8) for y in range(7,11)}
 land|={(x,y) for x in range(18,25) for y in range(7,10)}
 land-={(x,y) for x in range(10,15) for y in range(4,7)}
 land|={(x,y) for x in range(10,14) for y in range(12,15)}
 land|={(15,13),(16,13)}
 a.patch('coral_coast_sand_bank',land)
 # Grass/sand transition uses the separate H&S 47-piece sand trail family.
 grass={(x,y) for x in range(-1,25) for y in range(-1,3)}
 grass|={(x,y) for x in range(-1,5) for y in range(3,4)}|{(x,y) for x in range(18,25) for y in range(3,4)}
 sand=land-grass
 for x,y in grass:a.set(x,y,1)
 for x,y in sand:
  if any((x+dx,y+dy) in grass for dx in (-1,0,1) for dy in (-1,0,1)):
   m=normalize(sum(bit for dx,dy,bit in [(0,-1,N),(1,0,E),(0,1,S),(-1,0,W),(1,-1,NE),(1,1,SE),(-1,1,SW),(-1,-1,NW)] if (x+dx,y+dy) in sand))
   a.set(x,y,c.families['sand_trail'][m])
 for x,y in [(1,0),(5,0),(9,0),(15,0),(20,0)]:a.sprite('pandanus',x,y)
 for x,y in [(1,5),(3,5),(6,5),(8,4),(15,5),(17,5),(21,5),(22,6)]:a.sprite('coastal_grass',x,y)
 for i,(x,y) in enumerate([(1,13),(3,12),(4,15),(5,13),(8,12),(10,9),(12,8),(14,10),(17,11),(18,14),(19,12),(21,13),(22,16),(8,16),(12,16),(15,16)]):a.sprite('staghorn_coral' if i%3!=1 else 'plate_coral',x,y)
 yield '03_Tropical_Coast',a.save('03_Tropical_Coast')
 a=Scene(t,24,18)
 road={(x,y) for x in range(-1,25) for y in range(9,12)}
 road|={(x,y) for x in range(7,10) for y in range(7,10)}|{(x,y) for x in range(17,20) for y in range(7,10)}|{(x,y) for x in range(12,15) for y in range(11,19)}
 a.patch('country_dirt_lane',road)
 for x,y in [(5,3),(15,2)]:
  a.sprite('corrugated_veranda_house',x,y);a.sprite('veranda_lower',x,y+2);a.sprite('rainwater_tank',x+4,y+2)
 for x,y in [(1,3),(21,3),(1,13),(19,13)]:a.sprite('ghost_gum',x,y)
 for x,y in [(3,5),(12,4),(22,6),(4,13),(16,13)]:a.sprite('wattle',x,y)
 for x,y in [(10,6),(20,7),(8,15),(17,16)]:a.sprite('grass_tree',x,y)
 # reuse stock H&S fences, flowers and plants to integrate into the same regional visual language
 for x in range(2,12):a.set(x,1,0xe6 if x==2 else 0xe8 if x==11 else 0xe7)
 for x in range(14,22):a.set(x,0,0xe6 if x==14 else 0xe8 if x==21 else 0xe7)
 for x,y in [(4,7),(10,8),(14,6),(20,6),(7,13),(8,13),(16,16)]:a.set(x,y,4)
 yield '04_Country_Town',a.save('04_Country_Town')
def catalog(bank):
 # one catalog per terrain family: 47 exact masks, native resolution rendered at 3x.
 dpath=ROOT/'previews'
 font=ImageFont.load_default(size=12)
 for family,data in bank.families.items():
  im=Image.new('RGB',(9*70,6*76),'#202a30');d=ImageDraw.Draw(im)
  for j,mask in enumerate(MASKS):
   x=j%9*70+11;y=j//9*76+5;i=data[mask]
   im.paste(bank.render(i).resize((48,48),Image.Resampling.NEAREST),(x,y))
   d.text((x,y+49),f'{i:03X} / {mask:02X}',font=font,fill='white')
  im.save(dpath/f'{bank.name}_{family}_47.png')
 # Full indexed labeled metatile catalog (including all native-template refs and art).
 im=Image.new('RGB',(12*66,math.ceil(len(bank.native)/12)*68),'#202a30');d=ImageDraw.Draw(im)
 for j,info in enumerate(bank.info):
  x=j%12*66+8;y=j//12*68+2
  im.paste(bank.render(j+640).resize((48,48),Image.Resampling.NEAREST),(x,y));d.text((x,y+48),info['id'],font=font,fill='white')
 im.save(dpath/f'{bank.name}_catalog.png')
def mask_proof(bank,family,fill):
 # Original edge-case test scene, not a stock map. Every kind of path geometry exercised.
 s=Scene(bank,25,14,fill)
 shapes=[{(x,y) for x in range(1,6) for y in range(1,6)}-{(1,1),(2,1),(2,2),(4,4),(5,4)},
 {(x,3) for x in range(8,15)}|{(11,y) for y in range(1,6)},
 {(x,y) for x in range(17,23) for y in range(1,6)}-{(19,2),(19,3),(20,3)},
 {(x,10) for x in range(1,8)}|{(5,9),(5,8),(5,11),(5,12)},
 {(x,y) for x in range(9,15) for y in range(8,13)}-{(10,9),(13,11),(14,11)},
 {(18,9),(18,10),(19,10),(20,10),(20,11),(21,11),(22,11)}]
 s.patch(family,set.union(*shapes));return s.render()
if __name__=='__main__':
 bs=banks();results=[]
 for b in bs:results.append(b.save());catalog(b)
 # Validate all 256 neighborhoods normalize to a present family tile; no missing diagonal case.
 for b in bs:
  for name,f in b.families.items():
   assert set(f)==set(MASKS) and len(set(f.values()))==47
   for mask in range(256):assert normalize(mask) in f
 # Scene preview 2x nearest neighbour, all four maps.
 ims=list(demonstrate(*bs));out=Image.new('RGB',(1568,1236),'#202a30');d=ImageDraw.Draw(out);font=ImageFont.load_default(size=22)
 for i,(name,im) in enumerate(ims):
  x=12+i%2*780;y=12+i//2*612;d.text((x,y),name[3:].replace('_',' ').upper(),font=font,fill='white');out.paste(im.resize((768,576),Image.Resampling.NEAREST),(x,y+29))
 out.save(ROOT/'previews'/'V2_in_context.png')
 # Specific proof images with path, beach and grassy water shoreline inner/outer corners.
 sheet=Image.new('RGB',(824,1904),'#202a30');d=ImageDraw.Draw(sheet)
 for i,(bank,fam,fill) in enumerate([(bs[0],'ochre_trail',1),(bs[2],'coral_coast_sand_bank',bs[2].groups['reef_water'][0]),(bs[0],'billabong_grass_bank',bs[0].groups['billabong_water'][0]),(bs[2],'sand_trail',1)]):
  im=mask_proof(bank,fam,fill).resize((800,448),Image.Resampling.NEAREST)
  d.text((12,i*476+4),fam.upper(),font=font,fill='white');sheet.paste(im,((824-im.width)//2,i*476+26))
 sheet.save(ROOT/'previews'/'V2_corner_proof.png')
 (ROOT/'validation.json').write_text(json.dumps(dict(source='H&S 2.0.6 / 167aa6d537b109bb229c231ddce4616974c4da71',all_256_masks_tested=True,valid_unique_masks=47,banks=results),indent=2)+'\n')
 print(json.dumps(results,indent=2))
