"""Walkable Ilex creek brush: reflective puddle terrain under a masking bank."""
from pathlib import Path
from PIL import Image
import numpy as np,json,shutil
import hns_io as h
from brush import KEYS,NEIGHBORS,neighbors,shape,canonical
from boardwalk import LEGIT
B=Path('moss-out'); O=Path('wet-out'); C=Path('art-only')
O.mkdir(exist_ok=True);C.mkdir(exist_ok=True)
m=np.fromfile(B/'map.bin','<u2').reshape(h.l.shape)
d=list(np.fromfile(B/'metatiles.bin','<u2').reshape(-1,8))
at=list(np.fromfile(B/'attributes.bin','<u2'))
source=(B/'secondary.4bpp').read_bytes()
b=np.frombuffer(source,dtype=np.uint8)
raw=np.stack((b&15,b>>4),axis=-1).reshape(-1,8,8)
tiles=h.T.copy(); tiles[640:640+len(raw)]=raw
new=m.copy(); cache={}; rec={};
pals={j:((v.astype(np.uint16)>>3)*255//31).astype(np.uint8) for j,v in h.palette.items()}
pal10=np.fromfile(B/'10.gbapal','<u2')
pals[10]=(np.stack((pal10&31,pal10>>5&31,pal10>>10&31),axis=1)*255//31).astype(np.uint8)
ROW={(x,20) for x in range(37,48)}|{(x,21) for x in range(37,42)}|{(x,19) for x in range(44,48)}
POOL={(17,y) for y in range(59,64)}|{(18,y) for y in range(59,62)}
cells=ROW|POOL
def flags(key):
    mo=np.zeros((48,48),bool)
    area={(0,0)}|{xy for bit,xy in NEIGHBORS.items() if key&bit}
    for x,y in area:mo[16*(y+1):16*(y+2),16*(x+1):16*(x+2)]=shape(neighbors(area,x,y))
    z=mo[16:32,16:32]
    near=mo[15:31,16:32]|mo[17:33,16:32]|mo[16:32,15:31]|mo[16:32,17:33]
    inner=mo[15:31,16:32]&mo[17:33,16:32]&mo[16:32,15:31]&mo[16:32,17:33]
    is_south=mo[15:31,16:32]&~z
    return z,~z&near,z&~inner,is_south
assert len(KEYS)==47
for b in range(256):
    a=flags(canonical(b))[0]
    assert np.array_equal(a,shape(canonical(b)))
assert np.all(flags(255)[0]) and not np.any(flags(255)[1])
def pack(q,p):
 if not q.any():return 0
 k=q.tobytes()
 if k not in cache:
  i=640+len(raw)+len(cache);assert i<1024, len(cache)
  cache[k]=i;tiles[i]=q
 return cache[k]|p<<12
defs={}
base=min(LEGIT)
w=h.words(base)
assert all(np.array_equal(w,h.words(i)) for i in LEGIT)
assert not any(h.unpack(k).any() for k in w[4:])
assert len({h.attribute(i) for i in LEGIT})==1
for key in KEYS:
 pool,edge,inner,south=flags(key)
 ground=[];top=[]
 water=np.full((16,16),4,np.uint8)
 # Sparse, short shifts in a single quiet colour; no stripes at tile joins.
 for y,x,l in [(5,6,3),(11,3,2)]:water[y,x:x+l]=3
 water[inner]=3
 # Dark damp grit is interrupted, not a continuous contour around the water.
 yy,xx=np.indices(pool.shape)
 gravel=edge&south&((xx%9==3)|(xx%9==4))
 bank_rim=np.where(gravel,6,15)
 for k,(y,x) in enumerate(((0,0),(0,8),(8,0),(8,8))):
  sl=np.s_[y:y+8,x:x+8]
  assert w[k]>>12==0
  bank=np.where(pool[sl],0,np.where(edge[sl],bank_rim[sl],h.unpack(w[k])))
  ground.append(pack(water[sl],6))
  top.append(pack(bank,0))
 ix=640+len(d); d.append(ground+top);at.append((h.attribute(base)&0x0f00)|0x1016); defs[key]=ix
for x,y in cells:
 old=int(m[y,x]);assert (old&1023) in LEGIT and old&0xc00==0,(x,y,hex(old))
 key=neighbors(cells,x,y);new[y,x]=(old&0xfc00)|defs[key];rec[f'{x},{y}']=f'{key:02x}'
assert np.array_equal(new&0xfc00,m&0xfc00)
D=np.array(d,dtype='<u2');D.tofile(O/'metatiles.bin')
a=np.asarray(at,dtype='<u2');a.tofile(O/'attributes.bin')
a[-47:] &=0xff00;a.tofile(C/'attributes.bin') # Art-identical nonreflective control
new.astype('<u2').tofile(O/'map.bin')
padded=((len(raw)+len(cache)+15)//16)*16
assert padded<=384
a=tiles[640:640+padded];flat=a.reshape(-1,64)
packed=(flat[:,::2]|flat[:,1::2]<<4).tobytes();assert packed.startswith(source)
(O/'secondary.4bpp').write_bytes(packed);pix=a.reshape(-1,16,8,8).transpose(0,2,1,3).reshape(-1,128)
i=Image.fromarray(pix);i.putpalette([j*17 for j in range(16) for _ in range(3)]);i.save(O/'secondary.png',bits=4)
for fn in ('10.gbapal','10.pal'):(O/fn).write_bytes((B/fn).read_bytes())
for fn in ('10.gbapal','secondary.4bpp','metatiles.bin','map.bin'):shutil.copyfile(O/fn,C/fn)
for frame,(x,y) in [('creek',(34,15)),('pool',(11,56))]:
 h.maprender(new[y:y+10,x:x+15]&1023,lambda k:h.render(D[k-640] if k>=640 else h.words(k),pals,tiles)).save(O/f'{frame}.png')
(O/'brush-rules.json').write_text(json.dumps({f'{k:02x}':v for k,v in defs.items()},indent=2)+'\n')
(O/'placements.json').write_text(json.dumps({'placements':rec,'new_patterns':len(cache),'palette_banks_added':0},indent=2)+'\n')
print('Canonical keys:',len(defs),'added patterns:',len(cache),'bank total:',padded)
