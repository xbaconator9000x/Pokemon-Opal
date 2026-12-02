from PIL import Image, ImageDraw
from pathlib import Path
from collections import Counter
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
OLD=ROOT.parent/'audit/people'
OUT=ROOT/'graphics/pokemon/people'; OUT.mkdir(parents=True,exist_ok=True)
orig=Image.open(OLD/'anim_front.png')
PAL=orig.getpalette()
# Palette retains all original roles. Reduce the neon brightness of the opal
# midtones without changing the provisional shiny values.
def rgb5(r,g,b):return tuple((v<<3)|(v>>2) for v in (r,g,b))
cols=[rgb5(0,31,0),rgb5(2,1,3),rgb5(5,4,5),rgb5(8,7,8),rgb5(12,11,12),rgb5(18,16,16),rgb5(6,3,10),rgb5(11,4,16),rgb5(17,7,24),rgb5(24,7,17),rgb5(29,10,11),rgb5(31,18,6),rgb5(31,27,9),rgb5(6,23,29),rgb5(31,31,23),rgb5(19,13,4)]
PAL=[c for trip in cols for c in trip]
def blank(w,h):
 im=Image.new('P',(w,h)); im.putpalette(PAL);im.info['transparency']=0
 return im
def save(im,p): im.save(p,bits=4,transparency=0,optimize=False)
def poly(im,pts,fill,outline=None):
 ImageDraw.Draw(im).polygon(pts,fill=fill,outline=outline)
def line(im,pts,fill,width=1):
 ImageDraw.Draw(im).line(pts,fill=fill,width=width)
def rect(im,box,fill):
 ImageDraw.Draw(im).rectangle(box,fill=fill)
def dot(im,xy,fill):im.putpixel(xy,fill)
def components(mask):
 q=set(zip(*np.where(mask)[::-1])); result=[]
 while q:
  c=[q.pop()];k=0
  while k<len(c):
   x,y=c[k];k+=1
   for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
    n=(x+dx,y+dy)
    if n in q:q.remove(n);c.append(n)
  result.append(c)
 return result
# Preserve authored battle silhouette and anatomical clusters. Repaint each
# gemstone as broad directional facets on the exact original indexed grid.
def battle_front(f):
 im=orig.crop((0,f*64,64,(f+1)*64)); im.putpalette(PAL)
 a=np.array(im); b=a.copy()
 for c in components((a>=6)&(a<=13)):
  xmin=min(x for x,y in c);xmax=max(x for x,y in c);ymin=min(y for x,y in c);ymax=max(y for x,y in c)
  # Preserve psychic flame silhouette, but remove excess specks.
  effect=f==0 and xmin>=44 and ymax<=20
  if len(c)<=3:
   for x,y in c:b[y,x]=8 if len(c)>1 else 3
   continue
  w=max(1,xmax-xmin);h=max(1,ymax-ymin)
  for x,y in c:
   u=(x-xmin)/w;v=(y-ymin)/h
   if effect:
    px=13 if v<.38 else (8 if u>.62 else 9)
    if u>.8 and v<.6:px=12
   elif h<=4 and w>=6: # narrow swept crest
    px=13 if u<.30 else 9 if u<.65 else 7
    if v>.75:px=6
   else: # big faceted armour: dark underface, clear aqua and rose flashes
    t=u*.65+v*.7
    px=6 if t>.83 else 7 if t>.60 else 8
    if t<.32:px=13
    elif .32<=t<.60:px=9
    # Warm flash is subordinate and clustered; vary the hue distribution by facet.
    if len(c)>=24 and .37<t<.58 and u<.38 and v>.22:px=11
    if len(c)>=45 and .40<t<.50 and u<.26 and v>.35:px=12
   b[y,x]=px
 # Remove tiny bright specks in the dark body without blurring silhouettes.
 for y in range(1,63):
  for x in range(1,63):
   if a[y,x] in (4,5):
    ns=[a[y-1,x],a[y+1,x],a[y,x-1],a[y,x+1]]
    if not any(v>=4 and v<=5 for v in ns):b[y,x]=3
 # deliberate visible gold eye, stronger upper lid
 if f==0:
  for x,y,c in [(27,15,12),(28,15,14),(27,16,12),(28,16,4),(26,15,1)]:b[y,x]=c
 else:
  for x,y,c in [(29,22,12),(30,22,14),(29,23,12),(30,23,4),(28,22,1)]:b[y,x]=c
 im=Image.fromarray(b.astype('uint8'),'P');im.putpalette(PAL);return im
