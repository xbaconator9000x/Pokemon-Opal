import ctypes as c,sys,struct,json
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
core=c.CDLL(str(next(Path('../deps/apt/root').rglob('mgba_libretro.so')).resolve()))
def cb(rest,*args):return c.CFUNCTYPE(rest,*args)
V=c.c_void_p; U=c.c_uint; S=c.c_size_t
fmt=0;pressed=set();last=None;clock=0
@cb(c.c_bool,U,V)
def env(cmd,p):
 global fmt
 if cmd==10:fmt=c.cast(p,c.POINTER(c.c_int))[0];return True
 if cmd==3:c.cast(p,c.POINTER(c.c_bool))[0]=False;return True
 return False
@cb(None,V,U,U,S)
def video(p,w,h,pitch):
 global last
 if not p:return
 b=c.string_at(p,pitch*h)
 if fmt==1:
  a=np.frombuffer(b,'<u4').reshape(h,pitch//4)[:,:w]
  rgb=np.stack([(a>>16)&255,(a>>8)&255,a&255],-1)
 else:
  a=np.frombuffer(b,'<u2').reshape(h,pitch//2)[:,:w].astype(np.uint32)
  shift,mask=(11,63) if fmt==2 else (10,31)
  rgb=np.stack([((a>>shift)&31)*255//31,((a>>5)&mask)*255//mask,(a&31)*255//31],-1)
 last=Image.fromarray(rgb.astype('uint8'))
@cb(None)
def poll():pass
@cb(c.c_int16,U,U,U,U)
def keys(port,device,index,button):return int(port==0 and button in pressed)
@cb(S,V,S)
def batch(data,count):return count
@cb(None,c.c_int16,c.c_int16)
def audio(l,r):pass
for n,f in [('environment',env),('video_refresh',video),('input_poll',poll),('input_state',keys),('audio_sample',audio),('audio_sample_batch',batch)]:getattr(core,'retro_set_'+n)(f)
core.retro_init()
class Game(c.Structure):_fields_=[('path',c.c_char_p),('data',V),('size',S),('meta',c.c_char_p)]
rom=Path(sys.argv.pop(1));raw=c.create_string_buffer(rom.read_bytes())
game=Game(str(rom.resolve()).encode(),c.cast(raw,V),rom.stat().st_size,None)
core.retro_load_game.restype=c.c_bool
assert core.retro_load_game(c.byref(game))
stage=sys.argv[1];dest=Path('captures')/stage;dest.mkdir(exist_ok=True,parents=True)
pressed=set()
core.retro_serialize_size.restype=S
core.retro_serialize.restype=c.c_bool
def location():
 snap=c.create_string_buffer(core.retro_serialize_size())
 assert core.retro_serialize(snap,len(snap))
 sb=struct.unpack_from('<I',snap,0x19000+0x3744)[0]
 assert 0x02000000<=sb<0x02040000,hex(sb)
 return struct.unpack_from('<hhbb',snap,0x21000+sb-0x02000000)
for i in range(420):core.retro_run()
last.save(dest/'boot.png')
trace=[('boot',location())]
print(trace[-1],flush=True)
seq=[]
for ix,part in enumerate(sys.argv[2:]):
 name,count=part.split('='); count=int(count)
 pressed=set() if name=='idle' else {dict(start=3,up=4,down=5,left=6,right=7,battle=11,trainer=2,party=10,confirm=8)[name]}
 for i in range(count):
  core.retro_run()
  if i%4==0:seq.append(last.copy())
 last.save(dest/f'{ix:02d}-{name}.png')
 trace.append((f'{ix:02d}-{name}',location()))
 print(trace[-1],flush=True)
(dest/'trace.json').write_text(json.dumps(trace,indent=2)+'\n')
if seq:seq[0].save(dest/'route.gif',save_all=True,append_images=seq[1:],duration=67,loop=0)
core.retro_unload_game();core.retro_deinit()
