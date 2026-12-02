from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
import sys
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'graphics/pokemon/people'
SRC=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/'old'
PAL=[int(v) for l in (SRC/'overworld_normal.pal').read_text().splitlines()[3:] for v in l.split()]
def blank():
 i=Image.new('P',(32,32));i.putpalette(PAL);i.info['transparency']=0;return i
def poly(i,coords,c,o=None):
 ImageDraw.Draw(i).polygon(coords,fill=c,outline=o)
def line(i,coords,c):
 ImageDraw.Draw(i).line(coords,fill=c)
def px(i,x,y,c): i.putpixel((x,y),c)
# 1: deepest violet silhouette; 2-5: charcoal shading; 6-9,11,13: facets.
# New native artwork. All polygon coordinates and single-pixel highlights are
# authored for People, not taken from Machoke or extracted from reference pixels.
def leg(i,x,y,near,side):
 # Support and swing feet use the same anatomy; depth differs by two pixels.
 d=1 if side>0 else -1
 poly(i,[(x-2,y),(x+2,y),(x+2,y+3),(x+d+1,y+5),(x+d-1,y+6),(x+d-2,y+4),(x-2,y+3)],3,1)
 line(i,[(x-1,y+1),(x,y+3),(x+d,y+4)],4)
 # Lower projected shin and toes; retain the upper thigh in both frames.
 z=y+5 if near else y+3
 poly(i,[(x+d-1,z),(x+d+1,z),(x+d+1,z+1),(x+d+2,z+2),(x+d+1,z+3),(x+d-1,z+3),(x+d-2,z+2),(x+d-2,z+1)],3,1)
 line(i,[(x+d-1,z+1),(x+d,z+1)],5)
 line(i,[(x+d-1,z+2),(x+d+1,z+2)],4 if near else 3)
# Front/rear arms bend and counter-swing. Opposite shoulder stays stable,
# the forearm goes two pixels forward/back and a pixel in/out.
def arm(i,side,forward,rear):
 mirror=side>0
 a=blank()
 # width and height differ from the reference: People has separate shoulder jewel
 # and opal bracer with a charcoal bicep and separate fist.
 # Constant upper arm, 1-pixel shift of the lower arm and glove.
 poly(a,[(9,14),(12,15),(12,18),(10,20),(9,22),(6,22),(5,20),(6,18),(7,16)],3,1)
 poly(a,[(8,17),(10,16),(11,18),(9,20),(7,20),(6,19)],4)
 z=1 if forward else 0
 poly(a,[(7,19+z),(9,19+z),(10,21+z),(9,23+z),(7,24+z),(5,23+z),(5,21+z)],6,1)
 line(a,[(7,20+z),(8,20+z)],13);line(a,[(6,21+z),(8,21+z)],9);px(a,6,22+z,11)
 line(a,[(7,23+z),(8,23+z)],3)
 # Shoulder mineral cap: front has small light edge, rear mostly its top plane.
 poly(a,[(8,13),(11,13),(13,15),(12,17),(10,18),(7,17),(6,15)],6,1)
 line(a,[(8,14),(10,14),(11,15)],13)
 line(a,[(8,15),(10,15),(11,16)],9)
 px(a,8,16,11);px(a,10,16,7)
 if mirror:a=ImageOps.mirror(a)
 i.paste(a,(0,0),a.convert('RGBA').getchannel('A'))
def torso(i,rear,step):
 # hips lean toward supporting leg without lateral head jitter
 lean=0
 poly(i,[(12,13),(19,13),(21,16),(20,19),(18,21),(18+lean,23),(17,24),(14,24),(13+lean,23),(13,21),(11,19),(10,16)],3,1)
 if not rear:
  poly(i,[(12,15),(15,15),(16,17),(18,15),(20,16),(20,18),(18,20),(13,20),(11,18)],4)
  line(i,[(12,16),(14,16)],5);line(i,[(18,16),(19,16)],5)
  poly(i,[(15,16),(17,16),(18,18),(16,20),(14,18)],6,1)
  px(i,15,17,13);px(i,16,17,9);px(i,16,18,11)
  line(i,[(14,21),(17,21)],3)
  px(i,15,22,4)
 else:
  poly(i,[(12,15),(15,15),(16,17),(18,15),(20,16),(20,18),(18,20),(13,20),(11,18)],4)
  line(i,[(12,16),(14,17),(14,18)],5);line(i,[(18,16),(19,17),(18,18)],5)
  line(i,[(16,17),(16,20)],2)
  line(i,[(14,21),(17,21)],3)
