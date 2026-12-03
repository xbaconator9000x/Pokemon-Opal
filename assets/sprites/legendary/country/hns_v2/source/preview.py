from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
P=ROOT/'graphics/pokemon/yartamuti';O=ROOT/'previews';O.mkdir(exist_ok=True)
bg='#e9eee1';fg='#293833';card='#f9faf4'
def get(n):return Image.open(P/n).convert('RGBA')
def font(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def paste(dst,q,x,y,z=1):
 if z!=1:q=q.resize((q.width*z,q.height*z),Image.Resampling.NEAREST)
 dst.paste(q,(x,y),q)
def txt(d,x,y,s,n=14,b=False):d.text((x,y),s,font=font(n,b),fill=fg)
im=Image.new('RGB',(1100,1000),bg);d=ImageDraw.Draw(im)
txt(d,24,17,'YARTAMUTI  /  COUNTRY',32,True);txt(d,24,58,'GROUND / ROCK    ·    Heart & Soul 2.0.6 non-RRPM    ·    Native art V2',15)
for j,(suf,label) in enumerate([('','NORMAL'),('_shiny','SHINY — PROPOSED')]):
 y=95+j*264;d.rounded_rectangle((20,y,1080,y+250),radius=12,fill=card);txt(d,36,y+10,label,15,True)
 for i,(name,lab) in enumerate([('front','Front 1'),('front_2','Front 2'),('back','Back')]):
  x=42+i*246;paste(im,get(name+suf+'.png'),x,y+28,3);txt(d,x+54,y+222,lab,13)
 txt(d,807,y+30,'Actual size (1×)',14,True)
 for i,name in enumerate(['front','front_2','back']):paste(im,get(name+suf+'.png'),807+i*76,y+56)
 txt(d,807,y+136,'Each battle view: 64×64',13)
 txt(d,807,y+159,'Index 0 transparent',13)
 txt(d,807,y+182,'≤15 visible colours',13)
y=631;d.rounded_rectangle((20,y,1080,979),radius=12,fill=card)
txt(d,36,y+10,'OVERSIZED FOLLOWER   ·   64×64 frames, 384×64 sheet',16,True)
txt(d,36,y+35,'Native visible size: 37–44 px wide, 39–41 px tall  /  South · North · West  /  2× below',13)
for j,suf in enumerate(['','_shiny']):
 q=get('overworld'+suf+'.png')
 paste(im,q,30,y+60+j*128,2)
 txt(d,817,y+67+j*128,'Normal (1×)' if not suf else 'Shiny (1×)',13,True)
 for i,k in enumerate([0,2,4]):paste(im,q.crop((64*k,0,64*(k+1),64)),819+i*81,y+87+j*128)
im.save(O/'Yartamuti_HNS_v2.png')
# True standard animation sequence: commands 0,1,1,0 each 6 ticks; east mirror.
walk=[]
for t in (0,1,1,0):
 dst=Image.new('RGB',(860,438),bg);d=ImageDraw.Draw(dst)
 txt(d,20,10,'YARTAMUTI — OVERSIZED FOLLOWER WALK',21,True)
 for i,lab in enumerate(['SOUTH','NORTH','WEST','EAST']):
  x=20+i*210;txt(d,x+42,42,lab,14,True)
  for j,suf in enumerate(['','_shiny']):
   k=min(i,2)*2+t;q=get('overworld'+suf+'.png').crop((64*k,0,64*(k+1),64))
   if i==3:q=ImageOps.mirror(q)
   paste(dst,q,x,45+j*190,3)
 walk.append(dst)
walk[0].save(O/'Yartamuti_Walking_v2.gif',save_all=True,append_images=walk[1:],duration=100,loop=0,disposal=2)
