"""Original Australian 16x16 map art; deterministic 4bpp compiler for H&S layout_version hns."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import random, math, struct, json, csv
ROOT=Path(__file__).resolve().parent
NATIVE=ROOT/'data/tilesets/secondary'; PREVIEW=ROOT/'previews'
PREVIEW.mkdir(exist_ok=True)
def rgb(s):return tuple(bytes.fromhex(s))
def gba(c):return tuple((x>>3)*255//31 for x in c)
def palette(*colors):return [rgb('ff00ff')]+[gba(rgb(x)) for x in colors]+[(0,0,0)]*(15-len(colors))
# The four banks share a natural, 5-bit RGB palette vocabulary.
P={
7:palette('344a42','3d6750','528963','6eaa79','97c28a','bdd6a0','51654b','938b6d','b0a68d','dad4bb','f6eee0','e4bf56','f7df8a','5f8277','789c8c'),
8:palette('603b45','8b4e46','ad5d43','c6744c','d08051','e8a36b','f3bb88','f2cea0','a56c57','754d43','d19877','dca370','bc825a','8a8767','eece98'),
9:palette('363d49','565568','767984','a4a4a0','c3c2b1','eee4cf','f7f3df','77584c','9b7358','c19a71','ddbc91','a5c6cf','6c929e','5b8279','b8d1c9'),
10:palette('214958','286a74','398c8d','63b0a5','8bcfc0','b8e3d4','d8efdf','405b4a','567d58','75a36f','a8c681','c8dc9d','896b50','bca37e','eee0ad'),
11:palette('414955','606c78','8c9aa4','b6c7c8','e2e5d5','f4eed6','eac791','b98d60','887255','52606d','75a2b4','a0c9d5','d9e7de','bd6257','df9671'),
12:palette('473b4a','78535a','ae7069','d58a82','e7b4a0','f5d8af','846186','a790b5','c0accd','d9cce1','3a7c81','68b5a5','a3d5ba','a77e4f','f1d480')
}
def pic(w,h,c=0):return Image.new('P',(w,h),c)
def poly(d,pts,c):d.polygon(pts, fill=c)
def line(d,pts,c,w=1):d.line(pts,fill=c,width=w)
def rect(d,box,c):d.rectangle(box,fill=c)
def ellipse(d,box,c):d.ellipse(box,fill=c)
def dots(d, coords,c):
 for p in coords:d.point(p,fill=c)
def blob(d,cx,cy,rx,ry,seed,colors=(1,2,3,4,5),flowers=False):
 """Irregular hand-built clumps, with coherent scalloped edges, shade lower right."""
 r=random.Random(seed)
 def ring(scale,dx,dy):
  a=[]
  for i in range(18):
   theta=2*math.pi*i/18
   rad=(.84+r.random()*.23)*scale
   a.append((round(cx+dx+math.cos(theta)*rx*rad),round(cy+dy+math.sin(theta)*ry*rad)))
  return a
 poly(d,ring(1,0,0),colors[0]);poly(d,ring(.87,-.5,-.7),colors[1])
 poly(d,ring(.78,-1.1,-1.8),colors[2]);poly(d,ring(.64,-1.5,-1.7),colors[3])
 # A few irregular 3–5 pixel highlights read as leaves at native resolution.
 for _ in range(max(3,rx*ry//10)):
  xx=r.randint(-rx+2,rx-2);yy=r.randint(-ry+1,ry-1)
  if (xx/rx)**2+(yy/ry)**2<.40 and yy<2:
   x=cx+xx;y=cy+yy
   poly(d,[(x-1,y),(x,y-2),(x+2,y-1),(x+3,y+1),(x,y+2)],colors[4] if r.random()<.7 else colors[3])
 # clustered blade-like light pixels rather than dithering
 for _ in range(max(4,rx*ry//8)):
  xx=r.randint(-rx+2,rx-2);yy=r.randint(-ry+1,ry-1)
  if (xx/rx)**2+(yy/ry)**2<.53:
   x=cx+xx;y=cy+yy
   line(d,[(x,y),(x+1,y-1)],colors[4] if yy<0 and r.random()<.55 else colors[3])
   if flowers and r.random()<.70:
    dots(d,[(x,y),(x+1,y),(x,y+1)],12);d.point((x,y),fill=13)
def gum(seed=3,wide=False):
 im=pic(48 if wide else 32,48);d=ImageDraw.Draw(im);w=im.width;cx=w//2
 ellipse(d,(cx-11,40,cx+13,46),7);ellipse(d,(cx-9,40,cx+10,44),2)
 poly(d,[(cx-6,43),(cx-3,35),(cx-4,22),(cx-10,15),(cx-9,12),(cx-2,18),(cx,9),(cx+3,9),(cx+3,21),(cx+10,13),(cx+13,15),(cx+4,26),(cx+4,37),(cx+7,43)],8)
 poly(d,[(cx-4,42),(cx-2,35),(cx-2,23),(cx-7,16),(cx-5,16),(cx,22),(cx+1,14),(cx+2,24),(cx+10,16),(cx+11,16),(cx+2,28),(cx+2,38),(cx+5,42)],10)
 line(d,[(cx-1,39),(cx-1,33),(cx,31),(cx,26)],11);line(d,[(cx+3,33),(cx+2,30),(cx+3,27)],9)
 line(d,[(cx-3,36),(cx-2,35),(cx-3,32)],9);line(d,[(cx+4,18),(cx+7,14),(cx+8,9)],8,2)
 if wide:
  cl=[(10,15,9,7),(19,8,11,7),(32,11,13,9),(39,20,8,6),(24,20,12,8),(7,24,6,5)]
 else: cl=[(7,16,7,6),(15,8,9,7),(24,13,8,8),(26,22,5,5),(15,20,9,7),(5,24,5,4)]
 for i,(x,y,rx,ry) in enumerate(cl):blob(d,x,y,rx,ry,seed+i,(1,2,3,14,5))
 return im
def wattle():
 im=pic(32,32);d=ImageDraw.Draw(im)
 ellipse(d,(6,25,28,30),7);poly(d,[(10,28),(15,19),(9,11),(12,10),(17,17),(23,10),(25,12),(19,22),(21,28)],8);line(d,[(17,26),(17,20),(22,14)],10,2)
 for i,c in enumerate([(7,14,7,7),(15,7,9,7),(24,13,7,7),(17,17,10,7)]):blob(d,*c,55+i,(1,2,3,4,5),True)
 for x,y in [(4,12),(8,16),(12,5),(16,8),(21,9),(24,13),(26,17),(13,16),(18,20),(20,15)]:
  dots(d,[(x-1,y),(x,y-1),(x,y),(x+1,y+1)],12);d.point((x,y),fill=13)
 return im
def grass_tree():
 im=pic(32,32);d=ImageDraw.Draw(im)
 ellipse(d,(8,26,25,30),7)
 poly(d,[(10,28),(12,19),(11,14),(21,14),(20,21),(23,28)],1)
 for yy in range(20,28,3):line(d,[(12,yy),(20,yy+1)],8)
 line(d,[(16,12),(16,1)],8,2);line(d,[(16,1),(16,10)],9)
 for i in range(27):
  a=math.pi*i/26
  x=round(16+15*math.cos(a));y=round(15+12*math.sin(a))
  mid=(round(16+9*math.cos(a)),10+round(3*math.sin(a)))
  line(d,[(16,13),mid,(x,y)],1,2);line(d,[(16,12),mid,(x,y-1)],3 if i%3 else 5)
 return im
def tussock(seed=8,dry=False,w=16,h=16):
 im=pic(w,h);d=ImageDraw.Draw(im);r=random.Random(seed);cx=w//2;cy=h-3
 ellipse(d,(1,cy-2,w-2,h-1),7)
 for i in range(21):
  x=r.randint(1,w-2);y=r.randint(2,cy-1)
  pts=[(cx+r.randint(-3,3),cy),(round((cx+x)/2),y+2),(x,y)]
  line(d,pts,8 if dry else 2)
  line(d,[(pts[1][0],pts[1][1]),(x,y)],12 if dry else (4 if i%3 else 5))
 return im
def bottlebrush():
 im=pic(16,16);d=ImageDraw.Draw(im)
 for x,y in [(3,6),(10,3),(12,10),(4,11)]:
  line(d,[(8,14),(x,y)],11,2);line(d,[(8,11),(x,y+2)],12)
  poly(d,[(x-2,y+2),(x-2,y-1),(x,y-3),(x+2,y-2),(x+2,y+1),(x,y+3)],2)
  line(d,[(x-1,y+1),(x+1,y-1)],4);dots(d,[(x-1,y-1),(x+1,y),(x,y-2)],5)
 return im
def scrub(seed=1):
 im=pic(16,16);d=ImageDraw.Draw(im);ellipse(d,(2,11,14,15),7)
 blob(d,6,8,5,6,seed);blob(d,10,9,5,5,seed+1);return im
def rock(w=16,h=16,seed=1,mesa=False):
 im=pic(w,h);d=ImageDraw.Draw(im);r=random.Random(seed)
 # lightly broken, broad planar ochre sandstone surfaces
 if mesa:
  pts=[(1,h-7),(4,h-18),(8,h-25),(w//4,6),(w//2-3,3),(w*3//4,5),(w-8,10),(w-4,h-20),(w-2,h-6),(w-8,h-2),(7,h-2)]
 else:
  pts=[(1,h-4),(2,h//2),(w//4,h//4),(w//2,h//7),(w*3//4,h//4),(w-2,h//2),(w-1,h-4),(w-4,h-2),(4,h-2)]
 poly(d,pts,1);poly(d,[(x+(1 if x<w//2 else -1),y+(1 if y<h//2 else -1)) for x,y in pts],3)
 if mesa:
  poly(d,[(5,h-10),(8,h-25),(w//4+2,7),(w//2,5),(w*3//4,7),(w-10,12),(w-6,h-16),(w*2//3,h-19),(w//2,h-11),(w//3,h-15)],5)
  poly(d,[(w//4+2,8),(w//2,5),(w*3//4,7),(w-11,11),(w*2//3,14),(w//3,13)],6)
  for x in (10,20,32,45,53):
   y=r.randint(13,23);line(d,[(x,y),(x-2,y+10),(x+1,h-6)],2,2);line(d,[(x+1,y+1),(x-1,y+10),(x+2,h-7)],4)
  poly(d,[(6,h-13),(9,18),(13,10),(17,8),(12,25),(11,h-10)],4)
  poly(d,[(w-13,12),(w-8,21),(w-5,h-10),(w-11,h-7),(w-15,27)],2)
  line(d,[(8,h-13),(w//3,h-10),(w//2,h-12),(w*3//4,h-11),(w-4,h-9)],2)
 else:
  poly(d,[(2,h-6),(3,h//2),(w//4,h//4),(w//2,h//7+1),(w*3//4,h//4+1),(w-4,h//2),(w//2,h-5),(w//4,h-4)],5)
  poly(d,[(w//4,h//4),(w//2,h//7+1),(w*3//4,h//4+1),(w//2,h//2)],6)
  line(d,[(w//2,h//2),(w//2+2,h-4),(w-3,h-4)],2)
 for _ in range(w*h//28):
  x=r.randint(2,w-3);y=r.randint(3,h-3)
  if im.getpixel((x,y)) in (4,5,6):d.point((x,y),fill=4 if r.random()<.6 else 7)
 return im
def red_ground(seed=0):
 im=pic(16,16,5);d=ImageDraw.Draw(im);r=random.Random(seed)
 for _ in range(14):
  x=r.randrange(16);y=r.randrange(16);d.point((x,y),fill=r.choice([4,6,6,7]))
  if r.random()<.3 and x<15:d.point((x+1,y),fill=6)
 return im
def red_edge(side):
 # all outer edge pieces + inside corners, using transparent overlay on base grass
 im=red_ground(15);d=ImageDraw.Draw(im)
 if side=='center':return im
 edges=set(side)
 for y in range(16):
  for x in range(16):
   # border coordinates matching neighboring edge pieces
   top=3+(1 if x in (3,4,11,12) else 0)
   left=3+(1 if y in (3,4,11,12) else 0)
   dist=min([y-top if 'N'in edges else 99,15-y-top if 'S'in edges else 99,x-left if 'W'in edges else 99,15-x-left if 'E'in edges else 99])
   if dist<0:im.putpixel((x,y),0)
   elif dist==0:im.putpixel((x,y),3)
   elif dist==1:im.putpixel((x,y),6)
 return im
def inner_corner(corner):
 im=red_ground(15); 
 for y in range(16):
  for x in range(16):
   a=x if 'W'in corner else 15-x;b=y if 'N'in corner else 15-y
   if a+b<5:im.putpixel((x,y),0)
   elif a+b==5:im.putpixel((x,y),3)
   elif a+b==6:im.putpixel((x,y),6)
 return im
def cliff(side='middle'):
 im=pic(16,16);d=ImageDraw.Draw(im)
 poly(d,[(0,0),(15,0),(15,12),(13,14),(9,15),(5,14),(0,15)],1)
 poly(d,[(0,0),(15,0),(15,11),(12,13),(8,13),(5,12),(0,13)],3)
 poly(d,[(0,0),(15,0),(15,4),(12,5),(6,4),(3,6),(0,4)],6)
 line(d,[(0,5),(3,7),(8,6),(12,7),(15,6)],4)
 line(d,[(0,10),(5,9),(9,11),(15,9)],2)
 line(d,[(3,7),(4,11),(3,13)],4);line(d,[(11,5),(10,9),(12,12)],2)
 if side=='left':
  for y in range(16):
   for x in range(4 if y<9 else 2):im.putpixel((x,y),0)
  line(d,[(4,0),(3,5),(4,9),(2,13)],1)
 if side=='right':return cliff('left').transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 return im
def pandanus():
 im=pic(32,32);d=ImageDraw.Draw(im)
 ellipse(d,(8,25,27,30),8)
 for j in range(6):
  x=8+j*3;line(d,[(16,16),(15+j%2,22),(x,29)],13,2);line(d,[(16,17),(x,28)],14)
 line(d,[(16,24),(16,11)],13,4);line(d,[(15,22),(15,13)],14)
 for x,y in [(2,16),(0,9),(4,3),(12,1),(20,0),(28,3),(31,11),(30,21),(23,23),(9,24),(4,21)]:
  m=((x+16)//2,5+(y//4));poly(d,[(15,11),(m[0]-2,m[1]),(x,y),(m[0]+2,m[1]+2),(18,13)],8)
  line(d,[(16,11),m,(x,y)],10);line(d,[(16,10),m,(x,y-1)],11)
 return im
def mangrove(seed=5):
 im=pic(48,32);d=ImageDraw.Draw(im)
 ellipse(d,(4,25,44,31),8)
 for x in (8,13,18,25,31,39):line(d,[(24,16),(22 if x<24 else 26,22),(x,30)],13,3);line(d,[(24,17),(x,29)],14)
 for i,c in enumerate([(9,12,9,8),(20,8,13,8),(34,10,13,8),(39,18,8,6),(22,17,14,7),(7,19,6,5)]):blob(d,*c,seed+i,(8,9,10,11,12))
 return im
def coral(kind=0):
 im=pic(16,16);d=ImageDraw.Draw(im)
 ellipse(d,(1,12,15,15),1)
 if kind==0:
  for p in [[(8,14),(8,8),(5,4),(5,1)],[(8,9),(11,5),(14,4)],[(8,11),(4,9),(2,6)],[(8,8),(9,3),(10,1)]]:
   line(d,p,2,3);line(d,p,4,2);d.point(p[-1],fill=6)
 elif kind==1:
  for c in [(5,7,4,4),(10,8,4,6),(6,11,5,3)]:blob(d,*c,13,(1,7,8,9,10))
 else:
  for x,y,r in [(4,8,4),(10,7,4),(8,11,4)]:
   ellipse(d,(x-r,y-r,x+r,y+r),2);ellipse(d,(x-r+1,y-r+1,x+r-1,y+r-1),3);ellipse(d,(x-r+2,y-r+2,x+r-1,y+r-1),5);ellipse(d,(x-1,y-1,x+1,y+1),2)
 return im
def reef_floor():
 im=pic(16,16,4);d=ImageDraw.Draw(im)
 for p in [[(0,4),(4,4),(6,2),(10,2)],[(5,12),(10,12),(13,9),(15,9)],[(1,15),(4,14)]]:line(d,p,5);line(d,[(x,y+1) for x,y in p],3)
 return im
def reef_edge(s,inside=False):
 im=reef_floor()
 for y in range(16):
  for x in range(16):
   if inside:
    xx=x if 'W'in s else 15-x;yy=y if 'N'in s else 15-y;dist=xx+yy-5
   else:
    offx=3+int(x in (3,4,11,12));offy=3+int(y in (3,4,11,12));dist=min(y-offx if 'N'in s else 99,15-y-offx if 'S'in s else 99,x-offy if 'W'in s else 99,15-x-offy if 'E'in s else 99)
   if dist<0:im.putpixel((x,y),0)
   elif dist==0:im.putpixel((x,y),2)
   elif dist==1:im.putpixel((x,y),3)
 return im
def reef_sandbar():
 im=reef_floor();d=ImageDraw.Draw(im)
 poly(d,[(1,5),(5,3),(12,4),(14,8),(11,12),(5,13),(1,10)],3);poly(d,[(3,6),(6,4),(11,5),(12,8),(10,11),(5,11),(3,9)],5)
 poly(d,[(5,6),(9,6),(11,8),(9,10),(5,9)],6)
 return im
def shell():
 im=pic(16,16);d=ImageDraw.Draw(im)
 poly(d,[(3,11),(2,7),(4,4),(7,5),(9,3),(12,5),(13,9),(8,13)],13)
 poly(d,[(3,8),(4,5),(7,6),(9,4),(12,6),(12,9),(8,12)],15)
 for x,y in [(4,6),(7,7),(10,6),(12,8)]:line(d,[(x,y),(8,12)],14)
 return im
def cottage(raised=True):
 w,h=(64,64) if raised else (48,48);im=pic(w,h);d=ImageDraw.Draw(im);cx=w//2
 # shadow, tall weatherboard facade, elevated verandah and ridge metal roof
 roofbot=31 if raised else 25; floor=48 if raised else 39
 ellipse(d,(3,h-12,w-3,h-2),2)
 rect(d,(5,roofbot-3,w-6,floor),1);rect(d,(7,roofbot-3,w-8,floor-1),6)
 for y in range(roofbot+1,floor,4):line(d,[(7,y),(w-8,y)],8)
 # back roof face, front face / corrugation
 poly(d,[(2,roofbot-10),(12,4),(w-13,4),(w-3,roofbot-10),(w-3,roofbot),(2,roofbot)],1)
 poly(d,[(4,roofbot-11),(13,5),(w-14,5),(w-5,roofbot-11)],3)
 poly(d,[(4,roofbot-11),(w-5,roofbot-11),(w-4,roofbot-2),(3,roofbot-2)],4)
 for x in range(9,w-6,4):
  line(d,[(x,roofbot-10),(x,roofbot-3)],3);line(d,[(x+1,roofbot-10),(x+1,roofbot-3)],5)
 for x in range(14,w-12,4):line(d,[(x,6),(max(5,x-2),roofbot-12)],2)
 line(d,[(13,5),(w-14,5)],5);line(d,[(2,roofbot-1),(w-3,roofbot-1)],2,2)
 # verandah and glazing
 for x in (10,w-22):
  rect(d,(x,roofbot+2,x+10,roofbot+10),1);rect(d,(x+1,roofbot+3,x+9,roofbot+8),11)
  line(d,[(x+1,roofbot+3),(x+8,roofbot+3)],12);line(d,[(x+5,roofbot+2),(x+5,roofbot+10)],5)
 rect(d,(cx-5,roofbot+2,cx+5,floor-1),1);rect(d,(cx-4,roofbot+3,cx+4,floor-1),8);rect(d,(cx-3,roofbot+4,cx+3,roofbot+8),11);d.point((cx+3,floor-4),fill=6)
 if raised:
  # verandah poles, balustrade, stilts & front staircase
  for x in (7,20,w-21,w-8):rect(d,(x,roofbot,x+1,floor),5)
  for x in (7,w-21):
   line(d,[(x,floor-7),(x+13,floor-7)],2,2);line(d,[(x,floor-6),(x+13,floor-6)],5)
   for i in range(x+2,x+13,3):line(d,[(i,floor-5),(i,floor-1)],5)
  rect(d,(5,floor,w-6,floor+2),8);line(d,[(5,floor),(w-6,floor)],7)
  for x in (8,19,w-21,w-9):rect(d,(x,floor+3,x+2,h-6),1);line(d,[(x+1,floor+3),(x+1,h-6)],8)
  for y in range(floor+1,h-2,3):
   rect(d,(cx-7,y,cx+7,y+1),8);line(d,[(cx-7,y),(cx+7,y)],7)
  line(d,[(cx-8,floor),(cx-8,h-3)],5);line(d,[(cx+8,floor),(cx+8,h-3)],5)
 else:
  rect(d,(4,floor,w-5,floor+3),8);rect(d,(cx-7,floor,cx+7,floor+5),7)
 return im
def shed():
 im=pic(48,32);d=ImageDraw.Draw(im)
 rect(d,(5,14,43,29),1);rect(d,(6,15,42,28),3)
 poly(d,[(1,14),(6,4),(40,4),(46,14),(46,17),(1,17)],1)
 poly(d,[(3,13),(7,5),(39,5),(44,13)],4)
 for x in range(6,44,3):line(d,[(x,7),(x,13)],3)
 rect(d,(2,14,45,16),2);line(d,[(2,14),(45,14)],5)
 rect(d,(10,18,27,28),1);rect(d,(12,19,25,28),2);line(d,[(19,19),(19,28)],4)
 rect(d,(32,19,39,25),1);rect(d,(33,20,38,23),11)
 return im
def tank():
 im=pic(32,32);d=ImageDraw.Draw(im)
 ellipse(d,(3,24,29,31),1)
 rect(d,(4,9,27,25),1);ellipse(d,(4,20,27,29),1);rect(d,(5,10,26,24),3);ellipse(d,(5,19,26,27),3)
 for x in range(6,26,4):line(d,[(x,11),(x,24)],2);line(d,[(x+1,11),(x+1,24)],4)
 for yy in (15,22):line(d,[(5,yy),(26,yy)],2)
 ellipse(d,(4,4,27,15),1);ellipse(d,(5,5,26,13),4);ellipse(d,(7,6,24,11),5)
 rect(d,(12,4,19,7),2);rect(d,(13,4,18,5),3);line(d,[(25,22),(29,22),(29,27)],2,2)
 return im
def windmill():
 im=pic(32,48);d=ImageDraw.Draw(im);cx=15;cy=13
 ellipse(d,(5,43,27,47),1)
 line(d,[(7,44),(15,14),(24,44)],2,2);line(d,[(8,43),(15,16),(23,43)],4)
 for y in (24,32,40):
  a=round(15-(y-14)*.25);b=round(15+(y-14)*.28)
  line(d,[(a,y),(b,y)],2);line(d,[(a,y),(b+2,y+7)],3);line(d,[(b,y),(a-2,y+7)],3)
 for i in range(12):
  a=math.pi*2*i/12; x=round(cx+11*math.cos(a));y=round(cy+11*math.sin(a));b=a+.20
  poly(d,[(cx,cy),(x,y),(round(cx+12*math.cos(b)),round(cy+12*math.sin(b))),(round(cx+4*math.cos(b)),round(cy+4*math.sin(b)))],1)
  line(d,[(cx,cy),(x,y)],4)
 ellipse(d,(cx-3,cy-3,cx+3,cy+3),1);ellipse(d,(cx-2,cy-2,cx+2,cy+2),5);return im
def sign():
 im=pic(16,16);d=ImageDraw.Draw(im);rect(d,(7,8,8,15),8)
 poly(d,[(8,0),(15,6),(8,12),(0,6)],1);poly(d,[(8,1),(14,6),(8,11),(1,6)],15)
 # tiny original hopping animal silhouette
 line(d,[(5,8),(8,6),(10,7),(11,5),(10,3)],1);line(d,[(8,6),(7,4)],1);line(d,[(8,7),(7,9),(9,9)],1)
 return im
def fence(which):
 im=pic(16,16);d=ImageDraw.Draw(im)
 if which in ('horizontal','left','right'):
  x1=3 if which=='left' else 0;x2=12 if which=='right' else 15
  for y in (6,10):line(d,[(x1,y),(x2,y)],3);line(d,[(x1,y-1),(x2,y-1)],4)
  for x in (2,12):
   if x1<=x<=x2:rect(d,(x,3,x+2,13),1);line(d,[(x+1,3),(x+1,12)],10)
 elif which=='vertical':
  for x in (6,10):line(d,[(x,0),(x,15)],3)
  for y in (3,11):rect(d,(5,y,11,y+2),1);line(d,[(6,y),(10,y)],10)
 return im
# Compiler: deduplicate raw indexed 8x8 graphical tiles; palette assigned per tile entry.
BASE=640; GRASS=[0x026c,0x026d,0x0013,0x0013]; WATER=[0x61a0,0x61a1,0x61a2,0x61a3]; BLANK=0
class Bank:
 def __init__(self,name):
  self.name=name;self.tiles=[bytes(64)];self.lookup={self.tiles[0]:0};self.entries=[];self.attrs=[];self.assets=[];self.metas=[]
 def get(self,im,pal,x,y):
  t=bytes(im.crop((x,y,x+8,y+8)).getdata())
  if t not in self.lookup:self.lookup[t]=len(self.tiles);self.tiles.append(t)
  return (BASE+self.lookup[t])|(pal<<12)
 def add(self,name,im,pal,base='grass',behavior=0,layer=1,collision='blocked',canopy=False):
  assert im.width%16==im.height%16==0
  start=len(self.entries)
  self.assets.append((name,im,pal,base,start))
  for y in range(0,im.height,16):
   for x in range(0,im.width,16):
    ov=[self.get(im,pal,x+dx,y+dy) for dy in (0,8) for dx in (0,8)]
    bg=GRASS if base=='grass' else WATER if base=='water' else [0]*4
    # For opaque art, the lower layer is blank (no copied pixels); all art is secondary.
    # For tree upper rows, use split: ground on bottom and canopy on top.
    lr=2 if canopy and y<im.height-16 else layer
    entry=bg+ov;attr=(lr<<12)|behavior
    self.entries.append(entry);self.attrs.append(attr)
    self.metas.append(dict(id=f'0x{BASE+len(self.entries)-1:03X}',asset=name,x=x//16,y=y//16,palette=pal,behavior=behavior,layer=lr,collision_hint='passable canopy / verify priority' if lr==2 else collision))
  return start
 def write(self):
  p=NATIVE/self.name;p.mkdir(parents=True,exist_ok=True);(p/'palettes').mkdir(exist_ok=True)
  assert len(self.tiles)<=384 and len(self.entries)<=384,(self.name,len(self.tiles),len(self.entries))
  # H&S uses 128px wide sheets, pad to native secondary capacity (384 tiles).
  t=pic(128,192);t.putpalette([v for c in P[7] for v in c])
  for n,raw in enumerate(self.tiles):
   a=pic(8,8);a.putdata(raw);t.paste(a,(n%16*8,n//16*8))
  t.save(p/'tiles.png',bits=4)
  (p/'metatiles.bin').write_bytes(b''.join(struct.pack('<8H',*e) for e in self.entries))
  (p/'metatile_attributes.bin').write_bytes(b''.join(struct.pack('<H',a) for a in self.attrs))
  for i in range(13):
   pal=P[i] if i in P else [(0,0,0)]*16
   (p/'palettes'/f'{i:02}.pal').write_text('JASC-PAL\n0100\n16\n'+''.join(' '.join(map(str,c))+'\n' for c in pal))
  (p/'metatiles.json').write_text(json.dumps(self.metas,indent=2)+'\n')
  # Original art previews. Green is an approximate backdrop, no upstream graphics embedded.
  self.preview()
  return dict(bank=self.name,raw_unique_8x8=len(self.tiles),raw_capacity=384,metatiles=len(self.entries),palette_banks=6)
 def preview(self):
  # Map-sized assets are shown at 3x integer scale, transparent silhouettes over appropriate backdrop.
  scale=3; cards=[]; font=ImageFont.load_default(size=13)
  for name,im,pal,base,start in self.assets:
   # wide, tidy labelled catalog tile
   col=(121,199,155) if base=='grass' else P[10][4] if base=='water' else P[8][5]
   out=Image.new('RGB',im.size,col);a=Image.new('RGBA',im.size)
   a.putdata([(*P[pal][n],255 if n else 0) for n in im.getdata()]);out.paste(a,(0,0),a)
   cards.append((name,out.resize((im.width*scale,im.height*scale),Image.Resampling.NEAREST),start,im))
  W=840; x=14;y=44; row=0; placed=[]
  for name,im,start,raw in cards:
   cw=max(118,im.width+24);ch=im.height+38
   if x+cw>W-14:x=14;y+=row+12;row=0
   placed.append((x,y,cw,ch,name,im,start));x+=cw+10;row=max(row,ch)
  out=Image.new('RGB',(W,y+row+15),'#1c302d');d=ImageDraw.Draw(out)
  d.text((16,12),self.name.replace('opal_','').replace('_',' ').upper()+'  /  POKEMON OPAL',fill='#f0e9d4',font=ImageFont.load_default(size=20))
  for x,y,cw,ch,n,im,start in placed:
   d.rounded_rectangle((x,y,x+cw,y+ch),radius=5,fill='#2d4641')
   out.paste(im,(x+(cw-im.width)//2,y+5));d.text((x+7,y+im.height+10),n.replace('_',' '),fill='#f0e9d4',font=font)
   d.text((x+7,y+im.height+24),f'#{start+640:03X}',fill='#a7c5b2',font=ImageFont.load_default(size=11))
  out.save(PREVIEW/(self.name+'.png'))
def make():
 b=Bank('opal_bushland');b.add('ghost_gum',gum(),7,canopy=True);b.add('river_red_gum',gum(9,True),7,canopy=True);b.add('golden_wattle',wattle(),7,canopy=True)
 b.add('grass_tree',grass_tree(),7,canopy=True);b.add('native_scrub',scrub(),7);b.add('native_scrub_alt',scrub(19),7);b.add('tussock',tussock(),7,behavior=2,collision='passable encounter',layer=0);b.add('small_tussock',tussock(22),7,collision='passable decor')
 b.add('sandstone_boulder',rock(),8);b.add('fallen_log',fallen_log(),7);b.add('banksia',banksia(),7);b.add('bottlebrush',bottlebrush(),12)
 a=Bank('opal_red_centre')
 # 3x3 outer edges and four inner corners; all combinations support compact connected patches.
 for s in ('NW','N','NE','W','center','E','SW','S','SE','NS','WE','NWE','SWE','NSW','NSE','NSWE'):a.add('red_'+s,red_edge(s),8,collision='passable',layer=1)
 for s in ('NW','NE','SW','SE'):a.add('inset_'+s,inner_corner(s),8,collision='passable',layer=1)
 a.add('red_dirt_alt',red_ground(77),8,base='none',behavior=0,collision='passable')
 a.add('spinifex',tussock(17,True),7,base='none',behavior=2,layer=0,collision='passable encounter; place over red ground using editor') # fixed below to use baked red floor in lower layer
 a.add('red_boulder',rock(32,16,22),8,base='none');a.add('monolith',rock(64,48,42,True),8,base='none')
 for s in ('left','middle','right'):a.add('cliff_'+s,cliff(s),8,base='none')
 a.add('dry_shrub',scrub(31),7,base='none')
 c=Bank('opal_tropical_coast');c.add('pandanus',pandanus(),10,canopy=True);c.add('mangroves',mangrove(),10,canopy=True);c.add('mangrove_water',mangrove(12),10,base='water',behavior=21,canopy=True)
 c.add('reef_shallows',reef_floor(),10,base='none',behavior=21,collision='surfable',layer=1)
 for i,n in enumerate(('staghorn_coral','brain_coral','plate_coral')):c.add(n,coral(i),12,base='water',behavior=21,collision='surfable decorative',layer=1)
 c.add('shell',shell(),10,collision='passable decor');c.add('reef_sandbar',reef_sandbar(),10,base='water',behavior=21,collision='surfable decor')
 c.add('coastal_tussock',tussock(15),7,collision='passable decor')
 for side in ('NW','N','NE','W','E','SW','S','SE','NS','WE','NWE','SWE','NSW','NSE','NSWE'):c.add('reef_'+side,reef_edge(side),10,base='water',behavior=21,collision='surfable',layer=1)
 for side in ('NW','NE','SW','SE'):c.add('reef_inset_'+side,reef_edge(side,True),10,base='water',behavior=21,collision='surfable',layer=1)
 t=Bank('opal_country_town');t.add('queenslander',cottage(),11,canopy=False);t.add('weatherboard_cottage',cottage(False),11);t.add('corrugated_shed',shed(),11);t.add('rainwater_tank',tank(),11);t.add('windmill',windmill(),11,canopy=True)
 t.add('wildlife_sign',sign(),12);t.add('wire_fence',fence('horizontal'),9);t.add('fence_left',fence('left'),9);t.add('fence_right',fence('right'),9);t.add('fence_vertical',fence('vertical'),9)
 # Replace red-center nonopaque art backgrounds with actual red ground references, avoiding empty BGs.
 red_center=a.entries[4][4:]
 for e,meta in zip(a.entries,a.metas):
  if meta['asset'] in ('spinifex','red_boulder','monolith','cliff_left','cliff_middle','cliff_right','dry_shrub'):e[:4]=red_center
 reef_index=next(j for j,m in enumerate(c.metas) if m['asset']=='reef_shallows')
 for e,m in zip(c.entries,c.metas):
  if m['asset'] in ('staghorn_coral','brain_coral','plate_coral'):e[:4]=c.entries[reef_index][4:]
 # Coast shells and grass have transparent areas; mangrove water uses existing base water.
 # Town foliage reuse native base grass, building roof footprints are mapper-defined.
 return [b,a,c,t]
def fallen_log():
 im=pic(32,16);d=ImageDraw.Draw(im);ellipse(d,(1,10,31,15),7)
 poly(d,[(3,4),(23,1),(29,4),(31,9),(25,13),(5,13),(1,9)],1)
 poly(d,[(4,5),(23,2),(27,5),(26,11),(6,12),(2,9)],8)
 line(d,[(4,6),(11,5),(21,3),(25,4)],10,2);line(d,[(4,10),(15,8),(23,8)],9)
 ellipse(d,(22,3,30,12),8);ellipse(d,(23,4,29,11),10);ellipse(d,(25,6,28,9),9);d.point((26,7),fill=8)
 return im
def banksia():
 im=pic(16,32);d=ImageDraw.Draw(im);ellipse(d,(2,26,14,31),7);line(d,[(8,29),(8,17),(7,9)],8,2)
 for i,c in enumerate([(5,19,5,5),(11,20,4,5),(7,13,6,6)]):blob(d,*c,12+i)
 for x,y in [(4,5),(10,7)]:
  rect(d,(x-1,y,x+2,y+7),8);rect(d,(x,y,x+1,y+6),12);dots(d,[(x,y),(x+1,y+2),(x,y+4)],13)
 return im
if __name__=='__main__':
 stats=[b.write() for b in make()]
 (ROOT/'capacity.json').write_text(json.dumps(stats,indent=2)+'\n')
 print(json.dumps(stats,indent=2))
