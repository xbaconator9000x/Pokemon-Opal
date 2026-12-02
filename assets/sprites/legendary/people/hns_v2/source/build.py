from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import numpy as np, struct, json, hashlib, shutil
S=Path(__file__).resolve().parent; R=S.parent; O=R/'graphics/pokemon/people'; A=R/'supplemental'; O.mkdir(parents=True,exist_ok=True); A.mkdir(exist_ok=True)
front=Image.open(S/'front_candidate.png').copy(); normal=[tuple(front.getpalette()[i:i+3]) for i in range(0,48,3)]; normal5=[tuple(v>>3 for v in c) for c in normal]
# Proposed white/light moonstone body, with changed opal hues; same index data.
shiny5=[normal5[0],(5,4,9),(11,10,16),(18,17,23),(25,24,29),(30,29,31),(4,7,15),(5,12,23),(12,18,31),(25,10,22),(31,8,17),(31,16,10),(31,27,11),(9,28,31),(31,31,25),(20,14,6)]
def expand(p):return [tuple(v*255//31 for v in c) for c in p]
shiny=expand(shiny5); iconpal=[tuple(map(int,x.split())) for x in (S/'icon_pal0.pal').read_text().splitlines()[3:19]]
# Separate hardware-indexed overworld palette. Normal uses the same colors as battle, but distinct files.
ow_normal5=normal5.copy();ow_shiny5=shiny5.copy();ow_normal=expand(ow_normal5);ow_shiny=expand(ow_shiny5)
def image_idx(arr,pal):
 im=Image.fromarray(np.asarray(arr,dtype=np.uint8),'P');im.putpalette([v for c in pal for v in c]+[0]*(768-3*len(pal)));im.info['transparency']=0;return im
def blank(w,h,pal):return image_idx(np.zeros((h,w),dtype=np.uint8),pal)
def mask_green(im):
 a=np.asarray(im.convert('RGB'),dtype=np.int16);mask=(a[:,:,1]>a[:,:,0]+45)&(a[:,:,1]>a[:,:,2]+45)&(a[:,:,1]>150);return Image.fromarray(np.dstack((a.astype('uint8'),(~mask).astype('uint8')*255)),'RGBA')
def content(im):
 a=mask_green(im);bbox=a.getbbox();assert bbox;return a.crop(bbox)
def quant(im,pal):
 a=np.asarray(im.convert('RGBA'),dtype=np.int16);rgb=a[:,:,:3].astype(np.float32);p=np.asarray(pal[1:],dtype=np.float32);d=((rgb[:,:,None,:]-p[None,None,:,:])**2*[.299,.587,.114]).sum(-1);idx=(np.argmin(d,axis=2)+1).astype(np.uint8);idx[a[:,:,3]==0]=0;return image_idx(idx,pal)
def resize_fit(im,scale,w,h,pal,anchor,mirror=False):
 if mirror:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 nw,nh=round(im.width*scale),round(im.height*scale); assert 0<nw<=w and 0<nh<=h
 mini=im.resize((nw,nh),Image.Resampling.NEAREST);c=Image.new('RGBA',(w,h));c.paste(mini,((w-nw)//2,anchor-nh+1));return quant(c,pal)
def split(im,cols,rows):
 return [im.crop((i*im.width//cols,j*im.height//rows,(i+1)*im.width//cols,(j+1)*im.height//rows)) for j in range(rows) for i in range(cols)]
def combine(ims,pal,vertical):
 w,h=ims[0].size;z=blank(w if vertical else w*len(ims),h*len(ims) if vertical else h,pal)
 for i,im in enumerate(ims):z.paste(im,(0,i*h) if vertical else (i*w,0))
 return z
def withpal(im,pal):return image_idx(np.asarray(im),pal)
# Maintain exact better front candidate, second frame animates the actual psychic ring and opal sparkle.
f1=withpal(front,normal);f2=f1.copy();a=np.asarray(f1).copy();# all nonzero halo pixels within this isolated region
halo=a[10:16,10:21].copy(); a[10:16,10:21]=0
# move detached halo up 1 px, deliberately change its magenta/gold highlights.
for y,x in zip(*np.nonzero(halo)):
 v=int(halo[y,x]);a[9+y,11+x]={8:9,12:14,7:8,1:8}.get(v,v)
# Accent a few existing opal facets without changing silhouette.
for x,y in [(29,22),(32,24),(44,21),(49,29)]:
 if a[y,x] in (7,8,9,10,11,12,13,14):a[y,x]=13 if a[y,x]!=13 else 12
f2=image_idx(a,normal);assert f1.tobytes()!=f2.tobytes()
# Cropped back faces upper-right, fits width and anchors at bottom edge.
bc=content(Image.open(S/'back_draft.png'));back=resize_fit(bc,min(60/bc.width,62/bc.height),64,64,normal,63,False)
# Exact 32px shared-palette party icon assets; choose colors using real source palette.
iconsrc=[content(c) for c in split(Image.open(S/'icon_draft.png'),2,1)];iscl=min(29/max(x.height for x in iconsrc),30/max(x.width for x in iconsrc));icons=[resize_fit(x,iscl,32,32,iconpal,30,True) for x in iconsrc]
# Follower pose source has elevated camera angle. Common scale, feet at row 29, canonical six-frame order.
owsrc=[content(c) for c in split(Image.open(S/'follower_draft.png'),3,2)];scale=min(30/max(x.height for x in owsrc),30/max(x.width for x in owsrc));ows=[resize_fit(x,scale,32,32,ow_normal,29) for x in owsrc]
# Hold crown and torso pixels exactly between each idle/step pair; animate the lower limbs only.
for i in (0,2,4):
 idle=np.asarray(ows[i]).copy(); step=np.asarray(ows[i+1]).copy(); cut=20
 step[:cut]=idle[:cut];ows[i+1]=image_idx(step,ow_normal)
# All arrangements use same indices between normal/shiny.
core={'anim_front':combine([f1,f2],normal,True),'back':back,'icon':combine(icons,iconpal,True),'overworld':combine(ows,ow_normal,False)}
supp={'front_1':f1,'front_2':f2,'front_1_shiny':withpal(f1,shiny),'front_2_shiny':withpal(f2,shiny),'anim_front_shiny':withpal(core['anim_front'],shiny),'back_shiny':withpal(back,shiny),'icon_1':icons[0],'icon_2':icons[1],'overworld_shiny':withpal(core['overworld'],ow_shiny)}
for i,name in enumerate(['south_idle','south_step','north_idle','north_step','west_idle','west_step']):supp[name]=ows[i];supp[name+'_shiny']=withpal(ows[i],ow_shiny)
def save(im,path,bits=4):im.save(path,bits=bits,transparency=0)
for k,im in core.items():save(im,O/(k+'.png'))
for k,im in supp.items():save(im,A/(k+'.png'))
# Original footprint: three rounded toes and broad sole, 1-bit two-entry indexed footprint.
foot=Image.new('P',(16,16),0);foot.putpalette([255,255,255,0,0,0]+[0]*762);d=ImageDraw.Draw(foot);d.ellipse((4,7,11,14),fill=1);d.ellipse((2,3,5,7),fill=1);d.ellipse((6,1,9,6),fill=1);d.ellipse((10,3,13,7),fill=1);foot.save(O/'footprint.png',bits=1)
def palwrite(n,p5,dest):
 p=expand(p5);(dest/(n+'.pal')).write_text('JASC-PAL\n0100\n16\n'+''.join(f'{r} {g} {b}\n' for r,g,b in p));(A/(n+'.gbapal')).write_bytes(b''.join(struct.pack('<H',r|(g<<5)|(b<<10)) for r,g,b in p5))
palwrite('normal',normal5,O);palwrite('shiny',shiny5,O);palwrite('overworld_normal',ow_normal5,O);palwrite('overworld_shiny',ow_shiny5,O)
shutil.copy(S/'icon_pal0.pal',A/'icon_shared_pal0.pal');(A/'icon_shared_pal0.gbapal').write_bytes(b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in iconpal))
# Pack each 8×8 tile little-nibble first. For horizontal overworld sheet, frames go consecutively (mwidth 4,mheight 4).
def pack4(im):
 a=np.asarray(im);return bytes(int(a[y+yy,x+xx])|int(a[y+yy,x+xx+1])<<4 for y in range(0,im.height,8) for x in range(0,im.width,8) for yy in range(8) for xx in range(0,8,2))
def unpack4(data,w,h):
 a=np.zeros((h,w),dtype=np.uint8);idx=0
 for y in range(0,h,8):
  for x in range(0,w,8):
   for yy in range(8):
    for xx in range(0,8,2):b=data[idx];idx+=1;a[y+yy,x+xx]=b&15;a[y+yy,x+xx+1]=b>>4
 return a
checks={}
for k,im in {**core,**supp}.items():
 path=(O if k in core else A)/(k+'.png');r=Image.open(path);assert r.mode=='P' and r.info.get('transparency')==0 and len(r.getpalette())==48 and path.read_bytes()[24:26]==bytes([4,3]);assert r.size==im.size and r.tobytes()==im.tobytes();assert max(r.getdata())<=15
 if k in ('overworld','overworld_shiny'):
  frames=[im.crop((i*32,0,i*32+32,32)) for i in range(6)];raw=b''.join(pack4(i) for i in frames);assert all(np.array_equal(unpack4(raw[i*512:(i+1)*512],32,32),np.asarray(f)) for i,f in enumerate(frames))
 else:raw=pack4(im);assert np.array_equal(unpack4(raw,*im.size),np.asarray(im))
 (A/(k+'.4bpp')).write_bytes(raw);checks[k]={'dimensions':list(im.size),'visible_indices':len(set(im.getdata())-{0}),'raw_bytes':len(raw),'index0_transparency':True,'raw_round_trip':True,'bbox':im.getbbox()}
assert all(ows[i].getbbox()[3]==30 for i in range(6));assert core['overworld'].size==(192,32) and core['anim_front'].size==(64,128) and core['back'].size==(64,64) and core['icon'].size==(32,64);assert back.getbbox()[3]==64
for k,im in [('front_1',f1),('front_2',f2),('anim_front',core['anim_front']),('back',back),('overworld',core['overworld'])]:assert im.tobytes()==supp[k+'_shiny'].tobytes()
for p in A.glob('*.gbapal'):assert p.stat().st_size==32
assert len(pack4(core['anim_front']))==4096 and len(pack4(core['icon']))==1024 and (A/'overworld.4bpp').stat().st_size==3072
# Original footprint with 2 colors, no copied artwork.
assert Image.open(O/'footprint.png').size==(16,16) and (O/'footprint.png').read_bytes()[24]==1
(R/'validation.json').write_text(json.dumps({'format_checks':'PASS','asset_checks':checks,'iconPalIndex':0,'follower_sprite_size':'SIZE_32x32','follower_frame_order':['south_idle','south_step','north_idle','north_step','west_idle','west_step'],'ground_anchor':29,'follower_frame_count':6,'mirrored_east':True,'battle_palette_entries':16,'shiny_indices_identical':True,'footprint':{'dimensions':[16,16],'bit_depth':1},'upstream':'167aa6d537b109bb229c231ddce4616974c4da71','rom_test':'not performed'},indent=2)+'\n')
# Inspection only: actual native pixels, not generated concept images.
pr=Image.new('RGB',(1160,760),'#eae7de');d=ImageDraw.Draw(pr);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26);sm=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
d.text((20,12),'PEOPLE  /  HEART & SOUL PIXEL ASSETS',font=f,fill='#292631');d.text((20,45),'Actual indexed sprites • battle 64×64 • icon and follower 32×32',font=sm,fill='#56515d')
def panel(im,x,y,z,label):
 w,h=im.size;d.rectangle((x,y,x+w*z-1,y+h*z-1),fill='#f9f7ef',outline='#b6b1aa');a=im.convert('RGBA').resize((w*z,h*z),Image.Resampling.NEAREST);pr.paste(a,(x,y),a);d.text((x,y+h*z+4),label,font=sm,fill='#28252d')
for i,(im,lab) in enumerate([(f1,'Front 1'),(f2,'Front 2'),(back,'Back'),(supp['front_1_shiny'],'Shiny proposal')]):panel(im,20+i*285,80,4,lab)
d.text((20,375),'FOLLOWER — six engine-ordered frames',font=sm,fill='#292631')
for i,(im,lab) in enumerate(zip(ows,['S idle','S step','N idle','N step','W idle','W step'])):panel(im,20+i*135,402,4,lab)
panel(icons[0],850,402,4,'Icon 1');panel(icons[1],992,402,4,'Icon 2')
for i,(im,lab) in enumerate([(f1,'Battle'),(back,'Back'),(icons[0],'Icon'),(ows[0],'Follower')]):panel(im,20+i*110,598,1,lab)
d.text((490,605),'Native-size samples at left',font=sm,fill='#56515d');d.text((490,635),'4bpp · 16 entries · index 0 transparent',font=sm,fill='#56515d');d.text((490,665),'Shared icon palette 0 · six 32×32 follower frames',font=sm,fill='#56515d');d.text((490,695),'Normal and shiny share pixel indices',font=sm,fill='#56515d');pr.save(R/'People_HNS_Preview.png')
print('PASS',len(checks),'indexed assets; follower bounds',[x.getbbox() for x in ows])