# Back battle sprite: camera behind left shoulder, looking toward upper right.
# Hand-placed native-pixel polygons. Far shoulder/arm deliberately compressed.
def battle_back():
 im=blank(64,64)
 # far arm, lifted fist
 poly(im,[(39,30),(47,27),(51,31),(56,24),(56,18),(59,16),(62,19),(62,27),(58,35),(51,42),(43,41)],2,1)
 poly(im,[(48,32),(52,31),(56,25),(59,25),(57,33),(51,39),(46,39)],3)
 poly(im,[(55,21),(54,17),(54,13),(55,12),(57,15),(57,11),(58,10),(59,11),(59,15),(60,12),(61,12),(62,14),(62,19),(61,23),(58,24),(55,22)],3,1)
 line(im,[(55,14),(56,17),(56,20),(58,21)],4)
 line(im,[(58,12),(58,16)],4);line(im,[(60,14),(60,17)],4)
 poly(im,[(49,27),(53,24),(57,26),(56,31),(51,35),(47,32)],7,1)
 poly(im,[(50,27),(53,25),(56,27),(53,29),(50,30)],13)
 poly(im,[(50,31),(53,29),(55,28),(54,32),(51,34)],9)
 # hips and torso (back, left shoulder nearer)
 poly(im,[(20,30),(33,27),(45,30),(48,38),(42,48),(40,53),(48,63),(15,63),(20,53),(18,43),(14,36)],2,1)
 poly(im,[(23,34),(31,32),(36,33),(33,39),(32,47),(38,52),(33,55),(24,50),(25,43)],3)
 poly(im,[(18,35),(25,32),(30,34),(27,39),(23,41),(18,38)],4)
 poly(im,[(31,34),(34,34),(35,40),(33,44),(31,42)],4)
 poly(im,[(22,39),(25,37),(27,38),(27,42),(25,46),(23,44)],3)
 line(im,[(24,34),(26,34),(28,35)],5)
 line(im,[(32,34),(33,35),(33,37)],5)
 poly(im,[(34,46),(36,43),(40,42),(39,45),(36,49)],3)
 line(im,[(41,35),(43,36),(44,38)],4)
 poly(im,[(39,34),(44,34),(46,38),(41,41),(36,40)],3)
 poly(im,[(22,51),(27,53),(28,58),(25,63),(18,63)],4)
 poly(im,[(35,53),(39,51),(44,60),(47,63),(37,63)],3)
 line(im,[(29,46),(28,52),(32,55),(30,60)],1,2)
 # near arm and fist
 poly(im,[(18,34),(13,31),(8,35),(5,43),(3,49),(4,55),(10,60),(17,59),(21,54),(20,47),(24,40)],2,1)
 poly(im,[(11,35),(15,35),(17,40),(12,44),(8,43)],4)
 poly(im,[(5,49),(9,46),(15,48),(19,52),(17,57),(11,59),(6,55)],3,1)
 poly(im,[(7,50),(11,48),(14,50),(16,54),(12,56),(7,55)],4)
 line(im,[(10,51),(10,55),(12,56)],2);line(im,[(14,51),(15,54)],2)
 # near forearm opal bracer
 poly(im,[(7,42),(12,40),(19,42),(21,46),(18,51),(12,51),(5,47)],7,1)
 poly(im,[(7,43),(12,41),(15,42),(11,45),(6,46)],13)
 poly(im,[(11,45),(15,42),(19,44),(18,47),(13,48),(8,47)],9)
 poly(im,[(7,45),(10,44),(12,45),(10,47),(8,47)],11)
 poly(im,[(12,49),(17,47),(20,46),(18,50),(15,50)],6)
 # near pauldron, domed gemstone
 poly(im,[(11,31),(13,27),(18,25),(24,26),(28,30),(27,36),(23,39),(16,38),(11,35)],6,1)
 poly(im,[(13,31),(15,28),(20,27),(23,28),(20,30),(16,32)],13)
 poly(im,[(17,32),(21,29),(25,29),(26,32),(23,35),(18,36),(14,34)],9)
 poly(im,[(14,31),(17,30),(19,31),(17,33),(15,33)],11)
 line(im,[(15,31),(16,31)],12)
 poly(im,[(14,35),(18,36),(23,35),(26,33),(25,37),(21,38),(17,37)],7)
 # far pauldron
 poly(im,[(39,27),(43,25),(48,27),(50,30),(48,35),(43,35),(39,32)],6,1)
 poly(im,[(42,27),(46,27),(48,29),(44,30),(41,29)],13)
 poly(im,[(43,30),(47,29),(49,31),(46,33),(42,33)],9)
 line(im,[(45,30),(46,31)],11)
 # head and neck, explicitly asymmetrical rear three-quarter
 poly(im,[(28,22),(38,21),(42,28),(40,33),(31,34),(26,29)],2,1)
 poly(im,[(30,24),(35,24),(37,28),(33,31),(29,29)],3)
 poly(im,[(23,12),(30,7),(39,8),(44,12),(47,18),(46,23),(42,27),(35,28),(27,25),(22,20)],2,1)
 poly(im,[(30,10),(38,10),(43,13),(45,16),(39,17),(32,15),(26,17)],4)
 poly(im,[(27,18),(32,16),(36,18),(35,24),(31,26),(26,23)],3)
 # right cheek and sliver of profile: gaze upper-right
 poly(im,[(42,15),(46,16),(49,19),(46,21),(45,24),(41,24),(40,21)],3,1)
 line(im,[(44,18),(46,18)],12);dot(im,(46,18),14)
 poly(im,[(41,21),(45,21),(45,23),(42,24)],4)
 # three swept-back crest blades; ring is never used as art.
 poly(im,[(38,10),(34,5),(27,3),(18,3),(9,7),(5,11),(15,8),(24,8),(30,12),(33,16),(39,15)],2,1)
 poly(im,[(8,9),(18,5),(26,4),(31,6),(34,9),(29,9),(24,7),(15,7)],9)
 poly(im,[(18,5),(26,4),(31,6),(28,7),(23,6)],13)
 poly(im,[(32,14),(26,10),(18,10),(9,14),(5,20),(14,16),(21,15),(26,18),(29,22),(35,20)],2,1)
 poly(im,[(8,17),(16,12),(22,11),(27,13),(30,16),(24,15),(19,13),(13,15)],9)
 poly(im,[(16,12),(22,11),(26,13),(23,14),(19,13)],13)
 poly(im,[(29,20),(22,17),(16,18),(12,22),(10,26),(18,23),(22,24),(26,27),(31,24)],2,1)
 poly(im,[(13,23),(17,19),(22,18),(26,20),(23,21),(18,20)],7)
 line(im,[(18,19),(22,19),(24,20)],13)
 return im
