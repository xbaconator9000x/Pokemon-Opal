"""Indexed original-art R4 alternatives; use only in disposable pinned GBA fixtures."""
from pathlib import Path
from PIL import Image,ImageDraw
from collections import Counter
R=Path(__file__).resolve().parent
r3=R.parent/'targeted-r3'
base=Path(__file__).resolve().parents[4]
# Yulgard: new drawing on empty canvas, posed against pinned Mewtwo back's scale/gesture.
ref=Image.open(r3/'yulgard/back.png');m=Image.open(base/'hns-reference/graphics/pokemon/mewtwo/back.png')
assert ref.mode==m.mode=='P' and m.getbbox()==(7,2,57,63)
a=Image.new('P',(64,64),0);a.putpalette(ref.getpalette());d=ImageDraw.Draw(a)
# Low bent hips and cropped foreground legs, Mewtwo-like staged rear torso.
d.polygon([(19,43),(31,43),(41,45),(46,54),(43,63),(31,63),(27,56),(22,63),(12,63),(13,54)],fill=1)
d.polygon([(16,51),(24,49),(27,55),(22,63),(14,63)],fill=3);d.polygon([(33,48),(40,48),(44,57),(42,63),(34,63),(29,56)],fill=3)
d.polygon([(21,30),(28,25),(39,28),(45,38),(40,51),(31,54),(20,48),(16,38)],fill=1)
d.polygon([(23,32),(29,29),(38,31),(42,39),(38,48),(31,50),(22,45),(19,38)],fill=3)
d.line([(28,33),(29,40),(32,47),(35,50)],fill=4,width=2)
# Left down arm and near shoulder; right forearm raised toward opponent.
d.polygon([(18,32),(23,36),(20,44),(16,51),(10,55),(7,51),(10,43),(12,37)],fill=1)
d.polygon([(13,39),(18,37),(19,42),(15,49),(10,52),(10,48)],fill=3)
d.polygon([(9,51),(14,52),(15,57),(12,61),(7,60),(6,56)],fill=1)
d.polygon([(7,53),(12,54),(12,58),(8,59)],fill=4)
d.polygon([(39,32),(45,31),(49,36),(51,43),(56,39),(58,42),(54,50),(47,49),(43,44)],fill=1)
d.polygon([(43,34),(47,36),(48,42),(52,45),(49,47),(45,43)],fill=3)
d.polygon([(53,40),(49,35),(50,31),(53,33),(55,37),(56,30),(59,29),(60,34),(59,40),(62,36),(63,39),(60,46),(54,47),(50,43)],fill=1)
d.polygon([(52,36),(54,39),(58,39),(59,35),(58,43),(54,44)],fill=4)
# Head turned toward opponent: angled rear nape and one obscured cheek, no eye.
d.polygon([(24,15),(28,9),(34,7),(42,10),(47,17),(45,25),(40,30),(31,29),(25,25)],fill=1)
d.polygon([(27,15),(31,10),(37,10),(43,14),(45,19),(42,25),(38,28),(31,26),(27,22)],fill=3)
d.polygon([(34,10),(40,12),(44,17),(43,22),(39,25),(37,19)],fill=4)
d.line([(25,24),(31,29),(39,29),(44,25)],fill=6,width=2)
# Swept three-part crest, Yulgard markings and asymmetric guards.
for path in [[(29,12),(24,9),(14,7),(9,9),(15,4),(24,5),(35,9)],[(28,17),(20,14),(11,15),(8,19),(14,12),(22,11),(33,15)],[(27,21),(19,20),(13,24),(11,27),(14,20),(22,17),(30,19)]]:
 d.polygon(path,fill=1);d.line(path[1:5],fill=13,width=2)
d.line([(15,7),(20,6),(25,8)],fill=9,width=1)
d.polygon([(15,29),(21,27),(28,31),(27,39),(18,41),(12,36)],fill=1)
d.polygon([(15,31),(21,29),(26,32),(25,37),(18,39),(14,35)],fill=9)
d.line([(15,33),(21,30),(25,33)],fill=13,width=1)
d.polygon([(39,29),(45,30),(49,35),(46,41),(39,40),(35,35)],fill=1)
d.polygon([(39,31),(44,31),(47,35),(45,39),(39,38),(37,35)],fill=9)
d.line([(40,32),(45,34),(45,37)],fill=13,width=1)
assert a.getbbox()[0]>=6 and a.getbbox()[2]<=64
a.save(R/'yulgard/back.png')
# Water: preserve silhouette/eyes/foot contact and use existing dark blue ramps.
for n in ('platy','typus','thorpus'):
 src=Image.open(base/'water-review'/n/'overworld.png');assert src.mode=='P' and src.size==(192,32)
 dst=src.copy();changes=0
 for cell in range(6):
  for y in range(11,27):
   for x in range(2,30):
    X=cell*32+x
    if src.getpixel((X,y))!=1:continue
    nb=[src.getpixel((X+dx,y+dy)) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))]
    # Soften thick internal joins; never remove a silhouette pixel adjacent to transparency.
    if 0 not in nb and sum(v==1 for v in nb)>=2 and (x+y+cell)%3!=0:
     dst.putpixel((X,y),2);changes+=1
    elif 0 in nb and sum(v==1 for v in nb)>=2 and (x+2*y+cell)%7==0 and y>=17:
     dst.putpixel((X,y),2);changes+=1
 dst.save(R/'water'/n/'overworld.png')
 assert src.getpalette()==dst.getpalette()
 assert all((src.getpixel((x,y))==0)==(dst.getpixel((x,y))==0) for y in range(32) for x in range(192))
 assert all(src.getpixel((x,y))==dst.getpixel((x,y)) for y in range(27,32) for x in range(192))
 print('water',n,changes)
