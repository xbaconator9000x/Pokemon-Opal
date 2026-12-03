from pathlib import Path
from PIL import Image
import collections, struct, tempfile, subprocess, sys, json, hashlib
ROOT=Path(__file__).resolve().parent.parent
P=ROOT/'graphics/pokemon/yartamuti'
core=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else None
assert core and core.exists(),'Pass compiled H&S gbagfx core driver'
def chunks(p):
 data=p.read_bytes();i=8;o={}
 assert data[:8]==b'\x89PNG\r\n\x1a\n'
 while i<len(data):
  n=struct.unpack('>I',data[i:i+4])[0];t=data[i+4:i+8];o[t]=data[i+8:i+8+n];i+=12+n
 return o
def pix(p):return Image.open(P/p)
def pal(p):return [tuple(map(int,x.split())) for x in (P/p).read_text().splitlines()[3:]]
normal=pal('normal.pal');shiny=pal('shiny.pal');icon=pal('icon_palette_0.pal')
ow_normal=pal('overworld_normal.pal');ow_shiny=pal('overworld_shiny.pal')
assert all(v%8==0 for pp in [normal,shiny,ow_normal,ow_shiny] for rgb in pp for v in rgb)
checks=[]
def validate_png(name,size,pp,bit=4):
 im=pix(name);c=chunks(P/name)
 assert im.mode=='P' and im.size==size and im.getextrema()[1]<(1<<bit)
 assert c[b'IHDR'][8:10]==bytes([bit,3])
 assert len(c[b'PLTE'])==(1<<bit)*3
 if pp:assert list(c[b'PLTE'])==[v for rgb in pp for v in rgb]
 assert c[b'tRNS']==b'\x00'
 assert im.getextrema()[0]==0
 checks.append(name)
 return im
def same(a,b):assert a.size==b.size and a.tobytes()==b.tobytes()
def raw_4(frames):
 return bytes(i.getpixel((x+u,y+v))|(i.getpixel((x+u+1,y+v))<<4)
  for i in frames for y in range(0,i.height,8) for x in range(0,i.width,8) for v in range(8) for u in range(0,8,2))
def raw_1(im):
 return bytes(sum(im.getpixel((x+u,y+v))<<u for u in range(8)) for y in range(0,16,8) for x in range(0,16,8) for v in range(8))
def packed_rows(im,bit):
 d=im.tobytes();k=8//bit
 return bytes(sum(d[i+j]<<(8-bit*(j+1)) for j in range(k)) for i in range(0,len(d),k))
def frames(im,w,h,horizontal=False):
 return [im.crop((i*w,0,(i+1)*w,h) if horizontal else (0,i*h,w,(i+1)*h)) for i in range(im.width//w if horizontal else im.height//h)]
names={'front':(64,64),'front_2':(64,64),'anim_front':(64,128),'back':(64,64),'overworld':(384,64)}
for name,size in names.items():
 n=validate_png(name+'.png',size,ow_normal if name=='overworld' else normal);s=validate_png(name+'_shiny.png',size,ow_shiny if name=='overworld' else shiny);same(n,s)
for name in ('front','front_2'):assert pix(name+'.png').getbbox()[3]<=64
assert pix('front.png').tobytes()!=pix('front_2.png').tobytes()
assert pix('back.png').getbbox()[3]==64
for f,name in zip(frames(pix('anim_front.png'),64,64),('front','front_2')):same(f,pix(name+'.png'))
owframes=frames(pix('overworld.png'),64,64,True)
anchors=[]
for f,name in zip(owframes,['south_0','south_1','north_0','north_1','west_0','west_1']):
 n=validate_png('frames/'+name+'.png',(64,64),ow_normal);s=validate_png('frames/'+name+'_shiny.png',(64,64),ow_shiny);same(f,n);same(n,s)
 assert n.getbbox()[3]==63, (name,n.getbbox())
 anchors.append(n.getbbox())
for i in (0,2,4):assert owframes[i].tobytes()!=owframes[i+1].tobytes()
icons=frames(validate_png('icon.png',(32,64),icon),32,32)
for i,f in enumerate(icons):same(f,validate_png(f'icon_{i}.png',(32,32),icon))
assert icons[0].tobytes()!=icons[1].tobytes()
foot=validate_png('footprint.png',(16,16),None,1)
# All native bytes tested independently and against upstream C core.
rawchecks=[];palettechecks=[]
with tempfile.TemporaryDirectory() as t:
 t=Path(t)
 for n,fs,mw,mh,bit in [
  ('front',[pix('front.png')],8,8,4),('front_2',[pix('front_2.png')],8,8,4),
  ('anim_front',frames(pix('anim_front.png'),64,64),8,8,4),('back',[pix('back.png')],8,8,4),
  ('overworld',owframes,8,8,4),('icon',icons,4,4,4),('footprint',[foot],2,2,1)]:
  im=pix(n+'.png');expected=raw_4(fs) if bit==4 else raw_1(im)
  out=P/(n+f'.{bit}bpp');assert out.read_bytes()==expected
  (t/'row.bin').write_bytes(packed_rows(im,bit))
  subprocess.run([str(core),'tiles',str(t/'row.bin'),str(t/'core.bin'),str(im.width),str(im.height),str(bit),str(mw),str(mh)],check=True)
  assert (t/'core.bin').read_bytes()==expected
  rawchecks.append({'asset':out.name,'bytes':len(expected),'upstream_core_equal':True})
 for f in ['normal','shiny','overworld_normal','overworld_shiny','icon_palette_0']:
  colors=pal(f+'.pal');assert len(colors)==16
  v=b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in colors);assert (P/(f+'.gbapal')).read_bytes()==v and len(v)==32
  subprocess.run([str(core),'pal',str(P/(f+'.pal')),str(t/'core.bin')],check=True)
  assert (t/'core.bin').read_bytes()==v
  palettechecks.append(f)
result={'status':'PASS','hns_source_commit':'167aa6d537b109bb229c231ddce4616974c4da71','layout':'non-RRPM HNS','indexed_pngs_verified':len(checks),'normal_shiny_index_identity':True,'party_icon_palette_index':0,'party_icon_shared_normal_shiny':True,'follower_frame_order':['south0','south1','north0','north1','west0','west1'],'follower_ground_row':62,'oversized_follower_canvas':[64,64],'follower_sheet_size':[384,64],'follower_visible_bounds':[[a[2]-a[0],a[3]-a[1]] for a in anchors],'follower_bounds':anchors,'raw_graphics_checks':rawchecks,'palette_checks':palettechecks,'actual_upstream_gbagfx_core_byte_comparison':True,'full_png_cli_tested':False,'rom_build_tested':False,'emulator_tested':False}
(ROOT/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