# 32x32 follower art. Hand-authored pixels, not scaled battle artwork.
# Body is drawn behind the oversized upper head/crown. Short legs and wide
# shoulder tops emphasize the overhead camera.
def gem(im,pts,lightpts,rosepts,shadowpts=None):
 poly(im,pts,6,1)
 poly(im,lightpts,13)
 poly(im,rosepts,9)
 if shadowpts:poly(im,shadowpts,7)
def feet(im,face,step):
 if face=='S':
  if not step:
   poly(im,[(11,24),(15,24),(15,28),(14,29),(10,29),(9,27)],3,1)
   poly(im,[(17,24),(21,24),(22,27),(21,29),(17,29)],3,1)
   line(im,[(11,27),(13,27)],5);line(im,[(18,27),(20,27)],5)
  else:
   poly(im,[(11,24),(15,24),(15,26),(14,27),(10,27)],3,1)
   poly(im,[(17,24),(21,24),(22,28),(21,29),(17,29)],3,1)
   line(im,[(11,25),(13,25)],4);line(im,[(18,27),(20,27)],5)
 elif face=='N':
  if not step:
   poly(im,[(11,24),(15,24),(15,28),(14,29),(10,29),(9,27)],2,1)
   poly(im,[(17,24),(21,24),(22,27),(21,29),(17,29)],2,1)
   line(im,[(11,26),(14,26)],4);line(im,[(18,26),(20,26)],4)
  else:
   poly(im,[(11,24),(15,24),(15,27),(13,27),(10,27)],2,1)
   poly(im,[(17,24),(21,24),(22,28),(21,29),(17,29)],2,1)
   line(im,[(11,25),(14,25)],4);line(im,[(18,27),(20,27)],4)
 else:
  if not step:
   poly(im,[(16,24),(20,24),(22,27),(21,28),(17,28),(15,26)],2,1)
   poly(im,[(12,24),(16,24),(16,27),(15,29),(10,29),(9,27)],3,1)
   line(im,[(11,27),(14,27)],5);line(im,[(18,26),(20,26)],4)
  else:
   poly(im,[(12,23),(16,23),(17,26),(15,27),(10,27),(9,26)],2,1)
   poly(im,[(17,24),(20,24),(21,28),(20,29),(15,29),(14,27)],3,1)
   line(im,[(16,27),(19,27)],5)
