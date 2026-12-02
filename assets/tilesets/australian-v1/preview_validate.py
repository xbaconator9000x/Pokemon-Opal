"""Render original demonstration layouts from the actual H&S 2.0.6 palette and tile references.
Usage: python preview_validate.py /path/to/pokehns-expansion [--gbagfx /path/to/gbagfx]
"""
from pathlib import Path
import argparse, json, struct, subprocess, tempfile, hashlib, math
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('hns',type=Path);parser.add_argument('--gbagfx',type=Path)
args=parser.parse_args()
PRIMARY=args.hns/'data/tilesets/primary/johto_general_hns'
BANKS=ROOT/'data/tilesets/secondary'
PREV=ROOT/'previews'
def u16(b):return struct.unpack('<'+'H'*(len(b)//2),b)
@lru_cache(None)
def png(p):return Image.open(p/'tiles.png')
@lru_cache(None)
def pal(p,n):return [tuple(map(int,l.split())) for l in (p/'palettes'/f'{n:02}.pal').read_text().splitlines()[3:19]]
@lru_cache(None)
def tile(bank,w):
 t=w&1023;idx=w>>12;source=PRIMARY if t<640 else bank;palette=pal(PRIMARY if idx<7 else bank,idx);t=t if t<640 else t-640
 im=png(source);x=t%16*8;y=t//16*8
 assert y<im.height
 crop=im.crop((x,y,x+8,y+8));out=Image.new('RGBA',(8,8));out.putdata([(*palette[k],255 if k else 0) for k in crop.getdata()])
 if w&1024:out=out.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 if w&2048:out=out.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 return out
@lru_cache(None)
def meta(bank,i):
 p=PRIMARY if i<640 else bank;j=i if i<640 else i-640
 data=(p/'metatiles.bin').read_bytes();words=struct.unpack_from('<8H',data,j*16)
 out=Image.new('RGB',(16,16),(0,0,0))
 for k,w in enumerate(words):
  t=tile(bank,w);out.paste(t,(k%2*8,(k%4)//2*8),t)
 return out
def check(bank):
 im=png(bank); assert im.mode=='P' and im.size==(128,192) and im.getextrema()[1]<=15
 raw=(bank/'tiles.png').read_bytes();assert raw[24]==4 and raw[25]==3, 'PNG must be indexed four-bit'
 assert len(im.getpalette())==48
 for i in range(13):
  p=pal(bank,i);assert len(p)==16 and all(len(c)==3 and all(0<=x<=255 for x in c) for c in p)
 m=u16((bank/'metatiles.bin').read_bytes());a=u16((bank/'metatile_attributes.bin').read_bytes())
 assert len(m)%8==0 and len(m)//8==len(a)<=384
 for w in m:
  assert (w&1023)<1024 and (w>>12)<13
  assert (w&1023)<640 or (w>>12)>=7
  t=tile(bank,w)
 for at in a: assert at>>12 in (0,1,2) and at&0xF00==0
 ids=json.loads((bank/'metatiles.json').read_text());assert len(ids)==len(a)
 for i,entry in enumerate(ids):
  assert int(entry['id'],16)==i+640
  assert entry['behavior']==a[i]&255 and entry['layer']==a[i]>>12
 # native GBA 4bpp packing: 32 bytes / 8x8 tile, low nibble first.
 packed=bytearray()
 for ty in range(0,im.height,8):
  for tx in range(0,im.width,8):
   v=list(im.crop((tx,ty,tx+8,ty+8)).getdata());packed.extend(v[j]|v[j+1]<<4 for j in range(0,len(v),2))
 assert len(packed)==384*32
 if args.gbagfx:
  with tempfile.TemporaryDirectory() as tmp:
   tmp=Path(tmp);p=tmp/'tiles.4bpp'
   subprocess.run([str(args.gbagfx.resolve()),str(bank/'tiles.png'),str(p)],check=True)
   assert p.read_bytes()==packed,'Native converter disagrees with raw 4bpp serialization'
   for i in range(13):
    out=tmp/f'{i}.gbapal';subprocess.run([str(args.gbagfx.resolve()),str(bank/'palettes'/f'{i:02}.pal'),str(out)],check=True)
    assert len(out.read_bytes())==32
    expected=struct.pack('<16H',*[r>>3 | (g>>3)<<5 | (b>>3)<<10 for r,g,b in pal(bank,i)])
    assert out.read_bytes()==expected,'native palette conversion disagrees'
 return dict(bank=bank.name,metatiles=len(a),valid=True,png_bits=4,raw_bytes=len(packed),raw_sha256=hashlib.sha256(packed).hexdigest(),native_gbagfx=bool(args.gbagfx))
class Scene:
 def __init__(self,name,fill=0x001,w=20,h=13):
  self.bank=BANKS/name;self.w=w;self.h=h;self.data=[[fill]*w for _ in range(h)]
  self.index={}
  for m in json.loads((self.bank/'metatiles.json').read_text()):self.index.setdefault(m['asset'],[]).append(m)
 def ground(self,name,x,y):
  self.place(name,x,y)
 def fill(self,name,x,y,w,h):
  for yy in range(y,y+h):
   for xx in range(x,x+w):self.place(name,xx,yy)
 def place(self,name,x,y):
  for m in self.index[name]:
   xx=x+m['x'];yy=y+m['y'];assert 0<=xx<self.w and 0<=yy<self.h
   self.data[yy][xx]=int(m['id'],16)
 def primary(self,id,x,y,w=1,h=1):
  for yy in range(y,y+h):
   for xx in range(x,x+w):self.data[yy][xx]=id
 def save(self):
  out=Image.new('RGB',(self.w*16,self.h*16))
  for y,row in enumerate(self.data):
   for x,i in enumerate(row):out.paste(meta(self.bank,i),(x*16,y*16))
  out.save(PREV/(self.bank.name+'_scene_native.png'))
  # Collision-free review layout is NOT a playable map. IDs provided for reproduction in Porymap.
  (PREV/(self.bank.name+'_scene.json')).write_text(json.dumps(dict(primary='gTileset_Johto_General_Hns',secondary=self.bank.name,layout_version='hns',width=self.w,height=self.h,metatile_ids=self.data,note='Visual demo only; collision/elevation and warps must be configured by mapper.'),indent=2)+'\n')
  return out
def scenes():
 b=Scene('opal_bushland')
 # Use the stock H&S sandy trail across the center as a real style cross-check.
 for xx in range(20):
  for yy,mid in [(6,0xD1),(7,0xD9),(8,0xE1)]: b.primary(mid,xx,yy)
 # Small native vegetation trail, mix new plant silhouettes with H&S ground.
 for x,y in [(1,0),(11,0),(17,0),(2,9),(14,9)]:b.place('ghost_gum',x,y)
 for x,y in [(5,1),(5,9),(17,9)]:b.place('river_red_gum',x,y)
 for x,y in [(9,2),(1,4),(12,9)]:b.place('golden_wattle',x,y)
 for x,y in [(15,1),(3,4),(9,9)]:b.place('grass_tree',x,y)
 for x,y in [(0,4),(4,5),(8,5),(14,5),(18,5),(1,11),(17,12)]:b.place('native_scrub',x,y)
 for x,y in [(6,4),(7,4),(6,5),(7,5),(8,4),(8,5),(13,4),(14,4),(14,5),(15,5)]:b.place('tussock',x,y)
 b.place('fallen_log',4,5);b.place('banksia',11,4);b.place('bottlebrush',12,5);b.place('sandstone_boulder',9,5)
 a=Scene('opal_red_centre',0x284)
 # Red-earth landscape; grass transition at perimeter and high rock formations.
 for x in range(20):a.ground('red_dirt_alt',x,0)
 for y in range(1,13):
  for x in range(20):
   if (x*7+y*3)%9==0:a.ground('red_dirt_alt',x,y)
 for x,y in [(2,1),(9,1),(15,2)]:a.place('monolith',x,y)
 for x in range(6,12):a.place('cliff_'+('left' if x==6 else 'right' if x==11 else 'middle'),x,4)
 for x,y in [(1,5),(3,9),(15,7),(12,10),(17,10),(8,11),(5,5)]:a.place('red_boulder',x,y)
 for x,y in [(0,3),(2,7),(6,7),(7,8),(11,6),(14,9),(15,11),(19,8),(1,11),(5,10),(18,5),(10,8)]:a.place('spinifex',x,y)
 for x,y in [(5,11),(13,7),(17,7),(0,12)]:a.place('dry_shrub',x,y)
 # Edge shapes on grass at the lower-right corner to test red patch stitching.
 for yy in range(10,13):
  for xx in range(16,20):
   if (xx,yy)!=(17,10):a.primary(1,xx,yy)
 a.place('red_NW',16,10);a.place('red_N',17,10);a.place('red_NE',18,10);a.place('red_W',16,11);a.place('red_center',17,11);a.place('red_E',18,11);a.place('red_SW',16,12);a.place('red_S',17,12);a.place('red_SE',18,12)
 c=Scene('opal_tropical_coast')
 # Native water vs new reef fill; coastline is a visual sample, use actual H&S shoreline tiles in maps.
 c.primary(0xDC,0,5,20,1);c.primary(0x11D,0,6,20,1);c.primary(0x051,0,7,20,6);c.fill('reef_shallows',3,8,14,5)
 for x in range(3,17):c.place('reef_'+('NW' if x==3 else 'NE' if x==16 else 'N'),x,8)
 for y in range(9,13):c.place('reef_W',3,y);c.place('reef_E',16,y)
 for x,y in [(0,0),(4,1),(11,0),(16,2)]:c.place('pandanus',x,y)
 for x,y in [(7,0),(0,3),(13,3)]:c.place('mangroves',x,y)
 for x,y in [(0,7),(17,7)]:c.place('mangrove_water',x,y)
 for idx,(x,y) in enumerate([(4,9),(5,11),(7,10),(9,9),(11,11),(14,10),(15,12),(15,9),(6,12),(13,12),(8,12)]):c.place(('staghorn_coral','brain_coral','plate_coral')[idx%3],x,y)
 for x,y in [(4,10),(10,9),(15,11)]:c.place('reef_sandbar',x,y)
 for x,y in [(3,4),(9,4),(12,4),(18,4)]:c.place('shell',x,y)
 for x,y in [(4,4),(10,4),(16,4),(7,4)]:c.place('coastal_tussock',x,y)
 t=Scene('opal_country_town')
 for yy in range(6,9):
  for xx in range(20):t.primary((0xD1,0xD9,0xE1)[yy-6],xx,yy)
 t.place('queenslander',2,1);t.place('weatherboard_cottage',9,1);t.place('corrugated_shed',15,2);t.place('rainwater_tank',7,1);t.place('rainwater_tank',17,4);t.place('windmill',12,0);t.place('wildlife_sign',8,9)
 for x in range(1,7):t.place('wire_fence' if x not in (1,6) else ('fence_left' if x==1 else 'fence_right'),x,10)
 for x in range(12,19):t.place('wire_fence' if x not in (12,18) else ('fence_left' if x==12 else 'fence_right'),x,9)
 for y in range(9,13):t.place('fence_vertical',0,y)
 # Create an impromptu yard using native grass only; preserve the building silhouette.
 return [(s.bank.name,s.save()) for s in [b,a,c,t]]
if __name__=='__main__':
 results=[check(b) for b in sorted(BANKS.iterdir())]
 (ROOT/'validation.json').write_text(json.dumps(results,indent=2)+'\n')
 imgs=scenes()
 canvas=Image.new('RGB',(1320,946),'#1c302d');d=ImageDraw.Draw(canvas);font=ImageFont.load_default(size=24);small=ImageFont.load_default(size=15)
 d.text((20,16),'POKEMON OPAL   /   AUSTRALIAN OUTDOOR BANKS',font=font,fill='#e9eddc')
 for i,(name,im) in enumerate(imgs):
  x=20+i%2*650;y=62+i//2*435;d.text((x,y),name.replace('opal_','').replace('_',' ').upper(),font=small,fill='#e9eddc')
  canvas.paste(im.resize((640,416),Image.Resampling.NEAREST),(x,y+20))
 canvas.save(PREV/'Australian_tilesets_in_context.png')
 print(json.dumps(results,indent=2))