def head_front(i):
 # Slender helmet/head and three swept crown blades. Top is prominent, face
 # has a small gold eye pair below the dome rather than a battle-view profile.
 poly(i,[(12,6),(18,6),(21,9),(22,12),(20,15),(17,16),(14,16),(11,14),(10,12),(10,9)],2,1)
 poly(i,[(12,8),(15,7),(18,7),(20,9),(20,11),(18,12),(13,12),(11,10)],4)
 poly(i,[(12,11),(14,12),(16,13),(18,12),(20,11),(20,13),(18,15),(13,15),(11,13)],4)
 # eyes below forehead, brows under gem ridge
 line(i,[(11,12),(13,13)],1);line(i,[(18,13),(20,12)],1)
 px(i,12,13,14);px(i,13,13,12);px(i,18,13,12);px(i,19,13,14)
 line(i,[(15,14),(16,14)],5)
 # side swept blades
 poly(i,[(11,8),(8,8),(9,5),(11,4),(12,6),(13,9),(13,11),(11,10)],2,1)
 line(i,[(10,6),(11,7),(11,9)],9);px(i,10,7,13)
 poly(i,[(19,9),(20,6),(21,4),(23,6),(23,8),(21,10),(19,11)],2,1)
 line(i,[(21,6),(22,7),(21,9)],9);px(i,21,7,13)
 # central blade top extends behind and upward; distinct from side prongs
 poly(i,[(13,6),(15,3),(16,3),(18,5),(19,8),(18,11),(16,13),(14,11),(13,9)],2,1)
 poly(i,[(15,4),(16,4),(17,6),(17,8),(15,8),(14,7)],13)
 line(i,[(15,8),(16,9),(16,11)],9);px(i,16,9,11)
def head_back(i):
 # same crown and head scale, upper blade surfaces sweep toward camera.
 poly(i,[(12,5),(15,3),(17,3),(20,5),(22,8),(22,12),(20,15),(17,16),(14,16),(11,14),(10,11),(10,8)],2,1)
 poly(i,[(12,7),(14,5),(18,5),(20,7),(20,9),(18,11),(13,11),(11,9)],4)
 poly(i,[(10,8),(12,7),(13,10),(13,13),(11,16),(10,14),(9,11)],2,1)
 line(i,[(11,9),(12,10),(11,12)],9);px(i,11,10,13)
 poly(i,[(19,7),(21,8),(23,11),(22,14),(20,16),(19,13),(19,10)],2,1)
 line(i,[(21,9),(21,11),(20,13)],9);px(i,21,10,13)
 poly(i,[(14,6),(17,6),(19,9),(18,12),(16,17),(14,15),(13,11),(13,8)],2,1)
 line(i,[(15,7),(16,7),(17,9),(16,10)],13)
 line(i,[(15,10),(16,11),(15,14)],9);px(i,16,12,11)
def south_north(rear,step):
 i=blank()
 # No 'neutral' frame: left and right leg stride alternately, counter-swinging
 # arms. The planted foot always reaches row 29, lifted foot ends higher.
 left_near=bool(step)
 leg(i,13,21,left_near,-1);leg(i,18,21,not left_near,1)
 arm(i,-1,not left_near,rear);arm(i,1,left_near,rear)
 torso(i,rear,step)
 (head_back if rear else head_front)(i)
 return i