def follow_sn(face,step):
 im=blank(32,32);feet(im,face,step)
 # foreshortened compact torso and shoulder tops, splayed forearms
 poly(im,[(11,15),(20,15),(23,18),(22,23),(20,26),(12,26),(9,23),(9,18)],2,1)
 poly(im,[(12,18),(19,18),(20,21),(18,24),(13,24),(11,22)],3)
 poly(im,[(8,18),(11,19),(11,23),(9,25),(6,24),(5,22),(6,19)],2,1)
 poly(im,[(23,18),(26,19),(27,22),(25,25),(22,24),(21,22)],2,1)
 gem(im,[(5,20),(8,19),(11,21),(10,24),(7,24),(5,22)],[(6,20),(8,20),(7,21)],[(8,21),(10,22),(8,23),(6,22)])
 gem(im,[(21,21),(24,19),(26,20),(27,22),(25,24),(22,24)],[(23,20),(25,20),(24,21)],[(23,22),(25,21),(26,22),(24,23)])
 gem(im,[(5,16),(8,14),(11,15),(13,18),(11,20),(7,20),(5,19)],[(6,16),(8,15),(10,16),(8,17)],[(8,17),(11,16),(12,18),(9,19)])
 gem(im,[(19,17),(22,14),(25,15),(27,17),(26,20),(22,20),(19,19)],[(22,15),(24,15),(25,16),(23,17)],[(22,17),(25,16),(26,18),(23,19)])
 line(im,[(7,17),(8,17)],11);line(im,[(23,17),(24,17)],11)
 if face=='S':
  poly(im,[(14,20),(16,19),(18,20),(18,22),(16,24),(14,22)],6,1)
  line(im,[(15,21),(16,20),(17,21)],13);dot(im,(16,22),9)
 else:
  poly(im,[(13,18),(19,18),(19,21),(16,24),(13,21)],4)
  line(im,[(16,19),(16,23)],2)
 # head: crown oriented away from camera in south view; huge top facet
 if face=='S':
  poly(im,[(8,10),(11,6),(16,4),(21,6),(24,10),(24,14),(21,18),(16,20),(11,18),(8,15)],2,1)
  poly(im,[(10,10),(13,7),(19,7),(22,10),(21,13),(17,15),(13,14),(10,13)],4)
  poly(im,[(10,13),(13,13),(16,16),(19,13),(22,13),(21,16),(18,18),(14,18),(11,16)],3)
  line(im,[(11,15),(13,16)],1); line(im,[(19,16),(21,15)],1)
  line(im,[(11,15),(12,15)],12);line(im,[(20,15),(21,15)],12)
  dot(im,(12,16),14);dot(im,(20,16),14)
  # crest: central swept blade and two flanking tops, larger upper surfaces
  poly(im,[(15,3),(17,3),(18,6),(19,9),(18,13),(16,15),(14,13),(13,10),(14,6)],2,1)
  poly(im,[(15,4),(17,4),(18,7),(17,9),(15,8),(14,6)],13)
  poly(im,[(15,8),(17,9),(18,9),(17,12),(16,13),(15,11)],9)
  line(im,[(15,9),(15,10)],11)
  poly(im,[(8,7),(10,5),(11,8),(12,10),(12,13),(9,12),(7,10)],2,1)
  poly(im,[(8,8),(10,7),(11,10),(9,11)],9);dot(im,(9,8),13)
  poly(im,[(22,7),(21,5),(20,8),(20,12),(23,12),(25,10)],2,1)
  poly(im,[(21,8),(23,8),(24,10),(22,11)],9);dot(im,(22,8),13)
 else:
  poly(im,[(8,9),(11,5),(16,3),(21,5),(24,9),(24,14),(21,18),(16,19),(11,18),(8,14)],2,1)
  poly(im,[(10,9),(13,5),(18,5),(21,7),(22,10),(19,13),(13,13),(10,12)],4)
  # crown blades sweep toward camera (their tips below dome in north view)
  poly(im,[(11,8),(13,7),(14,12),(13,16),(10,19),(9,14)],2,1)
  poly(im,[(11,9),(13,9),(13,12),(11,15),(10,14)],9);dot(im,(12,10),13)
  poly(im,[(19,7),(21,8),(23,12),(22,16),(20,19),(19,15),(18,12)],2,1)
  poly(im,[(20,9),(21,10),(22,13),(21,15),(20,13)],9);dot(im,(21,11),13)
  poly(im,[(15,6),(17,6),(19,10),(18,14),(16,20),(14,18),(14,13),(13,10)],2,1)
  poly(im,[(15,7),(17,7),(18,10),(17,13),(15,12),(14,10)],13)
  poly(im,[(15,13),(17,13),(18,12),(17,16),(16,18),(15,16)],9)
  line(im,[(15,14),(15,15)],11)
 return im
