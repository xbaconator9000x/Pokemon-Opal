from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import numpy as np, zipfile,struct,io,hashlib,json
ROOT=Path.cwd(); OUT=ROOT/'Gondara_Fire_Starter_Complete'; OUT.mkdir(exist_ok=True)
BATTLE=ROOT/'Gondara_Fire_Battle_V2.zip'
if not BATTLE.exists():BATTLE=ROOT/'approved_battle_pack/Gondara_Fire_Battle_V2.zip'
NAMES=['purin','pinura','purinina']; HEIGHTS=[16,21,30]
ORDER=['south_idle','south_step','north_idle','north_step','west_idle','west_step']
with zipfile.ZipFile(BATTLE) as z:
 for f in z.namelist():
  if '/' in f: (OUT/f).parent.mkdir(exist_ok=True,parents=True); (OUT/f).write_bytes(z.read(f))
def readpal(p):return [tuple(map(int,line.split())) for line in p.read_text().splitlines()[3:19]]
PAL=readpal(OUT/'purin/normal.pal'); SHINY=readpal(OUT/'purin/shiny.pal')
# Exact native-grid art. Polygon points are authored on the design grid and rasterized
# directly at the chosen integer pixel coordinates; no source illustration is resampled.
class Sprite:
 def __init__(self,stage,direction,step,icon=False):
  self.stage=stage; self.direction=direction; self.step=step
  self.h=HEIGHTS[stage] if not icon else [23,26,29][stage]
  self.w=([16,19,29] if direction!='west' else [19,26,32])[stage] if not icon else [26,30,32][stage]
  self.x0=(32-self.w)//2;self.y0=30-self.h if not icon else 31-self.h
  self.im=Image.new('P',(32,32));self.d=ImageDraw.Draw(self.im)
 def xy(self,p):
  x,y=p
  return (self.x0+round(x*(self.w-1)/31),self.y0+round(y*(self.h-1)/29))
 def poly(self,pts,c,o=None):self.d.polygon([self.xy(p) for p in pts],fill=c,outline=o)
 def ell(self,b,c,o=None):
  self.d.ellipse((self.xy(b[:2]),self.xy(b[2:])),fill=c,outline=o)
 def line(self,pts,c,w=1):self.d.line([self.xy(p) for p in pts],fill=c,width=w)
 def dot(self,x,y,c):self.d.point(self.xy((x,y)),fill=c)
 def flame(self,pts,inner,hot):
  self.poly(pts,11,1);self.poly(inner,13);self.poly(hot,14)
 def paw(self,x,y,w,h,near=True):
  # ground-contact claws and top planes; no independent body displacement
  self.ell((x,y,x+w,y+h),3 if not near else 4,1)
  if near:
   self.line([(x+2,y+h-1),(x+w-2,y+h-1)],6)
  else:self.dot(x+w//2,y+h-1,5)
 def spiral(self,cx,cy,r=4):
  # Broad, curling tail, with red/orange external edge and yellow inner curl.
  self.ell((cx-r,cy-r,cx+r,cy+r),11,1)
  self.ell((cx-r+1,cy-r+1,cx+r-1,cy+r-1),13)
  self.line([(cx+r-1,cy-1),(cx+r-1,cy+1),(cx,cy+r-1),(cx-r+1,cy+1),(cx-r+1,cy-1),(cx,cy-r+1),(cx+1,cy-1),(cx,cy)],10)
  self.dot(cx,cy+1,14)
 def marking(self,cx,cy):
  if self.stage==0:self.line([(cx-1,cy),(cx+1,cy-1),(cx+1,cy+1)],11)
  else:self.line([(cx-2,cy+1),(cx-2,cy-1),(cx,cy-2),(cx+2,cy-1),(cx+2,cy+1),(cx,cy+2),(cx-1,cy)],11)
 def ears(self,y):
  self.ell((3,y,10,y+8),4,1);self.ell((21,y,28,y+8),4,1)
  self.ell((5,y+2,8,y+6),7);self.ell((23,y+2,26,y+6),7)
 def south(self):
  s=self.stage;t=self.step
  # Tail is BEHIND the body; mostly hidden when facing camera.
  self.line([(18,9),(24,7),(26,4)],9,2 if s==2 else 1)
  self.spiral(26,5,4)
  # Far paws short and high behind shoulders.
  self.paw(6 if s<2 else 3,17,7,6,False);self.paw(19,17,7,6,False)
  self.ell((6 if s<2 else 2,4,25 if s<2 else 29,25),3,1)
  self.poly([(9,6),(19,5),(23,10),(22,15),(8,15),(7,11)],5)
  # Near forefeet. Alternate diagonal contact; one remains at ground baseline.
  self.paw(4 if s<2 else 2,23+(0 if t==0 else -2),9 if s<2 else 12,6,True)
  self.paw(19 if s<2 else 17,23,9 if s<2 else 12,6,True)
  if s==2:
   self.ell((0,11,11,25),4,1);self.ell((20,10,31,25),4,1)
   self.poly([(2,14),(6,12),(10,15),(9,20),(4,20)],5);self.poly([(22,14),(26,12),(29,15),(29,20),(23,20)],5)
   self.marking(5,17);self.marking(26,17)
  self.ears(8)
  # Crown is deliberately larger than the front face, as seen from an elevated camera.
  self.poly([(8,7),(12,5),(20,5),(25,9),(26,15),(24,20),(20,23),(11,23),(6,19),(5,13)],4,1)
  self.poly([(9,8),(14,6),(21,7),(24,10),(23,15),(19,17),(10,17),(7,13)],5)
  if s==2:
   self.flame([(5,14),(3,8),(6,10),(5,4),(10,8),(12,5),(13,0),(17,4),(19,1),(20,8),(27,4),(26,10),(29,9),(26,15),(22,18),(18,14),(13,16),(9,14)],[(7,12),(9,8),(12,10),(14,3),(17,6),(19,5),(21,11),(26,8),(24,14),(19,15),(15,12),(11,14)],[(12,12),(15,5),(17,9),(19,8),(21,12),(17,13)])
  else:
   self.flame([(9,12),(8,8),(11,9),(12,3),(15,5),(17,0),(21,5),(20,8),(24,6),(23,12),(19,15),(13,14)],[(11,11),(13,7),(15,9),(17,3),(19,7),(19,11),(22,9),(20,13),(15,12)],[(14,11),(17,6),(18,11)])
  # Very small eyes lower on the head; broad, separate devil muzzle, no bear brows.
  self.dot(10,17,6);self.dot(21,17,6)
  self.ell((9,17,11,18),1);self.ell((20,17,22,18),1)
  if s>0:self.dot(10,17,8);self.dot(21,17,8)
  self.poly([(11,18),(14,17),(18,17),(21,19),(20,22),(17,23),(14,23),(11,21)],6,2)
  self.ell((13,18,18,20),1)
  if s>0:self.line([(14,18),(16,18)],5)
  self.line([(12,22),(16,23),(20,22)],1)
  if s>0:self.dot(12,21,15);self.dot(20,21,15)
  # Small V patch on chest; both forefeet remain visible.
  self.line([(12,24),(16,26),(20,24)],8)
  self.dot(16,25,15)
 def north(self):
  s=self.stage;t=self.step
  self.paw(5 if s<2 else 2,9,9,6,False);self.paw(17 if s<2 else 19,9,9,6,False)
  self.paw(5,23-(2 if t else 0),9,6);self.paw(18,23,9,6)
  # Head points away toward top of map; ears have dark backs, NO facial features.
  self.ell((3,4,10,12),3,1);self.ell((21,4,28,12),3,1)
  self.poly([(7,6),(12,3),(20,3),(25,6),(26,12),(22,16),(9,16),(5,12)],4,1)
  self.poly([(9,6),(15,4),(20,5),(23,8),(20,11),(11,11)],5)
  # Wide top surface of neck and back overlays back of crown.
  self.poly([(8,10),(13,8),(19,8),(24,10),(28 if s==2 else 25,15),(28 if s==2 else 25,21),(23,25),(8,25),(3 if s==2 else 6,21),(3 if s==2 else 6,16)],4,1)
  self.poly([(8,13),(14,11),(20,11),(24,15),(23,20),(20,22),(11,22),(7,18)],5)
  if s==2:
   self.flame([(4,16),(2,11),(7,12),(6,5),(11,7),(14,0),(18,4),(21,1),(23,8),(28,5),(26,12),(30,12),(27,17),(22,18),(18,14),(14,17),(9,15)],[(6,14),(9,10),(10,7),(13,9),(15,3),(19,7),(21,5),(23,12),(26,10),(24,15),(19,13),(14,14)],[(12,11),(15,5),(18,8),(20,7),(21,12),(16,11)])
   self.marking(7,20);self.marking(24,20)
  else:
   self.flame([(10,13),(8,8),(12,9),(13,4),(16,5),(17,0),(21,4),(20,8),(24,7),(22,13),(18,15),(14,14)],[(11,11),(14,7),(16,9),(17,3),(19,7),(19,11),(21,10),(19,13),(15,12)],[(15,11),(17,6),(18,11)])
  # Tail rolls back over the rump and is seen from above.
  self.line([(16,20),(16,25),(19,26)],9,2 if s else 1)
  self.spiral(16,23,5 if s==2 else 4)
 def west(self):
  s=self.stage;t=self.step
  # Tail behind rump, raised. Draw first so body occludes stem naturally.
  self.line([(24,17),(28,10),(27,6)],9,2 if s else 1)
  self.spiral(26,7,5 if s==2 else 4)
  # Far feet staggered higher on screen; viewer sees their tops.
  self.paw(5+(2 if t else 0),18,7,6,False);self.paw(21-(2 if t else 0),18,7,6,False)
  # Torso elongated along world X; visible dorsal surface.
  self.poly([(8,8),(17,7),(23,9),(27,12),(29,18),(27,23),(22,25),(12,24),(7,20),(4,14)],3,1)
  self.poly([(10,9),(17,8),(23,10),(26,13),(25,17),(20,18),(12,17),(8,13)],5)
  self.poly([(22,18),(25,17),(27,19),(26,22),(22,23),(18,21)],4)
  self.paw(21+(1 if t else 0),23-(2 if t else 0),7,6,True)
  self.paw(6+(2 if t else 0),22,10 if s==2 else 8,7,True)
  if s==2:
   self.poly([(6,9),(11,7),(18,10),(20,16),(18,22),(14,26),(6,25),(3,19)],4,1)
   self.poly([(8,10),(12,9),(16,11),(17,15),(14,19),(7,18),(6,14)],5)
   self.marking(15,20)
  self.marking(23,19)
  if s==1:
   self.flame([(12,12),(14,7),(17,9),(19,5),(21,10),(24,7),(24,12),(21,15),(16,15)],[(14,12),(17,10),(19,8),(20,12),(23,10),(22,13),(18,14)],[(18,11),(19,9),(20,12)])
  # Head at LEFT, crown/top and far ear visible; downward projecting devil muzzle.
  self.ell((10,5,16,12),3,1);self.ell((11,7,14,10),7)
  self.poly([(3,7),(7,5),(12,6),(17,9),(18,15),(15,20),(10,23),(4,22),(1,19),(0,15),(1,11)],4,1)
  self.poly([(4,8),(8,6),(13,8),(15,11),(13,14),(8,16),(3,13)],5)
  self.ell((7,8,13,15),4,1);self.ell((8,9,11,12),7)
  if s==2:
   self.flame([(3,9),(5,4),(8,6),(10,0),(13,4),(16,1),(17,7),(22,4),(21,10),(24,8),(23,14),(19,16),(14,15),(10,13),(6,12)],[(5,9),(7,6),(10,8),(11,3),(14,6),(16,4),(18,10),(21,8),(20,13),(15,13),(11,11)],[(9,9),(11,5),(14,8),(16,7),(17,11),(12,10)])
  else:
   self.flame([(3,9),(5,5),(8,7),(10,0),(14,4),(13,7),(19,5),(17,11),(14,13),(9,12),(5,11)],[(6,9),(9,7),(10,3),(13,7),(16,7),(14,11),(10,10)],[(10,8),(11,5),(12,9)])
  # eye and nose remain distinct; big short muzzle points left and down.
  self.ell((4,14,6,16),6);self.ell((4,15,6,16),1)
  if s>0:self.dot(5,15,8)
  self.poly([(0,16),(3,15),(6,16),(9,19),(8,22),(4,22),(1,20)],6,2)
  self.ell((0,16,3,18),1)
  self.line([(2,21),(6,22),(8,20)],1)
  if s:self.dot(6,21,15)
  # Bead-black eye with a tiny lighter rim; draw after snout so it stays readable.
  self.ell((5,13,9,16),5)
  self.ell((5,14,8,16),1)
  if s>0:self.dot(6,14,8)
  self.line([(9,22),(12,24),(15,22)],8)
  self.dot(11,23,15)
 def render(self):
  getattr(self,self.direction)()
  a=np.asarray(self.im).copy()
  # Restore exact transparent ground margins even for the independently sized template.
  ys,xs=np.where(a!=0)
  assert (ys.min()==self.y0 and ys.max()==self.y0+self.h-1),(self.stage,self.direction,self.step,ys.min(),ys.max(),self.y0,self.h)
  return a

def image(a,pal):
 im=Image.fromarray(a.astype('uint8'),'P');im.putpalette([c for rgb in pal for c in rgb]);im.info['transparency']=0;return im
def save(a,path,pal):
 im=image(a,pal);im.save(path,bits=4,transparency=0)
 with Image.open(path) as test:
  assert test.mode=='P' and test.info['transparency']==0 and len(test.getpalette())==48 and np.array_equal(np.asarray(test),a)
  assert path.read_bytes()[24]==4
def tiled(a):
 h,w=a.shape;return bytes(int(a[y+dy,x+dx])|int(a[y+dy,x+dx+1])<<4 for y in range(0,h,8) for x in range(0,w,8) for dy in range(8) for dx in range(0,8,2))
def untile(b,h,w):
 a=np.zeros((h,w),np.uint8);i=0
 for y in range(0,h,8):
  for x in range(0,w,8):
   for dy in range(8):
    for dx in range(0,8,2):
     a[y+dy,x+dx]=b[i]&15;a[y+dy,x+dx+1]=b[i]>>4;i+=1
 return a
def raw(a,path):
 b=tiled(a);path.write_bytes(b);assert len(b)==a.size//2 and np.array_equal(a,untile(b,*a.shape))
def palfiles(pal,path):
 path.with_suffix('.pal').write_text('JASC-PAL\n0100\n16\n'+'\n'.join(' '.join(map(str,c)) for c in pal)+'\n')
 path.with_suffix('.gbapal').write_bytes(b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in pal))
 assert path.with_suffix('.gbapal').stat().st_size==32