# Yartamuti: keep R3 shifted side cells, outer silhouette and foot rows.
src=Image.open(r3/'yartamuti/overworld.png');dst=src.copy();assert src.size==(384,64)
for cell in (0,1):
 x0=cell*64
 # Smaller opal glints: surrounding stare becomes body shadow; preserve one near-white pixel per eye.
 for x,y in [(25,50),(26,51),(39,50),(40,50),(39,51),(40,51),(38,51)]:dst.putpixel((x0+x,y),3)
 dst.putpixel((x0+26,50),13);dst.putpixel((x0+38,50),13)
 # Shorter teeth, two one-pixel glints instead of four-pixel bright blocks.
 for x,y in [(29,60),(35,60),(29,61),(30,61),(35,61),(36,61)]:dst.putpixel((x0+x,y),2)
 dst.putpixel((x0+30,60),10);dst.putpixel((x0+36,60),10)
 # Upper leg/gum join: replace black interior horizontal run with local body-tone shadow.
 for y in (54,55):
  for x in range(27,39):
   if src.getpixel((x0+x,y))==1 and all(src.getpixel((x0+x+dx,y+dy))!=0 for dx,dy in ((-1,0),(1,0),(0,-1),(0,1))):dst.putpixel((x0+x,y),2)
for cell in (4,5):
 x0=cell*64
 for y in range(47,57):
  for x in range(32,54):
   if src.getpixel((x0+x,y))==1 and all(src.getpixel((x0+x+dx,y+dy))!=0 for dx,dy in ((-1,0),(1,0),(0,-1),(0,1))):dst.putpixel((x0+x,y),2)
assert all((src.getpixel((x,y))==0)==(dst.getpixel((x,y))==0) for y in range(64) for x in range(384))
assert all(src.getpixel((x,y))==dst.getpixel((x,y)) for y in range(60,64) for x in range(384) if x//64 not in (0,1))
dst.save(R/'yartamuti/overworld.png')
print('Yartamuti',sum(a!=b for a,b in zip(src.getdata(),dst.getdata())))
# Lifegiver alternative from original natural frill, not R3 white membrane.
life=base/'legendary/lifegiver/graphics/pokemon/lifegiver'
for n in ('anim_front','back'):
 src=Image.open(life/(n+'.png'));dst=src.copy();assert src.mode=='P'
 # Recolour broad opal spots on natural frill to warm connected folds. Dedicated indices become tail-bulb only.
 for y in range(src.height):
  for x in range(src.width):
   v=src.getpixel((x,y))
   if v in (12,13,14):dst.putpixel((x,y),{12:7,13:6,14:5}[v])
 draw=ImageDraw.Draw(dst)
 frames=(0,64) if n=='anim_front' else (0,)
 for f in frames:
  # Tail tip is at upper right of front's curled tail; back crop has no identifiable tip.
  if n!='anim_front':continue
  y=f+29 if f==0 else f+28
  draw.polygon([(52,y-3),(55,y-4),(58,y-2),(59,y+1),(57,y+3),(53,y+2),(51,y)],fill=1)
  draw.polygon([(53,y-2),(56,y-3),(58,y-1),(57,y+2),(54,y+1),(52,y)],fill=7)
  draw.line([(53,y),(55,y-1),(57,y)],fill=12,width=1)
  draw.line([(54,y+1),(56,y+2),(58,y+1)],fill=13,width=1)
  draw.point((55,y-2),fill=14);draw.point((56,y-1),fill=7)
 dst.save(R/'lifegiver'/(n+'.png'))
a=Image.open(R/'lifegiver/anim_front.png');a.crop((0,0,64,64)).save(R/'lifegiver/front.png')
# Pale opal bulb uses slots 12–14; all pre-existing frill spots were mapped to warm colours.
for n in ('normal','shiny'):
 lines=(r3/'lifegiver'/f'{n}.pal').read_text().splitlines();assert lines[:3]==['JASC-PAL','0100','16']
 (R/'lifegiver'/f'{n}.pal').write_bytes(('\r\n'.join(lines)+'\r\n').encode())
# Only the lateral follower cells expose the curled tail tip at 32px; a tiny opal glint fits there.
follow=Image.open(life/'overworld.png');assert follow.mode=='P' and follow.size==(192,32)
out=follow.copy()
for cell in (4,5):
 X=cell*32
 for x,y,v in [(27,9,7),(28,10,7),(29,10,12),(28,11,14)]:
  assert follow.getpixel((X+x,y))!=0
  out.putpixel((X+x,y),v)
assert all((follow.getpixel((x,y))==0)==(out.getpixel((x,y))==0) for y in range(32) for x in range(192))
out.save(R/'lifegiver/overworld.png')