def follow_w(step):
 im=blank(32,32);feet(im,'W',step)
 # far arm recedes AWAY from viewer, leg pairs offset depth-wise
 poly(im,[(18,15),(23,15),(25,19),(24,22),(21,23),(18,21)],2,1)
 gem(im,[(20,16),(23,15),(25,18),(24,21),(21,21),(19,19)],[(21,16),(23,16),(23,17)],[(22,18),(24,18),(23,20)])
 poly(im,[(12,15),(18,14),(22,17),(22,22),(19,25),(13,26),(10,23),(10,19)],3,1)
 poly(im,[(12,17),(17,16),(20,18),(19,21),(15,24),(12,22)],4)
 # chest gem visible at forward edge
 dot(im,(11,20),13);dot(im,(12,21),9)
 # shoulder upper facet is strongly visible; bracer hangs in viewer plane
 poly(im,[(14,17),(18,17),(20,21),(19,25),(16,26),(13,24),(12,20)],2,1)
 gem(im,[(12,16),(16,14),(21,15),(23,18),(21,21),(16,21),(12,19)],[(14,16),(17,15),(20,16),(17,17),(14,18)],[(17,18),(20,17),(22,18),(20,20),(16,20)])
 gem(im,[(14,22),(17,21),(20,22),(20,24),(18,26),(15,25),(13,24)],[(15,22),(17,22),(16,23)],[(16,23),(19,23),(18,25),(16,24)])
 line(im,[(16,17),(17,17)],11);line(im,[(16,23),(17,23)],11)
 # top-of-head crown broad and angled, low forward face, backward crest tips
 poly(im,[(8,9),(12,5),(18,4),(23,6),(25,10),(25,13),(21,16),(16,18),(10,17),(7,14),(6,12)],2,1)
 poly(im,[(8,10),(12,6),(18,5),(22,7),(23,10),(20,12),(14,13),(10,12)],4)
 poly(im,[(7,12),(10,12),(13,14),(13,16),(10,17),(7,15)],3)
 line(im,[(8,13),(10,13)],1);line(im,[(8,14),(10,14)],12);dot(im,(9,14),14)
 # swept crown blades, viewed from above (upper surface wide)
 poly(im,[(12,6),(16,3),(22,3),(26,5),(22,5),(19,7),(16,10),(12,10)],2,1)
 poly(im,[(14,6),(17,4),(21,4),(23,5),(19,5),(16,8),(13,8)],13)
 line(im,[(17,6),(19,5),(21,5)],9)
 poly(im,[(15,9),(20,7),(25,8),(27,11),(23,10),(20,11),(17,13),(13,12)],2,1)
 poly(im,[(16,10),(20,8),(24,9),(25,10),(21,10),(18,11)],9)
 line(im,[(17,10),(20,9),(22,9)],13);line(im,[(17,11),(18,11)],11)
 poly(im,[(17,13),(22,11),(26,13),(27,16),(23,14),(20,15),(17,16)],2,1)
 poly(im,[(19,13),(22,12),(25,13),(23,14),(21,14)],7);dot(im,(22,13),13)
 return im