# Shared Heart & Soul icon palette 0 verified from the official source pal0.pal.
ICONPAL=[(98,156,131),(131,131,115),(189,189,189),(255,255,255),(189,164,65),(246,246,41),(213,98,65),(246,148,41),(139,123,255),(98,74,205),(238,115,156),(255,180,164),(164,197,255),(106,172,156),(98,98,90),(65,65,65)]
# Semantic pixel remapping: gray outline/charcoal fur, warm red-orange-yellow flames, pink ears, cream patch.
ICONMAP=np.array([0,15,15,14,14,1,2,10,3,6,6,6,7,7,5,3],np.uint8)
all_frames={}; icons={}; report=[]
for s,sp in enumerate(NAMES):
 p=OUT/sp;f=p/'overworld_frames';f.mkdir(exist_ok=True)
 frames=[Sprite(s,d,i).render() for d in ['south','north','west'] for i in [0,1]]
 for k,a in enumerate(frames):
  assert a.min()==0 and a.max()<=15 and np.ptp(np.where(a!=0)[0])+1==HEIGHTS[s] and np.where(a!=0)[0].max()==29
  name=ORDER[k];save(a,f/(name+'.png'),PAL);save(a,f/(name+'_shiny.png'),SHINY);raw(a,f/(name+'.4bpp'))
 for i in [0,2,4]:
  assert not np.array_equal(frames[i],frames[i+1]);report.append({'species':sp,'direction':ORDER[i].split('_')[0],'changed_pixels':int(np.count_nonzero(frames[i]!=frames[i+1])),'visible_height':HEIGHTS[s],'bottom_row':29})
 sheet=np.hstack(frames);save(sheet,p/'overworld.png',PAL);save(sheet,p/'overworld_shiny.png',SHINY)
 # Heart & Soul -mwidth 4 -mheight 4: complete contiguous 32x32 metatiles in six-frame order.
 packed=b''.join(tiled(a) for a in frames);(p/'overworld.4bpp').write_bytes(packed);assert len(packed)==3072
 assert all(np.array_equal(untile(packed[i*512:(i+1)*512],32,32),a) for i,a in enumerate(frames))
 palfiles(PAL,p/'overworld_normal');palfiles(SHINY,p/'overworld_shiny')
 aicons=[ICONMAP[Sprite(s,'west',i,icon=True).render()] for i in (0,1)]
 for i,a in enumerate(aicons):
  save(a,p/f'icon_frame_{i+1}.png',ICONPAL);raw(a,p/f'icon_frame_{i+1}.4bpp')
 icon=np.vstack(aicons);save(icon,p/'icon.png',ICONPAL);raw(icon,p/'icon.4bpp');assert (p/'icon.4bpp').stat().st_size==1024
 (p/'icon_palette_index.txt').write_text('0\n')
 all_frames[sp]=frames;icons[sp]=aicons
 # Preview loop: four positions, each with four alternating steps; S/N alternate mirrored step, E mirrors W.
 for suffix,pal in [('normal',PAL),('shiny',SHINY)]:
  vis=[]
  for k in range(4):
   a,b=frames[(k%3)*2:(k%3)*2+2]
   if k==3:a,b=np.fliplr(frames[4]),np.fliplr(frames[5])
   seq=[a,b,a,np.fliplr(b) if k<2 else b]*2
   for arr in seq:vis.append(image(arr,pal).resize((192,192),Image.Resampling.NEAREST))
  vis[0].save(p/f'{sp}_walking_{suffix}.gif',save_all=True,append_images=vis[1:],duration=140,loop=0,transparency=0,disposal=2,optimize=False)
  with Image.open(p/f'{sp}_walking_{suffix}.gif') as g:assert g.n_frames>=16 and g.info['loop']==0
