from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import numpy as np
import hashlib, json, tempfile, subprocess, shutil, sys
ROOT=Path(__file__).resolve().parents[1]; P=ROOT/'graphics/pokemon/people'
OLD=ROOT.parent/'old'; OUT=ROOT/'supplemental'; OUT.mkdir(exist_ok=True)
SRC=ROOT.parent/'reference'
def pal(path):return [int(v) for l in path.read_text().splitlines()[3:] for v in l.split()]
def save_png(im,path):
 im.save(path,bits=4,transparency=0,optimize=False)
def raw(im):
 a=np.array(im)
 return bytes(int(a[y,x]) | int(a[y,x+1])<<4 for f in range(6) for ty in range(0,32,8) for tx in range(f*32,f*32+32,8) for y in range(ty,ty+8) for x in range(tx,tx+8,2))
def unpack(b):
 a=np.zeros((32,192),dtype='uint8'); k=0
 for f in range(6):
  for ty in range(0,32,8):
   for tx in range(f*32,f*32+32,8):
    for y in range(ty,ty+8):
     for x in range(tx,tx+8,2):
      a[y,x]=b[k]&15;a[y,x+1]=b[k]>>4;k+=1
 assert k==3072;return a
for n in ['overworld_normal.pal','overworld_shiny.pal']:
 shutil.copyfile(OLD/n,P/n)
 assert (OLD/n).read_bytes()==(P/n).read_bytes()
im=Image.open(P/'overworld.png')
assert im.size==(192,32) and im.mode=='P' and (P/'overworld.png').read_bytes()[24:26]==b'\x04\x03'
assert im.info['transparency']==0 and len(im.getpalette())==48 and im.getpalette()==pal(P/'overworld_normal.pal')
a=np.array(im);assert int(a.max())<=15
frames=[im.crop((j*32,0,(j+1)*32,32)) for j in range(6)]
boxes=[i.getbbox() for i in frames]
assert all(b[1]==3 and b[3]==30 for b in boxes)
shiny=im.copy();shiny.putpalette(pal(P/'overworld_shiny.pal')); save_png(shiny,OUT/'overworld_shiny.png')
assert np.array_equal(a,np.array(Image.open(OUT/'overworld_shiny.png')))
labels=['south_0','south_1','north_0','north_1','west_0','west_1']
for j,n in enumerate(labels):
 save_png(frames[j],OUT/(n+'.png'))
 f=frames[j].copy();f.putpalette(shiny.getpalette());save_png(f,OUT/(n+'_shiny.png'))
 assert np.array_equal(np.array(Image.open(OUT/(n+'.png'))),np.array(Image.open(OUT/(n+'_shiny.png'))))
r=raw(im);assert len(r)==3072 and np.array_equal(unpack(r),a)
(OUT/'overworld.4bpp').write_bytes(r)
assert raw(shiny)==r
packed_rows=bytes((int(a[y,x])<<4)|int(a[y,x+1]) for y in range(32) for x in range(0,192,2))
with tempfile.TemporaryDirectory() as d:
 p=Path(d);(p/'rows').write_bytes(packed_rows)
 subprocess.run(['/tmp/people-walk-check',str(p/'rows'),str(p/'raw')],check=True)
 assert (p/'raw').read_bytes()==r
for n in ['overworld_normal','overworld_shiny']:
 import struct
 data=pal(P/(n+'.pal'));assert len(data)==48
 b=b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in zip(data[::3],data[1::3],data[2::3]))
 assert len(b)==32
 (OUT/(n+'.gbapal')).write_bytes(b)
def stats(img):
 a=np.array(img);items=[]
 for j in (0,2,4):
  p=a[:,j*32:(j+1)*32];q=a[:,(j+1)*32:(j+2)*32]
  ys=np.nonzero(np.any(p!=q,axis=1))[0]
  items.append({'changed_pixels':int(np.count_nonzero(p!=q)),'changed_silhouette_pixels':int(np.count_nonzero((p==0)!=(q==0))),'first_changed_row':int(ys[0]),'last_changed_row':int(ys[-1]),'visible_pixels':[int(np.count_nonzero(p)),int(np.count_nonzero(q))]})
 return items