# Party icon uses the source shared palette 0 and its constrained colours.
# The compact three-quarter walking pose is authored separately from battle and follower.
def party_icon(step):
 pal=[int(c) for l in (ROOT.parent/'audit/pal0.pal').read_text().splitlines()[3:] for c in l.split()]
 im=Image.new('P',(32,32));im.putpalette(pal);im.info['transparency']=0
 # legs: neutral versus short stride
 if step==0:
  poly(im,[(12,23),(16,23),(16,26),(13,29),(9,29),(8,27),(10,25)],14,15)
  poly(im,[(18,23),(21,23),(23,26),(23,28),(19,29),(17,27)],14,15)
  line(im,[(10,27),(13,27)],1);line(im,[(19,27),(21,27)],1)
 else:
  poly(im,[(12,23),(16,23),(16,25),(14,26),(10,26),(9,25)],14,15)
  poly(im,[(18,23),(21,23),(24,27),(23,29),(19,29),(17,27)],14,15)
  line(im,[(11,24),(13,24)],1);line(im,[(19,27),(22,27)],1)
 # torso and arms
 poly(im,[(12,14),(19,14),(22,17),(21,21),(18,25),(12,25),(10,22),(10,17)],14,15)
 poly(im,[(12,17),(16,16),(19,18),(17,22),(14,23),(12,21)],1)
 poly(im,[(8,16),(11,17),(12,20),(9,23),(6,23),(5,21),(5,18)],14,15)
 poly(im,[(19,16),(23,16),(25,18),(26,21),(24,24),(21,24),(19,22)],14,15)
 # armour defined with clustered shared palette flashes
 poly(im,[(6,16),(8,14),(11,15),(12,17),(10,19),(7,19),(5,18)],9,15)
 line(im,[(7,16),(8,15),(9,16)],12);line(im,[(9,17),(10,17)],10)
 poly(im,[(19,15),(22,14),(25,16),(25,18),(22,20),(19,18)],9,15)
 line(im,[(21,15),(23,16)],12);line(im,[(21,17),(23,17)],10)
 poly(im,[(6,19),(9,19),(10,21),(8,23),(5,21)],9,15)
 dot(im,(7,20),7);dot(im,(8,21),10)
 poly(im,[(21,20),(24,19),(26,21),(25,23),(22,24),(20,22)],9,15)
 line(im,[(22,21),(24,21)],10);dot(im,(22,20),12)
 poly(im,[(14,19),(16,18),(17,20),(15,22),(13,21)],9,15)
 dot(im,(15,20),12);dot(im,(16,20),10)
 # larger expressive three-quarter head and sweep
 poly(im,[(8,9),(11,6),(16,5),(21,7),(22,11),(19,14),(15,16),(10,15),(8,13),(7,11)],14,15)
 poly(im,[(9,9),(12,7),(17,7),(19,9),(16,12),(12,13),(9,12)],1)
 line(im,[(9,11),(11,11)],15);line(im,[(9,12),(11,12)],5)
 poly(im,[(9,8),(13,5),(19,3),(25,4),(27,6),(22,5),(18,7),(15,9)],9,15)
 line(im,[(14,6),(18,4),(21,4)],12);line(im,[(18,5),(21,5)],10)
 poly(im,[(14,8),(20,6),(25,7),(27,9),(23,8),(19,10),(16,12)],9,15)
 line(im,[(18,8),(21,7),(23,8)],10);dot(im,(20,8),7)
 poly(im,[(17,11),(22,9),(26,11),(27,13),(23,12),(20,13),(18,14)],14,15)
 line(im,[(20,11),(22,10),(24,11)],9);dot(im,(22,11),12)
 return im
if __name__=='__main__':
 front=blank(64,128)
 for f in range(2):front.paste(battle_front(f),(0,64*f))
 save(front,OUT/'anim_front.png')
 save(battle_back(),OUT/'back.png')
 follower=blank(192,32)
 for i,(face,step) in enumerate((('S',0),('S',1),('N',0),('N',1),('W',0),('W',1))):
  follower.paste(follow_w(step) if face=='W' else follow_sn(face,step),(32*i,0))
 save(follower,OUT/'overworld.png')
 import shutil
 for n in ('footprint.png','shiny.pal','overworld_shiny.pal'):shutil.copy2(OLD/n,OUT/n)
 icon=party_icon(0); sheet=Image.new('P',(32,64));sheet.putpalette(icon.getpalette());sheet.info['transparency']=0;sheet.paste(icon,(0,0));sheet.paste(party_icon(1),(0,32));save(sheet,OUT/'icon.png')
 for n in ('normal.pal','overworld_normal.pal'):
  (OUT/n).write_text('JASC-PAL\n0100\n16\n'+''.join(' '.join(map(str,c))+'\n' for c in cols))