# Validate every original battle file, byte for byte.
with zipfile.ZipFile(BATTLE) as z:
 for n in z.namelist():
  if '/' in n:assert z.read(n)==(OUT/n).read_bytes()
(OUT/'validation.json').write_text(json.dumps(report,indent=2))
(OUT/'README.txt').write_text('''GONDARA / FIRE STARTERS — native follower and party assets
Purin, Pinura, Purinina. Native-grid artwork; no resized illustration.
Approved V2 battle PNGs, palettes and raw graphics are preserved byte-for-byte.
Each follower sheet: six 32x32 4-bit indexed frames in S idle/step, N idle/step, W idle/step order, 192x32 total. East mirrored by engine. Ground row 29; heights 16/21/30 px. Palette index 0 transparent. Normal and shiny identical pixel indices; separate overworld palettes retain the approved V2 cream-flame ramp. Raw graphics 3072 bytes in contiguous frame metatiles.
Party: one shared 32x64 two-frame icon sprite per species, iconPalIndex=0. Heart & Soul shared palette from graphics/pokemon/icon_palettes/pal0.pal; no separate shiny icons.
Suggested configuration: SIZE_32x32, sAnimTable_Following, 4x4 tile metatiles, suitable SHADOW_SIZE and TRACKS metadata (not set here).
Perspective informed by the source game's Houndour, Houndoom and Mightyena follower assets and the approved Gondara water V2 sheet. No reference species graphics included in the deliverable.
All assets format-validated and visually reviewed; not integrated or tested in a built ROM. Footprints not included.
''')
# Preview and animated comparison; all exact integer scaling.
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
W,H=1240,1050;can=Image.new('RGB',(W,H),'#e8eee4');d=ImageDraw.Draw(can);d.text((26,18),'GONDARA / FIRE STARTERS',font=ft(32,True),fill='#253b36');d.text((27,60),'Native GBA follower sprites  •  32 × 32 frames  •  4bpp',font=ft(18),fill='#4f6151')
labels=['S idle','S step','N idle','N step','W idle','W step','Icon 1','Icon 2'];xs=[190+i*128 for i in range(8)]
for x,l in zip(xs,labels):d.text((x+23,104),l,font=ft(15,True),fill='#30473c')
for s,sp in enumerate(NAMES):
 y=133+s*300
 d.rounded_rectangle((20,y,1222,y+286),radius=12,fill='#f7faf3',outline='#c0d0b8',width=2)
 d.text((35,y+20),sp.capitalize(),font=ft(19,True),fill='#293b38');d.text((35,y+49),f'{HEIGHTS[s]} px high',font=ft(15),fill='#586c53')
 for r,pal in enumerate([PAL,SHINY]):
  yy=y+8+r*136
  d.text((35,yy+92),'NORMAL' if r==0 else 'SHINY',font=ft(14,True),fill='#a34732' if r==0 else '#8d7651')
  for i,a in enumerate(all_frames[sp]):
   x=xs[i];d.rectangle((x,yy,x+127,yy+127),fill='#bbd5a9',outline='#a8c29b');im=image(a,pal).convert('RGBA').resize((128,128),Image.Resampling.NEAREST);can.paste(im,(x,yy),im)
  if r==0:
   for i,a in enumerate(icons[sp]):
    x=xs[i+6];im=image(a,ICONPAL).convert('RGBA').resize((128,128),Image.Resampling.NEAREST);can.paste(im,(x,yy),im)
  else:d.text((xs[6]+6,yy+37),'Shared icon',font=ft(14,True),fill='#546556');d.text((xs[6]+6,yy+59),'palette 0',font=ft(14),fill='#546556')
