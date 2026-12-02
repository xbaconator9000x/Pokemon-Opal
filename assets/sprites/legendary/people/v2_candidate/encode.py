from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import struct,json,sys
import numpy as np
P=Path(__file__).resolve().parent
source=Path(sys.argv[1])
im=Image.open(source).convert('RGB');a=np.asarray(im,dtype=np.int16);mask=(a[:,:,1]>a[:,:,0]+45)&(a[:,:,1]>a[:,:,2]+45)&(a[:,:,1]>150)
rgba=Image.fromarray(np.dstack((a.astype('uint8'),(~mask).astype('uint8')*255)),'RGBA');bbox=rgba.getbbox();rgba=rgba.crop(bbox).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
# Convert already pixel-art source to exact 64x64 native frame; no antialiasing.
size=(round(rgba.width/rgba.height*61),61);small=rgba.resize(size,Image.Resampling.NEAREST);out=Image.new('RGBA',(64,64));out.paste(small,((64-size[0])//2,2))
# 5-bit values selected for the dark organic body, facets and colored sparks.
pal5=[(0,31,0),(2,1,3),(4,3,5),(7,6,8),(11,9,12),(15,12,16),(6,3,10),(11,4,16),(18,5,28),(25,5,16),(31,5,8),(31,18,5),(31,27,9),(6,24,30),(31,31,23),(19,13,4)]
pal=np.array([[v*255//31 for v in c] for c in pal5],dtype=np.int16)
# Weighted perceptual nearest color; opaque pixels cannot map to index zero.
b=np.asarray(out,dtype=np.int16);rgb=b[:,:,:3].astype(np.float32);d=((rgb[:,:,None,:]-pal[None,None,1:,:])**2 * [0.299,0.587,0.114]).sum(-1);indices=(np.argmin(d,axis=2)+1).astype('uint8');indices[b[:,:,3]==0]=0
m=Image.fromarray(indices,'P');m.putpalette(pal.astype('uint8').flatten().tolist()+[0]*(768-48));m.info['transparency']=0;m.save(P/'front_candidate.png',bits=4,transparency=0)
# actual raw tiles and palette
raw=bytes(int(indices[y+yy,x+xx])|int(indices[y+yy,x+xx+1])<<4 for y in range(0,64,8) for x in range(0,64,8) for yy in range(8) for xx in range(0,8,2));(P/'front_candidate.4bpp').write_bytes(raw)
(P/'normal.gbapal').write_bytes(b''.join(struct.pack('<H',r|(g<<5)|(b<<10)) for r,g,b in pal5))
(P/'normal.pal').write_text('JASC-PAL\n0100\n16\n'+''.join(f'{r} {g} {b}\n' for r,g,b in pal.tolist()))
with Image.open(P/'front_candidate.png') as q:assert q.size==(64,64) and q.mode=='P' and q.info['transparency']==0 and len(q.getpalette())==48 and q.tobytes()==m.tobytes()
assert len(raw)==2048 and (P/'normal.gbapal').stat().st_size==32
assert (P/'front_candidate.png').read_bytes()[24:26]==bytes([4,3]);print('visible colors',len(set(indices.flatten())-{0}))
preview=Image.new('RGB',(548,355),'#efede6');d=ImageDraw.Draw(preview);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19);s=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
d.text((12,10),'PEOPLE  /  REWORKED FRONT',font=f,fill='#27242a');d.text((12,33),'Actual 64 × 64 indexed candidate',font=s,fill='#53515b')
for x,y,scale in [(15,58,4),(310,65,1),(400,65,2)]:
 d.rectangle((x,y,x+64*scale-1,y+64*scale-1),fill='#f9f7ef',outline='#c4c0b5');z=m.convert('RGBA').resize((64*scale,64*scale),Image.Resampling.NEAREST);preview.paste(z,(x,y),z)
d.text((15,320),'4× pixel inspection',font=s,fill='#4b4951');d.text((310,136),'Native',font=s,fill='#4b4951');d.text((400,200),'2×',font=s,fill='#4b4951')
for i,c in enumerate(pal):
 x=310+(i%8)*27;y=250+(i//8)*27;d.rectangle((x,y,x+22,y+22),fill=tuple(c.tolist()),outline='#b2b0ab')
preview.save(P/'preview.png')