def west(step):
 i=blank()
 # FAR foot/leg: visually higher in depth. NEAR leg: foreground, reaches anchor.
 # The two poses switch which leg is leading. This uses original silhouettes.
 if step==0:
  poly(i,[(15,21),(18,21),(18,24),(16,26),(13,26),(13,24),(14,22)],2,1)
  line(i,[(14,24),(16,23)],3);px(i,13,25,4)
  poly(i,[(16,21),(20,21),(20,24),(21,27),(20,29),(16,29),(15,27),(16,25)],2,1)
  line(i,[(17,23),(18,25),(19,27)],4);line(i,[(16,27),(18,27)],5)
 else:
  poly(i,[(16,21),(20,21),(20,23),(22,25),(21,27),(18,27),(17,25),(17,24)],2,1)
  line(i,[(20,24),(21,25)],3)
  poly(i,[(15,21),(19,21),(18,24),(17,26),(17,29),(13,29),(12,28),(13,26),(14,24)],2,1)
  line(i,[(16,23),(15,25),(15,27)],4);line(i,[(14,27),(16,27)],5)
 # far arm (recedes behind trunk), swinging opposite far leg
 if not step:
  poly(i,[(15,14),(18,14),(20,17),(22,19),(23,20),(23,22),(21,23),(19,21),(17,18)],2,1)
  line(i,[(21,20),(22,20)],9);px(i,22,21,13)
 else:
  poly(i,[(14,14),(17,14),(17,17),(14,20),(11,21),(10,20),(10,18),(12,17)],2,1)
  line(i,[(11,18),(12,18)],9);px(i,11,19,13)
 # torso seen from high side angle: forward chest near left, back at right.
 poly(i,[(13,13),(19,13),(22,16),(22,19),(20,22),(18,24),(14,24),(12,22),(11,19),(11,16)],3,1)
 poly(i,[(13,15),(16,14),(19,15),(20,17),(18,20),(15,21),(13,20),(12,18)],4)
 line(i,[(13,16),(15,15),(17,15)],5)
 px(i,12,18,13);px(i,13,19,9)
 # nearer shoulder cap. Forearm and upper arm change forward/back.
 # Near arm: keep elbow/shoulder stable; slight 2px horizontal change to the
 # bracer and hand is enough for a depth-projected swing.
 poly(i,[(17,15),(21,16),(21,19),(20,21),(20,24),(18,25),(15,24),(14,22),(15,19)],3,1)
 poly(i,[(16,19),(18,18),(19,20),(18,22),(16,22)],4)
 z=2 if step else 0
 poly(i,[(14+z,20),(16+z,20),(18+z,22),(17+z,24),(14+z,24),(13+z,22)],6,1)
 line(i,[(14+z,21),(16+z,21)],13);line(i,[(14+z,22),(16+z,22)],9);px(i,14+z,23,11)
 line(i,[(15+z,24),(16+z,24)],3)
 # rounded top surface of shoulder; same anchored position in both poses
 poly(i,[(16,14),(19,13),(22,14),(23,17),(21,19),(18,19),(15,17)],6,1)
 line(i,[(17,15),(19,14),(21,15)],13);line(i,[(18,16),(21,16)],9);px(i,17,16,11);px(i,20,17,7)
 # head: visible crown in a raised camera, short muzzle/eye area under helmet.
 poly(i,[(11,7),(16,5),(20,6),(23,9),(23,12),(20,15),(16,16),(12,15),(9,14),(8,12),(9,10)],2,1)
 poly(i,[(11,8),(15,6),(19,7),(21,9),(20,11),(15,12),(11,11),(10,10)],4)
 poly(i,[(9,11),(12,11),(14,12),(14,14),(12,15),(10,14),(9,13)],4)
 line(i,[(9,12),(11,12)],1);px(i,10,13,12);px(i,11,13,14)
 # sweeps curved from above temple toward the rear, not horizontal stripes
 poly(i,[(12,7),(16,4),(20,3),(25,4),(26,6),(23,5),(20,6),(17,8),(14,10),(12,9)],2,1)
 line(i,[(14,7),(17,5),(20,4),(23,4)],13)
 line(i,[(16,7),(18,6),(21,5)],9);px(i,17,6,11)
 poly(i,[(16,9),(20,7),(24,8),(27,10),(24,9),(21,10),(18,12),(16,11)],2,1)
 line(i,[(18,9),(20,8),(23,9)],9);px(i,21,8,13)
 poly(i,[(19,12),(23,10),(26,12),(27,14),(24,13),(21,14),(19,14)],2,1)
 line(i,[(21,12),(23,11),(24,12)],7);px(i,23,12,13)
 return i
if __name__=='__main__':
 P.mkdir(parents=True,exist_ok=True)
 frames=[south_north(False,0),south_north(False,1),south_north(True,0),south_north(True,1),west(0),west(1)]
 sheet=Image.new('P',(192,32));sheet.putpalette(PAL);sheet.info['transparency']=0
 for j,im in enumerate(frames):sheet.paste(im,(j*32,0))
 sheet.save(P/'overworld.png',bits=4,transparency=0)
