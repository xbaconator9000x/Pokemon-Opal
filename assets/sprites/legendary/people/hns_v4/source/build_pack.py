from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np
import struct, subprocess, json, hashlib, shutil, tempfile
ROOT=Path(__file__).resolve().parents[1]
S=ROOT/'graphics/pokemon/people'; SUP=ROOT/'supplemental'; SUP.mkdir(exist_ok=True)
RAW=SUP/'compiled'; RAW.mkdir(exist_ok=True)
IM=SUP/'individual'; IM.mkdir(exist_ok=True)
P=SUP/'palettes'; P.mkdir(exist_ok=True)
OLD=ROOT.parent/'audit/people'
REFS=ROOT.parent/'audit'
CORE=Path('/tmp/people-gbagfx-check')
def palette(f):
 l=f.read_text().splitlines(); assert l[:3]==['JASC-PAL','0100','16']; a=[int(c) for ln in l[3:] for c in ln.split()]; assert len(a)==48; return a
def png(im,path,pal=None):
 im=im.copy()
 if pal is not None:im.putpalette(pal)
 im.save(path,bits=4,transparency=0,optimize=False)
 return path
for n in ('normal','shiny','overworld_normal','overworld_shiny'):
 shutil.copyfile(S/(n+'.pal'),P/(n+'.pal'))
shutil.copyfile(REFS/'pal0.pal',P/'icon_shared_pal0.pal')
pal=palette(S/'normal.pal');shiny=palette(S/'shiny.pal');owpal=palette(S/'overworld_normal.pal');owshiny=palette(S/'overworld_shiny.pal');iconpal=palette(P/'icon_shared_pal0.pal')
front=Image.open(S/'anim_front.png');back=Image.open(S/'back.png');follower=Image.open(S/'overworld.png');icon=Image.open(S/'icon.png')
assets={n:S/(n+'.png') for n in ('anim_front','back','overworld','icon','footprint')}
for n,im,cp in [('anim_front',front,shiny),('back',back,shiny),('overworld',follower,owshiny)]:
 assets[n+'_shiny']=png(im,IM/(n+'_shiny.png'),cp)
for i in range(2):
 f=front.crop((0,i*64,64,(i+1)*64)); k='front_'+str(i+1)
 assets[k]=png(f,IM/(k+'.png'),pal); assets[k+'_shiny']=png(f,IM/(k+'_shiny.png'),shiny)
 i0=icon.crop((0,i*32,32,(i+1)*32));k='icon_'+str(i+1);assets[k]=png(i0,IM/(k+'.png'),iconpal)
order=['south_idle','south_step','north_idle','north_step','west_idle','west_step']
for i,k in enumerate(order):
 f=follower.crop((i*32,0,(i+1)*32,32));assets[k]=png(f,IM/(k+'.png'),owpal);assets[k+'_shiny']=png(f,IM/(k+'_shiny.png'),owshiny)
def packed_png_rows(a,depth):
 h,w=a.shape
 if depth==4:return bytes((int(a[y,x])<<4)|int(a[y,x+1]) for y in range(h) for x in range(0,w,2))
 return bytes(sum(int(a[y,x+i])<<(7-i) for i in range(8)) for y in range(h) for x in range(0,w,8))
def tiles(a,depth,mw,mh):
 h,w=a.shape;out=bytearray()
 for my in range(0,h,mh*8):
  for mx in range(0,w,mw*8):
   for ty in range(my,my+mh*8,8):
    for tx in range(mx,mx+mw*8,8):
     for y in range(ty,ty+8):
      if depth==4:
       for x in range(tx,tx+8,2):out.append(int(a[y,x])|(int(a[y,x+1])<<4))
      else:out.append(sum(int(a[y,tx+i])<<i for i in range(8)))
 return bytes(out)
def untile(b,w,h,depth,mw,mh):
 ar=np.zeros((h,w),dtype=np.uint8);k=0
 for my in range(0,h,mh*8):
  for mx in range(0,w,mw*8):
   for ty in range(my,my+mh*8,8):
    for tx in range(mx,mx+mw*8,8):
     for y in range(ty,ty+8):
      if depth==4:
       for x in range(tx,tx+8,2):ar[y,x]=b[k]&15;ar[y,x+1]=b[k]>>4;k+=1
      else:
       for x in range(tx,tx+8):ar[y,x]=(b[k]>>(x-tx))&1
       k+=1
 assert k==len(b);return ar
