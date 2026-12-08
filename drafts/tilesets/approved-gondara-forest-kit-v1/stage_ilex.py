"""Isolated Ilex art QA. Does not modify the pinned base, shared banks, or map events."""
import argparse
import hashlib
from pathlib import Path
import struct
p=argparse.ArgumentParser(description=__doc__)
for n in ('base','asset_dir','out'):p.add_argument(n,type=Path)
p.add_argument('x',type=int);p.add_argument('y',type=int)
p.add_argument('--stock',action='store_true')
o=p.parse_args()
base=o.base.read_bytes();b=bytearray(base)
assert hashlib.sha256(base).hexdigest()=='8215bacb41886f85ad4258525b88b90f6668552717f9f0989548865e5b02bc47'
assert 0<=o.x<82 and 0<=o.y<73
layout=0xEB64C8
assert struct.unpack_from('<II',b,layout)==(82,73)
u32=lambda off:struct.unpack_from('<I',b,off)[0]
ptr=lambda x:struct.pack('<I',x)
last=(len(base.rstrip(b'\xff'))+3)&~3
def put(data):
 global last
 assert len(data)>0 and last+len(data)<=len(b) and set(b[last:last+len(data)])=={255}
 off=last; b[off:off+len(data)]=data
 last=(off+len(data)+3)&~3
 return 0x08000000+off
allowed=[(0x15b39a,0x15b3b6)]
if not o.stock:
 src=u32(layout+20)-0x08000000
 original=bytes(b[src:src+24])
 header=bytearray(original);assert header[1]==1
 graphics=(o.asset_dir/'secondary.4bpp').read_bytes()
 assert len(graphics)<=384*32 and len(graphics)%32==0
 palette_ptr=u32(src+8)-0x08000000
 colors=bytearray(b[palette_ptr:palette_ptr+16*32])
 for f in o.asset_dir.glob('*.gbapal'):
  slot=int(f.stem);palette=f.read_bytes()
  assert 7<=slot<=12 and len(palette)==32
  colors[slot*32:slot*32+32]=palette
 d=(o.asset_dir/'metatiles.bin').read_bytes()
 a=(o.asset_dir/'attributes.bin').read_bytes()
 assert len(d)//16==len(a)//2 and len(d)%16==len(a)%2==0 and len(a)<=768
 mapbytes=(o.asset_dir/'map.bin').read_bytes()
 assert len(mapbytes)==82*73*2
 stock_off=u32(layout+12)-0x08000000
 old_words=struct.unpack(f'<{82*73}H', b[stock_off:stock_off+len(mapbytes)])
 new_words=struct.unpack(f'<{82*73}H',mapbytes)
 assert all((old^new)&0xfc00==0 for old,new in zip(old_words,new_words))
 header[0]&=254
 for offset,data in [(4,graphics.ljust(384*32,b'\0')),(8,colors),(12,d),(16,a)]:
  header[offset:offset+4]=ptr(put(data))
 for offset,data in [(12,mapbytes),(20,header)]:
  pos=layout+offset
  b[pos:pos+4]=ptr(put(data))
  allowed.append((pos,pos+4))
 assert b[src:src+24]==original
 assert b[palette_ptr:palette_ptr+512]==base[palette_ptr:palette_ptr+512]
assert b[0x15b39a:0x15b3a8]==bytes.fromhex('0623012203215242012000930333')
for off,ins in [(0x15b39a,0x2300+o.y),(0x15b39e,0x210d),(0x15b3a2,0x2018),(0x15b3a6,0x2300+o.x)]:
 b[off:off+2]=struct.pack('<H',ins)
assert b[0x15b3b2:0x15b3b6]==bytes.fromhex('7bf065fd')
b[0x15b3b2:0x15b3b6]=bytes.fromhex('c046c046')
edge=(len(base.rstrip(b'\xff'))+3)&~3
for start,stop in sorted(allowed):
 assert b[:start]==base[:start] if start==min(k[0] for k in allowed) else True
prev=0
for start,stop in sorted(allowed)+[(edge,edge)]:
 assert b[prev:start]==base[prev:start],(hex(prev),hex(start))
 prev=stop
with o.out.open('xb') as f:f.write(b)
