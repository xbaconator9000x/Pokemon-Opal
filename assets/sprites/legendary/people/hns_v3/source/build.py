from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,struct,json,hashlib
S=Path(__file__).parent;R=S.parent;O=R/'graphics/pokemon/people';A=R/'supplemental';A.mkdir(exist_ok=True)
def readpal(f):return [tuple(map(int,x.split())) for x in f.read_text().splitlines()[3:19]]
old=readpal(S/'previous_normal.pal'); shiny=readpal(O/'shiny.pal'); owshiny=readpal(O/'overworld_shiny.pal')
# Preserve all existing opal color index roles. Add more distinguishable warm charcoal highlights.
p5=[(0,31,0),(2,1,3),(5,4,5),(8,7,8),(12,11,12),(18,16,16),(6,3,10),(11,4,16),(18,5,28),(25,5,16),(31,5,8),(31,18,5),(31,27,9),(6,24,30),(31,31,23),(19,13,4)]
normal=[tuple(v*255//31 for v in c) for c in p5];ownormal=normal.copy()
def idx(arr,pal):
 im=Image.fromarray(np.asarray(arr,dtype=np.uint8),'P');im.putpalette([c for rgb in pal for c in rgb]+[0]*(768-48));im.info['transparency']=0;return im

def strip(im,cols,rows):return [im.crop((i*im.width//cols,j*im.height//rows,(i+1)*im.width//cols,(j+1)*im.height//rows)) for j in range(rows) for i in range(cols)]
def content(im):
 a=np.asarray(im.convert('RGB'),dtype=np.int16);key=(a[:,:,1]>150)&(a[:,:,1]-a[:,:,0]>45)&(a[:,:,1]-a[:,:,2]>45);a=np.dstack([a.astype('uint8'),(~key).astype('uint8')*255]);x=Image.fromarray(a,'RGBA');return x.crop(x.getbbox())
# Technical rasterization of enlarged pixel-art source: classify actual color clusters,
# then use area-mode sampling rather than antialiasing or RGB interpolation.
def quantize_big(im,nw,nh,pal):
 a=np.asarray(im,dtype=np.int16);rgb=a[:,:,:3];p=np.asarray(pal[1:],dtype=np.int16);dist=((rgb[:,:,None,:].astype(np.float32)-p[None,None,:,:])**2*[.30,.55,.15]).sum(-1);q=(np.argmin(dist,axis=2)+1).astype(np.uint8);q[a[:,:,3]==0]=0
 h,w=q.shape;result=np.zeros((nh,nw),dtype=np.uint8)
 for y in range(nh):
  for x in range(nw):
   y0,y1=round(y*h/nh),round((y+1)*h/nh);x0,x1=round(x*w/nw),round((x+1)*w/nw);cl=q[y0:y1,x0:x1];counts=np.bincount(cl.ravel(),minlength=16);size=cl.size
   if counts[0]>=size*.48:continue
   counts[0]=0;center=int(q[min(h-1,int((y+.5)*h/nh)),min(w-1,int((x+.5)*w/nw))]);best=int(np.argmax(counts))
   # Preserve central representative when well supported, preventing eroded fine outlines.
   result[y,x]=center if center and counts[center]>=max(2,counts[best]*.72) else best
 return result

def fit(im,s,w,h,pal,anchor):
 nw,nh=round(im.width*s),round(im.height*s);assert nw<=w and nh<=h and nh>0;arr=quantize_big(im,nw,nh,pal);yy,xx=np.nonzero(arr);arr=arr[yy.min():yy.max()+1,xx.min():xx.max()+1];nh,nw=arr.shape
 out=np.zeros((h,w),dtype=np.uint8);out[anchor-nh+1:anchor+1,(w-nw)//2:(w-nw)//2+nw]=arr;return idx(out,pal)

def common_scale(ims,maxw,maxh):return min(maxw/max(im.width for im in ims),maxh/max(im.height for im in ims))
def combine(ims,pal,vertical):return idx(np.concatenate([np.asarray(i) for i in ims],axis=0 if vertical else 1),pal)
def swap(im,pal):return idx(np.asarray(im),pal)
def save(im,where):im.save(where,bits=4,transparency=0)
# Same art scale across both genuinely distinct battle poses, feet on row 62.
b=[content(im) for im in strip(Image.open(S/'battle_draft.png'),3,1)];sc=common_scale(b[:2],61,61);front=[fit(i,sc,64,64,normal,62) for i in b[:2]];back=fit(b[2],common_scale([b[2]],60,62),64,64,normal,63)
# Same scale across the six original follower frames; west legs are foreshortened and staggered.
f=[content(im) for im in strip(Image.open(S/'follower_draft.png'),3,2)];scale=common_scale(f,30,28);frames=[fit(i,scale,32,32,ownormal,29) for i in f]
# Preserve head, crest and shoulder structure exactly across each paired pose.
# The step art supplies only the lower body/arms. Align both shapes by common foot anchor, then use idle top.
for i in (0,2,4):
 a=np.asarray(frames[i]).copy();b=np.asarray(frames[i+1]).copy();b[:24]=a[:24];frames[i+1]=idx(b,ownormal)
# The icon and footprint are intentionally preserved untouched from hns_v2.
icon=Image.open(O/'icon.png').copy();ip=[tuple(icon.getpalette()[i:i+3]) for i in range(0,48,3)];icon.info['transparency']=0
core={'anim_front':combine(front,normal,True),'back':back,'overworld':combine(frames,ownormal,False),'icon':icon}
supp={'front_1':front[0],'front_2':front[1],'front_1_shiny':swap(front[0],shiny),'front_2_shiny':swap(front[1],shiny),'anim_front_shiny':swap(core['anim_front'],shiny),'back_shiny':swap(back,shiny),'overworld_shiny':swap(core['overworld'],owshiny),'icon_1':icon.crop((0,0,32,32)),'icon_2':icon.crop((0,32,32,64))}
for i,n in enumerate(['south_idle','south_step','north_idle','north_step','west_idle','west_step']):supp[n]=frames[i];supp[n+'_shiny']=swap(frames[i],owshiny)
for k,v in core.items():
 if k!='icon':save(v,O/(k+'.png'))
for k,v in supp.items():save(v,A/(k+'.png'))
def writepal(pal,dest,name):
 (dest/(name+'.pal')).write_text('JASC-PAL\n0100\n16\n'+''.join(f'{r} {g} {b}\n' for r,g,b in pal))
 (A/(name+'.gbapal')).write_bytes(b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in pal))
writepal(normal,O,'normal');writepal(ownormal,O,'overworld_normal');writepal(shiny,O,'shiny');writepal(owshiny,O,'overworld_shiny');writepal(ip,A,'icon_shared_pal0')
def pack4(im):
 a=np.asarray(im);return bytes(int(a[y+dy,x+dx])|int(a[y+dy,x+dx+1])<<4 for y in range(0,im.height,8) for x in range(0,im.width,8) for dy in range(8) for dx in range(0,8,2))
def decode4(data,w,h):
 a=np.zeros((h,w),dtype='uint8');i=0
 for y in range(0,h,8):
  for x in range(0,w,8):
   for dy in range(8):
    for dx in range(0,8,2):v=data[i];i+=1;a[y+dy,x+dx]=v&15;a[y+dy,x+dx+1]=v>>4
 return a
checks={}
for k,im in {**core,**supp}.items():
 filename=(O if k in core else A)/(k+'.png');q=Image.open(filename);assert q.mode=='P' and len(q.getpalette())==48 and q.info.get('transparency')==0 and filename.read_bytes()[24:26]==bytes([4,3]);assert q.tobytes()==im.tobytes() and max(q.getdata())<=15
 if k in ('overworld','overworld_shiny'):
  parts=[im.crop((i*32,0,i*32+32,32)) for i in range(6)];raw=b''.join(pack4(p) for p in parts);assert all(np.array_equal(decode4(raw[i*512:(i+1)*512],32,32),np.asarray(f)) for i,f in enumerate(parts))
 else:raw=pack4(im);assert np.array_equal(decode4(raw,*im.size),np.asarray(im))
 (A/(k+'.4bpp')).write_bytes(raw);checks[k]={'dimensions':list(im.size),'used_visible_colors':len(set(im.getdata())-{0}),'raw_bytes':len(raw),'bbox':im.getbbox(),'roundtrip':True}
for k in ('front_1','front_2','anim_front','back','overworld'):
 im=core.get(k,supp.get(k));assert im.tobytes()==supp[k+'_shiny'].tobytes()
assert all(f.getbbox()[3]==30 for f in frames);assert back.getbbox()[3]==64;assert all(f.getbbox()[3]==63 for f in front)
assert all(f.stat().st_size==32 for f in A.glob('*.gbapal'));assert core['anim_front'].size==(64,128) and core['overworld'].size==(192,32) and core['icon'].size==(32,64)
front_diff=int(np.sum(np.asarray(front[0])!=np.asarray(front[1])));step_diff=[int(np.sum(np.asarray(frames[i])!=np.asarray(frames[i+1]))) for i in (0,2,4)];assert front_diff>500
assert all(n>0 for n in step_diff)
metrics={'front_changed_pixels':front_diff,'previous_front_changed_pixels':18,'follower_changed_pixels':step_diff,'previous_follower_changed_pixels':[83,105,93],'follower_idle_step_upper_24_rows_identical':all(np.array_equal(np.asarray(frames[i])[:24],np.asarray(frames[i+1])[:24]) for i in (0,2,4)),'follower_visible_heights':[f.getbbox()[3]-f.getbbox()[1] for f in frames],'follower_visible_pixel_counts':[int(np.count_nonzero(np.asarray(f))) for f in frames]}
(R/'validation.json').write_text(json.dumps({'verified_native_assets':checks,'palette_entries':16,'transparency_index':0,'iconPalIndex':0,'shiny_indices_identical':True,'footprint_preserved':True,'follower_frame_order':['south_idle','south_step','north_idle','north_step','west_idle','west_step'],'follower_anchor_row':29,'art_metrics':metrics,'full_rom_test':'not performed'},indent=2)+'\n')
print(metrics)
# Actual native images, nearest-neighbor inspection, not the generated draft.
pr=Image.new('RGB',(1160,740),'#eae7de');d=ImageDraw.Draw(pr);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',25);sm=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
d.text((20,10),'PEOPLE  /  HEART & SOUL ART REFINEMENT V3',font=f,fill='#272631');d.text((20,46),'Native indexed assets • distinct combat pose • stable follower anatomy',font=sm,fill='#55515d')
def panel(im,x,y,z,label):
 w,h=im.size;d.rectangle((x,y,x+w*z-1,y+h*z-1),fill='#faf8f2',outline='#b6b2a8');a=im.copy();a.info['transparency']=0;a=a.convert('RGBA').resize((w*z,h*z),Image.Resampling.NEAREST);pr.paste(a,(x,y),a);d.text((x,y+h*z+3),label,font=sm,fill='#28252d')
for i,(im,lab) in enumerate([(front[0],'Front 1'),(front[1],'Front 2 — attack'),(back,'Back'),(supp['front_1_shiny'],'Shiny (provisional)')]):panel(im,20+i*285,78,4,lab)
d.text((20,369),'FOLLOWER — six canonical frames',font=sm,fill='#292631')
for i,(im,lab) in enumerate(zip(frames,['S idle','S step','N idle','N step','W idle','W step'])):panel(im,20+i*135,392,4,lab)
panel(supp['icon_1'],850,392,4,'Icon 1 (retained)');panel(supp['icon_2'],992,392,4,'Icon 2 (retained)')
for i,(im,label) in enumerate([(front[0],'Front'),(front[1],'Attack'),(back,'Back'),(frames[4],'Follower')]):panel(im,20+i*110,588,1,label)
d.text((490,590),f'Combat frames: {front_diff} distinct pixels (was 18)',font=sm,fill='#56515d');d.text((490,622),'Upper follower anatomy held constant per pair',font=sm,fill='#56515d');d.text((490,654),'Native 64×64 / 32×32 · 4bpp · 16 colours',font=sm,fill='#56515d');d.text((490,686),'In-ROM integration not tested',font=sm,fill='#56515d');pr.save(R/'People_HNS_v3_Preview.png')