metrics={}; comparisons={}
with tempfile.TemporaryDirectory() as td:
 t=Path(td);src=t/'indexed_rows.bin';dst=t/'upstream.bin'
 for n,p in assets.items():
  im=Image.open(p);a=np.array(im);w,h=im.size;depth=1 if n=='footprint' else 4;mw=mh=4 if n in ('overworld','overworld_shiny') else 1
  assert im.mode=='P' and p.read_bytes()[24:26]==bytes([depth,3])
  assert len(im.getpalette())==3*(2**depth)
  assert a.max()<2**depth
  if depth==4:assert im.info.get('transparency')==0
  if n.startswith('icon'):assert im.getpalette()==iconpal
  elif n=='footprint':assert (w,h)==(16,16)
  elif n.startswith('overworld') or n.split('_')[0] in ('south','north','west'):
   assert im.getpalette()==(owshiny if n.endswith('_shiny') else owpal)
  else:assert im.getpalette()==(shiny if n.endswith('_shiny') else pal)
  b=tiles(a,depth,mw,mh); assert len(b)==w*h*depth//8 and np.array_equal(untile(b,w,h,depth,mw,mh),a)
  (RAW/(n+f'.{depth}bpp')).write_bytes(b)
  src.write_bytes(packed_png_rows(a,depth))
  subprocess.run([str(CORE),'tile',str(src),str(dst),str(w),str(h),str(depth),str(mw),str(mh)],check=True)
  assert b==dst.read_bytes(),n
  metrics[n]={'dimensions':[w,h],'indexed_depth':depth,'used_visible_colours':int(len(set(a.ravel())-{0})),'raw_bytes':len(b),'roundtrip':True,'upstream_byte_match':True}
 for p in P.glob('*.pal'):
  a=palette(p)
  if not p.name.startswith('icon'): # other authored colors 5-bit expanded or trusted previous shiny
   assert all(0<=c<=255 for c in a)
  b=b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((bl>>3)<<10)) for r,g,bl in zip(a[::3],a[1::3],a[2::3]))
  src.write_bytes(bytes(a))
  subprocess.run([str(CORE),'pal',str(src),str(dst)],check=True)
  assert len(b)==32 and b==dst.read_bytes()
  (RAW/(p.stem+'.gbapal')).write_bytes(b);comparisons[p.name]={'bytes':32,'upstream_byte_match':True}
for n,p in assets.items():
 if n.endswith('_shiny'):assert np.array_equal(np.array(Image.open(p)),np.array(Image.open(assets[n[:-6]]))),n
assert front.size==(64,128) and back.size==(64,64) and follower.size==(192,32) and icon.size==(32,64)
assert all((S/n).read_bytes()==(OLD/n).read_bytes() for n in ('footprint.png','shiny.pal','overworld_shiny.pal'))
f=np.array(follower).reshape((32,6,32)).transpose(1,0,2)
bbox=[Image.fromarray(a).getbbox() for a in f]
assert all(b[1]==3 and b[3]==30 for b in bbox),bbox
assert all(np.array_equal(f[i,:23],f[i+1,:23]) for i in (0,2,4))
diffs=[int(np.count_nonzero(f[i]!=f[i+1])) for i in (0,2,4)]
assert min(diffs)>0
def isolated(im):
 a=np.array(im); m=(a>=6)&(a<=13);p=np.pad(a,1);iso=m.copy()
 for part in [p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]]:iso &= part!=a
 return {'pixels':int(m.sum()),'isolated_same_colour':int(iso.sum()),'fraction':round(float(iso.sum()/m.sum()),4)}
def frontdiff(im):
 a=np.array(im);return int(np.count_nonzero(a[:64]!=a[64:]))