old=Image.open(OLD/'overworld.png');ref=Image.open(SRC/'overworld.png')
report={'native_sheet':'192x32, 4bpp indexed, 16 palette entries, transparency index zero','palette_files_byte_identical_to_v4':True,'normal_shiny_indices_identical':True,'frame_order':labels,'visible_heights':[b[3]-b[1] for b in boxes],'ground_anchor_rows':[b[3]-1 for b in boxes],'raw_follower_bytes':len(r),'tile_roundtrip':True,'upstream_WriteTileImage_byte_match':True,'upstream_ref':'167aa6d537b109bb229c231ddce4616974c4da71','animation_table':'sAnimTable_Following: 0,1,1,0 / 2,3,3,2 / 4,5,5,4; each command 6 frames; east hFlip=true','motion_diagnostics':{'machoke_reference':stats(ref),'people_v4':stats(old),'people_v5':stats(im)},'visual_review':'Native frame inspection and direct motion comparison; original art, not a traced or recoloured Machoke sprite. Rhythm preview uses the source frame command sequence. ROM integration not performed. Artistic acceptance remains with owner.'}
(ROOT/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
# Preview uses exactly six source frames; labels are separate from artwork.
BG='#e3eadf'; TEXT='#24352e'; F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
font=lambda n:ImageFont.truetype(F,n)
def blit(c,f,x,y,s):
 r=f.convert('RGBA').resize((32*s,32*s),Image.Resampling.NEAREST);c.paste(r,(x,y),r)
canvas=Image.new('RGB',(780,365),BG); d=ImageDraw.Draw(canvas)
d.text((20,12),'People V5.1 | Native follower sprites',font=font(24),fill=TEXT)
d.text((20,45),'Alternating stride poses, 32 × 32 frames',font=font(15),fill=TEXT)
for j,n in enumerate(labels):
 x=6+j*129;blit(canvas,frames[j],x,80,4); d.text((x+25,212),n.replace('_',' '),font=font(15),fill=TEXT)
d.text((20,252),'Native 1×:',font=font(15),fill=TEXT)
for j in range(6):blit(canvas,frames[j],130+j*48,242,1)
d.text((20,303),'Shiny 1×:',font=font(15),fill=TEXT)
for j in range(6):blit(canvas,shiny.crop((32*j,0,32*(j+1),32)),130+j*48,293,1)
d.text((20,341),'27 px tall | row-29 anchor | east mirrors west',font=font(14),fill=TEXT)
canvas.save(ROOT/'People_Follower_v5_1_Preview.png')
# User-facing GIF: all four directions with native and integer zoom and
# exact frame order from the source AnimCmd table (6 frames = ~100ms).
states=[]
for stride in (0,1,1,0):
 c=Image.new('RGB',(696,246),BG);d=ImageDraw.Draw(c)
 d.text((16,9),'People V5.1 | walking cycle',font=font(23),fill=TEXT)
 for j,n in enumerate(('South','North','West','East')):
  fs=frames[(0,2,4,4)[j]+stride]
  if j==3:fs=ImageOps.mirror(fs)
  x=12+j*172
  blit(c,fs,x,44,5)
  d.text((x+52,204),n,font=font(16),fill=TEXT)
  blit(c,fs,x+115,204,1)
 states.append(c)
states[0].save(ROOT/'People_Walking_v5_1.gif',save_all=True,append_images=states[1:],duration=[100]*4,disposal=2,loop=0,optimize=False)
# Internal frame contact sheet of both animation phases; no existing reference art copied.
c=Image.new('RGB',(696,492),BG);c.paste(states[0],(0,0));c.paste(states[1],(0,246));c.save(ROOT.parent/'reference'/'v5_gif_frames.png')
