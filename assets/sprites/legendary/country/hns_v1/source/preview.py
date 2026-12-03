from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
P=ROOT/'graphics/pokemon/yartamuti'
O=ROOT/'previews';O.mkdir(exist_ok=True)
bg='#edf1e4';fg='#293833';card='#f8faf3'
def get(name):
 return Image.open(P/name).convert('RGBA')
def paste(dst,s,x,y,z=1):
 q=s.resize((s.width*z,s.height*z),Image.Resampling.NEAREST) if z!=1 else s
 dst.paste(q,(x,y),q)
def font(n,b=False):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
im=Image.new('RGB',(1080,770),bg);d=ImageDraw.Draw(im)
d.text((28,18),'YARTAMUTI  /  COUNTRY',font=font(30,True),fill=fg)
d.text((28,56),'GROUND / ROCK    ·    H&S 2.0.6 non-RRPM    ·    Native art V1',font=font(15),fill=fg)
for j,(suf,label) in enumerate([('','NORMAL'),('_shiny','SHINY — PROPOSED')]):
 y=100+j*276;d.rounded_rectangle((24,y,1056,y+260),radius=12,fill=card)
 d.text((40,y+10),label,font=font(15,True),fill=fg)
 for i,(name,lab) in enumerate([('front','Front 1'),('front_2','Front 2'),('back','Back')]):
  x=44+i*235
  paste(im,get(name+suf+'.png'),x,y+34,3);d.text((x+30,y+231),lab,font=font(13),fill=fg)
 d.text((780,y+32),'Actual pixel size (1×)',font=font(14,True),fill=fg)
 for i,name in enumerate(['front','front_2','back']):
  paste(im,get(name+suf+'.png'),780+i*76,y+58)
 d.text((780,y+145),'Walking (1×)',font=font(14,True),fill=fg)
 paste(im,get('overworld'+suf+'.png'),780,y+172)
d.text((27,661),'FOLLOWING SPRITES (2×)   ·   South / North / West',font=font(15,True),fill=fg)
paste(im,get('overworld.png'),24,680,2)
paste(im,get('overworld_shiny.png'),430,680,2)
d.text((840,657),'PARTY ICON / 2×',font=font(14,True),fill=fg)
q=get('icon.png')
paste(im,q.crop((0,0,32,32)),846,684,2);paste(im,q.crop((0,32,32,64)),920,684,2)
im.save(O/'Yartamuti_HNS_v1.png')
# Real engine 0,1,1,0 sequence, six ticks per command, plus mirrored west/east.
walk=[]
for t in (0,1,1,0):
 dst=Image.new('RGB',(660,346),bg);d=ImageDraw.Draw(dst)
 d.text((20,13),'YARTAMUTI — FOLLOWER WALK',font=font(20,True),fill=fg)
 for i,lab in enumerate(['SOUTH','NORTH','WEST','EAST']):
  x=16+i*162
  d.text((x+12,42),lab,font=font(13,True),fill=fg)
  for j,suf in enumerate(['','_shiny']):
   k=(min(i,2)*2+t)*32;q=get('overworld'+suf+'.png').crop((k,0,k+32,32))
   if i==3:q=ImageOps.mirror(q)
   paste(dst,q,x+3,58+j*134,4)
 walk.append(dst)
walk[0].save(O/'Yartamuti_Walking_v1.gif',save_all=True,append_images=walk[1:],duration=100,loop=0,disposal=2)