def stats(im):return {'front_frame_changed_pixels':frontdiff(im),'opal_cluster_diagnostic':isolated(im)}
v3=Image.open(OLD/'anim_front.png')
report={'native_assets':metrics,'palette_checks':comparisons,'upstream_conversion_core_checks':len(metrics)+len(comparisons),'upstream_reference_commit':'167aa6d537b109bb229c231ddce4616974c4da71','upstream_icon_shared_pal_index':0,'normal_shiny_index_identity':True,'unchanged_v3_files':['footprint.png','shiny.pal','overworld_shiny.pal'],'follower_frame_order':order,'follower_heights':[b[3]-b[1] for b in bbox],'follower_anchor_rows':[b[3]-1 for b in bbox],'follower_idle_step_changed_pixels':diffs,'follower_first_23_rows_unchanged':True,'art_diagnostics':{'v3':stats(v3),'v4':stats(front)},'full_rom_emulator_integration':'not performed','full_png_cli':'not compiled (missing libpng development headers); exact upstream WriteTileImage and WriteGbaPalette compiled and exercised; independently decoded PNG indices','artistic_review':'Direct reference inspection at native and integer magnification: clearer grouped opal flashes, cropped asymmetric rear, foreshortened head-dominant followers with visible crown/shoulder tops, true lateral direction and staggered feet. Qualitative assessment, subject to owner approval.'}
(ROOT/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('native_assets','palette_checks')},indent=2))
# Presentation preview from actual indexed PNG assets only.
fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
boldpath='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font=lambda size:ImageFont.truetype(fontpath,size)
bold=lambda size:ImageFont.truetype(boldpath,size)
BG='#e4e9e5'; TEXT='#19232a'; SUB='#526265'; RULE='#b9c7be'
canvas=Image.new('RGB',(1040,1020),BG);d=ImageDraw.Draw(canvas)
def put(a,x,y,scale=1):
 a=a.convert('RGBA').resize((a.width*scale,a.height*scale),Image.Resampling.NEAREST)
 canvas.paste(a,(x,y),a)
def label(x,y,s,f=18,fill=SUB):d.text((x,y),s,font=font(f),fill=fill)
d.text((28,20),'PEOPLE | Heart & Soul sprite pack V4',font=bold(28),fill=TEXT)
label(30,59,'Psychic / Fighting  •  actual 4bpp indexed pixels  •  nearest-neighbour display')
label(30,110,'Normal battle sprites  |  4×',22,TEXT)
for i,(a,n) in enumerate([(front.crop((0,0,64,64)),'Front idle'),(front.crop((0,64,64,128)),'Front alternate'),(back,'Cropped rear')]):
 x=72+i*320;put(a,x,144,4);label(x+3,404,n)
d.line((28,440,1012,440),fill=RULE)
label(30,456,'Shiny battle sprites  |  3×',22,TEXT)
fs=Image.open(assets['anim_front_shiny']);bs=Image.open(assets['back_shiny'])
for i,a in enumerate([fs.crop((0,0,64,64)),fs.crop((0,64,64,128)),bs]):put(a,88+i*224,482,3)
for i,a in enumerate([icon.crop((0,0,32,32)),icon.crop((0,32,32,64))]):put(a,800+i*100,513,2)
label(800,588,'Shared icon palette 0',16)
label(800,620,'Battle, native 1×:',16)
put(front.crop((0,0,64,64)),822,641);put(back,900,641)
d.line((28,715,1012,715),fill=RULE)
label(30,729,'Overworld follower  |  4×',22,TEXT)
for i,k in enumerate(order):
 x=72+i*153;put(Image.open(assets[k]),x,766,4);label(x+15,897,k.replace('_',' '),15)
label(30,930,'Native 1×:',16)
put(follower,149,925,1)
label(380,931,'Shiny 1×:',16);put(Image.open(assets['overworld_shiny']),478,925,1)
label(30,978,'32×32 frames • 27 px visible height • row-29 anchor • east mirrored',16)
canvas.save(ROOT/'People_HNS_v4_Preview.png')
# animation GIF, true source frame switching and nearest-neighbour enlargement
frames=[]
for j in (0,1,0,1):
 can=Image.new('RGB',(32*3,32),BG)
 for i,face in enumerate(('south','north','west')):
  a=Image.open(assets[face+('_step' if j else '_idle')]).convert('RGBA')
  can.paste(a,(32*i,0),a)
 frames.append(can.resize((576,192),Image.Resampling.NEAREST))
frames[0].save(ROOT/'People_Walking_v4.gif',save_all=True,append_images=frames[1:],duration=[220,220,220,220],loop=0,disposal=2,optimize=False)