can.save(ROOT/'Gondara_Fire_Follower_Preview.png')
# A single four-direction loop, three species in a row; normal / shiny stacked.
gif=[]
for j in range(32):
 direction=j//8;k=j%4
 c=Image.new('RGB',(600,420),'#e8eee4');dr=ImageDraw.Draw(c);dr.text((16,8),'FIRE STARTERS • '+['SOUTH','NORTH','WEST','EAST'][direction],font=ft(19,True),fill='#293b38')
 for s,sp in enumerate(NAMES):
  x=12+s*196;dr.text((x+40,36),sp.capitalize(),font=ft(15,True),fill='#293b38')
  a,b=all_frames[sp][(direction%3)*2:(direction%3)*2+2]
  if direction==3:a,b=np.fliplr(all_frames[sp][4]),np.fliplr(all_frames[sp][5])
  ar=([a,b,a,np.fliplr(b) if direction<2 else b])[k]
  for r,pal in enumerate([PAL,SHINY]):
   yy=58+175*r;dr.rectangle((x,yy,x+184,yy+163),fill='#bbd5a9')
   im=image(ar,pal).convert('RGBA').resize((160,160),Image.Resampling.NEAREST);c.paste(im,(x+12,yy),im)
 gif.append(c)
gif[0].save(ROOT/'Gondara_Fire_Walking.gif',save_all=True,append_images=gif[1:],duration=140,loop=0,disposal=2)
with zipfile.ZipFile(ROOT/'Gondara_Fire_Starter_Complete.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(OUT.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(OUT))
 for p in [ROOT/'Gondara_Fire_Follower_Preview.png',ROOT/'Gondara_Fire_Walking.gif']:z.write(p,p.name)
 z.write(BATTLE,'approved_battle_pack/Gondara_Fire_Battle_V2.zip')
 z.write(Path(__file__),'source/draw_followers.py')
print(json.dumps(report,indent=2));print('All format checks passed; battle files preserved.')
