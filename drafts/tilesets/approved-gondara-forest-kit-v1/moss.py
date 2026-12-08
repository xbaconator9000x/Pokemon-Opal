"""Append layered native moss and deadwood props to the Ilex art fixture."""
from pathlib import Path
from PIL import Image
import numpy as np,json
import hns_io as h
from boardwalk import LEGIT
from draw_moss import ART
B=Path('ferns-out'); O=Path('moss-out'); O.mkdir(exist_ok=True)
m=np.fromfile(B/'map.bin','<u2').reshape(h.l.shape)
d=list(np.fromfile(B/'metatiles.bin','<u2').reshape(-1,8))
at=list(np.fromfile(B/'attributes.bin','<u2'))
source=(B/'secondary.4bpp').read_bytes()
b=np.frombuffer(source,dtype=np.uint8)
raw=np.stack((b&15,b>>4),axis=-1).reshape(-1,8,8)
tiles=h.T.copy(); tiles[640:640+len(raw)]=raw
new=m.copy(); cache={}; rec={}; sheet={}
pals={j:((v.astype(np.uint16)>>3)*255//31).astype(np.uint8) for j,v in h.palette.items()}
pal10=np.fromfile(B/'10.gbapal','<u2')
pals[10]=(np.stack((pal10&31,pal10>>5&31,pal10>>10&31),axis=1)*255//31).astype(np.uint8)

def pack(q,p):
 if not q.any():return 0
 k=q.tobytes()
 if k not in cache:
  i=640+len(raw)+len(cache);assert i<1024
  cache[k]=i;tiles[i]=q
 return cache[k]|p<<12

def place(name,x,y):
 g,a=map(np.asarray,ART[name]())
 assert set(np.unique(g))<={0,5,6,7,14,15}
 assert set(np.unique(a))<={0,2,3,4,5,8,9,10}
 hh,ww=a.shape
 start=640+len(d)
 for j in range(0,hh,16):
  for i in range(0,ww,16):
   xx=x+i//16; yy=y+j//16; key=f'{xx},{yy}'
   old=int(m[yy,xx]); base=old&1023
   assert key not in rec and base in LEGIT and old&0xc00==0,(name,xx,yy,hex(old))
   w=h.words(base);assert not any(h.unpack(wq).any() for wq in w[4:])
   clear=[];overlay=[]
   for k,(Y,X) in enumerate(((0,0),(0,8),(8,0),(8,8))):
    G=g[j+Y:j+Y+8,i+X:i+X+8]; A=a[j+Y:j+Y+8,i+X:i+X+8]
    assert w[k]>>12==0
    clear.append(pack(np.where(G,G,h.unpack(w[k])),0) if G.any() else int(w[k]))
    overlay.append(pack(A,10))
   ix=640+len(d);d.append(clear+overlay);at.append(h.attribute(base)|0x1000)
   new[yy,xx]=(old&0xfc00)|ix;rec[key]={'piece':name,'metatile':ix}
 sheet[name]=np.array([[start+j*(ww//16)+i for i in range(ww//16)] for j in range(hh//16)])
for n,x,y in [('moss-boulder',59,24),('fallen-trunk-east',49,9),('fallen-trunk-south',65,24)]:place(n,x,y)
assert np.array_equal(new&0xfc00,m&0xfc00)
assert np.count_nonzero(new!=m)==len(rec)
D=np.array(d,dtype='<u2');D.tofile(O/'metatiles.bin')
np.asarray(at,dtype='<u2').tofile(O/'attributes.bin');new.astype('<u2').tofile(O/'map.bin')
padded=((len(raw)+len(cache)+15)//16)*16
assert padded<=384
a=tiles[640:640+padded];flat=a.reshape(-1,64)
packed=(flat[:,::2]|flat[:,1::2]<<4).tobytes();assert packed.startswith(source)
(O/'secondary.4bpp').write_bytes(packed);pix=a.reshape(-1,16,8,8).transpose(0,2,1,3).reshape(-1,128)
i=Image.fromarray(pix);i.putpalette([j*17 for j in range(16) for _ in range(3)]);i.save(O/'secondary.png',bits=4)
for fn in ('10.gbapal','10.pal'):(O/fn).write_bytes((B/fn).read_bytes())
for frame,(x,y) in [('row',(44,4)),('turn',(54,20))]:
 for tag,grid in [('base',m),('moss',new)]:
  h.maprender(grid[y:y+10,x:x+15]&1023,lambda k:h.render(D[k-640] if k>=640 else h.words(k),pals,tiles)).save(O/f'{frame}-{tag}.png')
for name,s in sheet.items():h.maprender(s,lambda k:h.render(D[k-640],pals,tiles)).save(O/f'{name}.png')
(O/'moss-placements.json').write_text(json.dumps({'placements':rec,'new_patterns':len(cache),'palette_banks_added':0},indent=2)+'\n')
