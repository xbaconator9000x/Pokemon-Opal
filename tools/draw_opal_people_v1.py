from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import struct, json, hashlib, zipfile
P=Path(__file__).parent; O=P/'pack'; O.mkdir(exist_ok=True)
# Hardware-native 5-bit RGB channels, expanded to PNG bytes with bit replication.
normal5=[(12,22,17),(3,2,4),(6,5,8),(10,9,13),(15,14,19),(8,5,17),(14,9,26),(8,17,27),(8,26,29),(9,26,17),(27,8,19),(31,13,7),(31,24,7),(31,31,23),(23,16,29),(21,15,7)]
# Proposed shiny: pale moonstone body, cool spectral opal flashes; same index geometry.
shiny5=[normal5[0],(6,5,9),(13,12,17),(21,20,24),(28,27,30),(5,9,17),(10,14,26),(8,20,29),(13,28,31),(11,28,20),(26,12,24),(31,17,21),(30,25,11),(31,31,27),(23,19,30),(22,15,8)]
def expand(p):return [tuple((x<<3)|(x>>2) for x in c) for c in p]
def indexed(w,h,pal):
 im=Image.new('P',(w,h),0); im.putpalette([v for c in pal for v in c]+[0]*(768-3*len(pal)));im.info['transparency']=0;return im
N,S=expand(normal5),expand(shiny5)
class Art:
 def __init__(self,w=64,h=64,pal=N):self.im=indexed(w,h,pal);self.d=ImageDraw.Draw(self.im)
 def poly(self,pts,c,outline=None):self.d.polygon(pts,fill=c,outline=outline)
 def line(self,pts,c):self.d.line(pts,fill=c,width=1)
 def dot(self,x,y,c):self.d.point((x,y),c)
 def cluster(self,pts,c):self.d.polygon(pts,fill=c)
 def gem(self,pts,facets):
  self.poly(pts,5,1)
  for c,ps in facets:self.poly(ps,c)

def front(frame=0):
 a=Art();p=a.poly;l=a.line;d=a.dot;g=a.gem
 # Far lower leg and foot, behind near thigh.
 p([(33,38),(40,38),(44,45),(44,49),(48,54),(50,56),(50,60),(44,61),(40,60),(39,57),(35,52),(31,45)],2,1)
 p([(36,40),(40,42),(42,46),(40,48),(42,53),(46,55),(44,57),(41,55),(38,50),(35,46)],3)
 p([(43,56),(47,56),(49,58),(49,59),(46,59),(44,58)],3);l([(44,58),(44,60)],1);l([(47,58),(47,60)],1)
 # Near leg: broad upper limb, defined knee, staggered forward feet.
 p([(24,37),(34,37),(35,44),(28,50),(24,53),(22,57),(22,60),(19,62),(9,62),(8,60),(10,57),(14,55),(16,49),(18,43)],2,1)
 p([(24,39),(31,39),(30,44),(26,48),(21,50),(19,55),(15,57),(13,57),(17,49),(19,43)],3)
 p([(24,40),(28,40),(27,44),(22,48),(20,47)],4)
 p([(18,51),(21,50),(20,54),(17,57),(13,58),(12,57)],4)
 p([(10,58),(14,57),(17,58),(18,60),(16,61),(10,60)],3);p([(18,57),(21,58),(21,60),(19,61),(17,60)],3);l([(13,59),(13,61)],1);l([(17,59),(17,61)],1)
 # Tall organic torso and neck.
 p([(23,18),(29,17),(33,19),(39,21),(40,27),(37,32),(36,38),(33,42),(26,42),(22,38),(22,33),(18,28),(19,22)],2,1)
 p([(23,20),(29,19),(31,21),(26,27),(24,33),(26,37),(30,40),(26,40),(23,37),(23,32),(20,27),(21,23)],3)
 p([(27,22),(29,23),(26,27),(24,26),(22,24)],4)
 p([(33,25),(37,24),(37,29),(34,33),(33,36),(30,39),(30,35),(32,31)],3)
 l([(25,32),(27,33),(27,36),(29,38)],1);l([(31,29),(30,32)],1)
 # Far shoulder and arm, rising toward hand (right side).
 p([(36,21),(42,20),(45,23),(44,28),(41,32),(43,33),(48,27),(51,22),(54,23),(55,27),(52,34),(47,39),(43,40),(39,36),(36,31)],2,1)
 p([(41,24),(43,25),(41,30),(40,33),(43,35),(45,33),(49,28),(51,25),(52,28),(49,34),(45,37),(42,36),(39,32)],3)
 # Far forearm gemstone, angular facets
 g([(43,33),(47,27),(49,23),(52,25),(54,29),(50,35),(46,38)],[(6,[(44,33),(49,25),(50,29),(47,34)]),(7,[(50,30),(52,26),(53,29),(50,33)]),(8,[(48,29),(49,26),(50,28),(49,30)]),(10,[(46,33),(49,31),(49,34),(47,36)]),(11,[(47,32),(48,31),(49,32)]),(9,[(50,33),(51,31),(51,33)]),(12,[(48,32),(49,31),(49,32)])])
 # Raised open palm, angle changes subtly across frames.
 dy=frame
 p([(50,23-dy),(49,20-dy),(48,18-dy),(49,17-dy),(52,20-dy),(53,17-dy),(53,15-dy),(55,14-dy),(56,15-dy),(55,20-dy),(57,17-dy),(59,17-dy),(59,19-dy),(57,23-dy),(54,25-dy),(51,25-dy)],3,1)
 p([(52,21-dy),(54,19-dy),(54,16-dy),(55,16-dy),(54,21-dy),(56,22-dy),(57,20-dy),(57,22-dy),(54,24-dy),(52,23-dy)],4)
 l([(51,21-dy),(53,22-dy)],2)
 # Shoulder prism (far side)
 g([(34,20),(39,18),(44,20),(46,24),(43,29),(37,27),(34,25)],[(6,[(35,21),(39,19),(42,20),(38,23)]),(10,[(39,23),(43,21),(45,24),(42,25)]),(7,[(38,24),(42,25),(43,27),(38,26)]),(8,[(38,20),(40,19),(41,20)]),(11,[(42,22),(44,23),(43,24)]),(12,[(41,22),(42,22),(42,23)])])
 # Near biceps, forearm and clenched fist projecting toward lower left.
 p([(19,21),(23,23),(23,28),(21,32),(19,34),(20,38),(17,44),(11,46),(5,43),(4,38),(8,34),(10,30),(13,24)],2,1)
 p([(14,25),(17,25),(17,29),(14,33),(12,36),(8,37),(9,34),(12,30)],3)
 p([(15,26),(17,26),(16,29),(13,31)],4)
 g([(10,31),(15,29),(19,32),(19,36),(15,41),(8,41),(6,37)],[(6,[(7,36),(11,32),(13,31),(14,34),(10,37)]),(7,[(13,35),(17,32),(18,35),(15,38)]),(10,[(9,37),(12,35),(14,36),(11,39)]),(11,[(10,36),(12,35),(12,37)]),(12,[(11,35),(12,35),(12,36)]),(8,[(11,32),(13,31),(15,32),(13,33)]),(9,[(14,35),(16,34),(16,36)]),(14,[(12,33),(13,33),(12,34)])])
 p([(9,39),(11,38),(14,38),(15,39),(16,39),(18,41),(17,44),(14,46),(9,46),(5,44),(4,41),(6,39)],3,1)
 p([(6,40),(9,39),(11,40),(10,42),(7,42),(6,41)],4);p([(12,39),(14,39),(15,40),(14,42),(12,42)],4);p([(7,43),(9,42),(12,43),(12,45),(9,45),(7,44)],2)
 l([(10,40),(11,42),(14,43),(16,42)],1);l([(13,44),(14,45)],1)
 # Near shoulder plate placed above biceps.
 g([(13,22),(18,19),(23,20),(27,25),(23,29),(17,29),(12,25)],[(6,[(13,23),(18,20),(22,21),(18,24)]),(7,[(18,24),(24,22),(26,25),(23,27),(18,27)]),(10,[(15,23),(19,21),(20,23),(18,24)]),(11,[(16,23),(18,22),(19,22),(18,23)]),(12,[(17,22),(18,22)]),(8,[(20,21),(22,21),(23,22),(21,23)]),(9,[(20,24),(23,23),(24,24),(22,25)]),(14,[(14,23),(15,22),(16,22)])])
 # Chest opal diamond
 g([(28,22),(32,26),(29,32),(25,26)],[(6,[(28,23),(29,25),(27,26)]),(8,[(29,24),(31,26),(29,27)]),(10,[(27,26),(29,26),(28,29)]),(11,[(29,28),(30,27),(29,30)]),(12,[(28,26),(29,26)])])
 # Neck beneath head.
 p([(24,15),(31,14),(33,19),(32,23),(29,25),(24,22),(21,19)],2,1)
 p([(24,17),(28,16),(28,21),(25,22),(23,19)],3)
 # Three sweeping, jagged opalescent crest blades.
 g([(26,11),(32,7),(42,3),(49,3),(43,6),(38,11),(34,17),(29,16)],[(6,[(29,11),(36,7),(43,4),(47,4),(39,7),(34,11)]),(7,[(35,9),(41,6),(44,5),(40,8)]),(8,[(36,7),(40,5),(42,5),(39,6)]),(10,[(33,11),(35,9),(38,8),(37,10)]),(11,[(39,7),(41,6),(42,6)]),(12,[(40,6),(41,6)])])
 g([(28,11),(35,11),(42,10),(53,8),(47,12),(39,15),(34,19),(27,17)],[(5,[(30,12),(37,12),(44,10),(50,9),(46,11),(39,13),(34,15)]),(7,[(36,12),(44,11),(48,10),(44,12),(39,13)]),(8,[(40,11),(44,10),(46,10),(43,11)]),(10,[(35,13),(38,12),(38,14),(35,15)]),(11,[(36,13),(37,13)]),(9,[(44,11),(46,10),(46,11)])])
 g([(30,15),(37,17),(46,16),(42,19),(37,21),(33,23),(29,20)],[(6,[(32,16),(38,18),(43,17),(40,19),(36,19)]),(10,[(35,18),(38,18),(37,19)]),(8,[(39,18),(41,17),(42,17)])])
 # Face: looks lower left. Sculpt muzzle, big eye and crest root.
 p([(22,8),(26,7),(30,8),(34,11),(35,15),(33,19),(29,21),(23,21),(19,19),(15,18),(14,15),(17,13),(18,10)],2,1)
 p([(21,9),(26,8),(30,9),(31,11),(27,12),(25,14),(20,15),(17,15),(18,13),(19,11)],3)
 p([(20,10),(24,9),(26,9),(25,10),(22,11),(20,12)],4)
 p([(16,15),(20,14),(23,15),(26,17),(25,19),(21,19),(17,18),(15,17)],3)
 p([(17,15),(20,15),(21,16),(17,16)],4)
 # Eye outlined and pointed, reflective gold.
 p([(21,12),(26,11),(28,12),(27,15),(24,16),(21,14)],1)
 p([(22,13),(25,12),(27,13),(26,14),(24,15),(22,14)],12);d(24,13,1);d(23,13,13);d(25,14,15)
 l([(16,18),(19,18),(21,17)],1);d(15,15,1)
 # Secondary cheek and crest accent
 p([(28,15),(31,12),(33,13),(32,16),(29,19),(27,19)],3);l([(28,16),(30,15),(31,13)],4)
 # Small psychic halo, hand drawn clusters. Frame changes shape, not palette.
 if frame==0:
  l([(47,11),(49,9),(53,7),(58,7)],14);l([(58,7),(60,8),(60,10),(57,12),(54,13)],6);l([(51,13),(49,12),(50,11),(53,10),(56,10)],12);d(55,9,13);d(62,12,10);d(46,8,14)
 else:
  l([(46,10),(49,8),(53,6),(57,6)],14);l([(57,6),(60,7),(61,9),(58,11),(54,12)],6);l([(50,12),(48,11),(50,10),(53,9),(56,9)],12);d(55,8,13);d(61,13,10);d(46,7,14)
 return a.im

def back():
 a=Art();p=a.poly;l=a.line;d=a.dot;g=a.gem
 # Camera behind the left shoulder; cropped below waist at bottom edge.
 p([(17,63),(18,49),(17,34),(21,27),(33,23),(45,27),(50,37),(48,49),(47,63)],2,1)
 p([(22,34),(29,28),(36,29),(42,35),(39,42),(35,49),(33,63),(22,63),(25,48)],3)
 p([(26,32),(31,30),(36,31),(35,35),(29,38),(26,36)],4)
 p([(36,40),(41,33),(46,36),(44,48),(42,58),(43,63),(37,63),(35,52)],3)
 l([(34,35),(32,42),(31,53),(31,62)],1);l([(23,45),(27,47),(25,57)],1);l([(38,47),(41,43)],1)
 # Near shoulder arm wraps out toward camera, forearm continues beyond crop.
 p([(15,31),(22,33),(23,40),(20,49),(24,54),(23,63),(3,63),(3,55),(5,48),(7,39)],2,1)
 p([(11,38),(16,36),(18,39),(15,45),(12,51),(9,51),(9,46)],3);p([(10,40),(13,37),(15,39),(12,44)],4)
 g([(5,49),(12,44),(20,47),(23,55),(21,63),(3,63),(2,57)],[(6,[(4,54),(12,46),(16,47),(11,53),(7,57)]),(7,[(12,53),(19,48),(21,54),(17,60),(11,62)]),(10,[(6,55),(10,51),(13,52),(12,57),(8,58)]),(11,[(9,54),(11,52),(12,53),(11,55)]),(12,[(10,53),(11,53),(11,54)]),(8,[(12,47),(16,48),(14,50),(11,49)]),(9,[(15,53),(18,51),(19,53),(17,55)]),(14,[(5,54),(6,53),(7,53)])])
 # Far arm raised, small hand at upper right, entirely within canvas.
 p([(44,29),(50,28),(54,31),(56,36),(55,41),(58,42),(60,37),(60,30),(57,28),(55,27),(54,24),(55,23),(58,25),(58,21),(59,19),(61,20),(61,24),(63,22),(63,31),(62,40),(59,47),(53,47),(48,43),(46,37)],2,1)
 p([(54,33),(55,35),(54,40),(56,44),(59,42),(61,35),(61,30),(59,28),(56,26),(56,25),(59,26),(60,22),(61,25),(62,24),(62,29),(60,30),(60,36),(58,42),(56,43),(53,40)],3)
 g([(53,37),(57,33),(61,32),(62,36),(60,43),(55,45),(52,41)],[(6,[(54,38),(57,34),(59,34),(57,38),(55,41)]),(7,[(59,37),(61,34),(61,38),(59,42)]),(8,[(57,35),(59,34),(60,35)]),(10,[(55,40),(57,38),(59,39),(57,42)]),(11,[(57,39),(58,39)]),(12,[(57,39),(58,38)])])
 # Far shoulder armor.
 g([(38,28),(45,25),(51,27),(55,32),(51,38),(44,39),(38,35)],[(6,[(39,29),(45,26),(49,27),(47,30),(42,32)]),(7,[(45,33),(51,29),(54,32),(50,36),(45,37)]),(10,[(41,30),(45,28),(48,29),(45,32)]),(11,[(44,29),(46,29),(45,30)]),(12,[(45,29),(46,29)]),(8,[(48,27),(51,28),(50,29)]),(9,[(49,32),(51,31),(52,33)])])
 # Near shoulder prism, large enough to preserve identity.
 g([(6,31),(14,26),(23,28),(30,35),(26,41),(17,44),(7,40),(3,35)],[(6,[(5,33),(14,27),(21,29),(17,33),(10,35)]),(7,[(17,34),(24,30),(28,35),(24,39),(17,41)]),(10,[(10,33),(15,29),(19,30),(17,34),(13,36)]),(11,[(13,32),(16,30),(17,31),(16,33)]),(12,[(15,31),(16,30),(16,31)]),(8,[(19,29),(22,30),(24,31),(20,32)]),(9,[(20,35),(24,33),(25,35),(22,37)]),(14,[(7,33),(9,32),(10,32)])])
 # Head in rear view (no face), neck.
 p([(22,16),(30,12),(37,15),(41,22),(38,31),(34,35),(25,33),(20,27),(18,23)],2,1)
 p([(24,16),(30,14),(34,16),(34,21),(29,26),(25,31),(22,27),(21,22)],3)
 p([(25,17),(29,15),(31,16),(29,19),(25,22),(23,21)],4)
 l([(31,24),(36,22),(38,23),(36,28),(33,32)],3)
 # Iconic crest spreads leftward toward viewer, not a mirrored front face.
 g([(28,18),(26,12),(18,7),(7,4),(13,3),(24,5),(34,10),(36,15),(33,20)],[(6,[(10,4),(16,4),(24,6),(30,10),(27,12),(21,8)]),(7,[(22,7),(29,9),(33,12),(30,14)]),(10,[(15,5),(20,5),(22,7),(18,7)]),(11,[(17,5),(19,6)]),(12,[(18,5),(19,5)]),(8,[(23,7),(26,8),(27,9),(24,9)]),(9,[(27,10),(29,10),(30,11)])])
 g([(26,19),(20,15),(11,13),(2,9),(11,10),(21,10),(29,14),(34,19),(30,23)],[(6,[(5,10),(15,11),(21,11),(28,15),(26,17),(19,14)]),(7,[(22,13),(29,15),(31,18),(27,19)]),(10,[(13,11),(18,12),(21,13),(17,13)]),(8,[(21,12),(24,13),(25,14),(22,14)]),(11,[(16,12),(17,12)]),(9,[(25,15),(27,15),(28,16)])])
 g([(25,21),(18,20),(9,20),(15,16),(23,16),(30,19),(32,24),(29,28)],[(6,[(13,19),(19,17),(23,17),(27,20),(23,21)]),(10,[(17,18),(20,17),(22,18),(20,19)]),(8,[(23,18),(25,18),(27,20)]),(7,[(25,21),(30,22),(31,24),(28,26)])])
 # Psychic ring far above palm, unobtrusive.
 l([(49,15),(52,13),(57,12),(61,12)],14);l([(61,12),(63,14),(61,16),(57,17)],6);l([(53,17),(51,16),(54,15),(57,15)],12);d(58,14,13)
 return a.im

# Native shared icon palette #4; exact index ordering from Heart & Soul source.
iconpal=[tuple(map(int,line.split())) for line in (P/'icon_palettes/pal4.pal').read_text().splitlines()[3:19]]
def icon(frame):
 a=Art(32,32,iconpal);p=a.poly;l=a.line;d=a.dot
 y=frame
 def q(pts,c,o=None):p([(x,py-y) for x,py in pts],c,o)
 q([(13,18),(20,18),(23,23),(24,28),(21,30),(17,29),(15,25),(12,28),(8,30),(5,29),(7,25),(10,20)],14,15)
 q([(11,14),(16,12),(21,14),(23,19),(19,23),(13,23),(10,20)],14,15);q([(13,15),(15,14),(18,15),(16,19),(14,20)],1)
 q([(7,15),(11,14),(13,17),(12,21),(8,24),(4,23),(3,20)],14,15);q([(4,19),(7,17),(10,18),(9,21),(6,22)],6,15);q([(5,19),(7,18),(8,19)],8);q([(7,20),(9,19),(9,20)],12)
 q([(20,14),(25,13),(27,16),(25,20),(22,21),(20,18)],14,15);q([(23,15),(26,13),(27,14),(26,17),(24,18)],6,15);q([(24,15),(25,14),(26,15)],11);q([(24,16),(25,16)],7)
 q([(9,12),(13,10),(18,13),(16,17),(12,17),(8,15)],6,15);q([(11,12),(13,11),(15,12),(14,14)],8);q([(12,13),(14,12),(14,13)],12)
 q([(16,14),(18,16),(16,19),(14,17)],8,15);q([(16,15),(17,16),(16,17)],11)
 q([(13,8),(19,4),(26,2),(23,5),(20,9),(26,7),(25,9),(20,12),(23,12),(19,15),(14,13)],6,15)
 q([(17,7),(21,4),(24,3),(21,6),(19,7)],11);q([(20,7),(22,6),(23,5)],8);q([(20,10),(24,8),(25,8),(23,10)],12)
 q([(9,6),(13,5),(17,6),(20,9),(19,13),(16,15),(11,14),(7,12),(6,10)],14,15);q([(10,7),(13,6),(16,7),(15,9),(11,10),(8,10)],1);q([(10,9),(14,8),(15,9),(14,11),(11,11)],15);q([(11,9),(14,9),(13,10),(11,10)],10);d(12,9-y,15);d(7,11-y,15)
 q([(4,21),(7,21),(9,23),(8,25),(5,25),(3,23)],1,15)
 q([(25,11),(25,9),(27,8),(29,9),(28,12),(26,13)],1,15)
 l([(25,6-y),(27,5-y),(30,5-y)],8);d(29,6-y,10)
 return a.im

def putpal(im,pal):
 out=im.copy();out.putpalette([v for c in pal for v in c]+[0]*(768-3*len(pal)));out.info['transparency']=0;return out

def save(im,name):im.save(O/f'{name}.png',bits=4,transparency=0,optimize=False)
def sheet(ims,pal):
 im=indexed(ims[0].width,sum(x.height for x in ims),pal);y=0
 for x in ims:im.paste(x,(0,y));y+=x.height
 return im

def pack4(im):
 out=bytearray()
 for y in range(0,im.height,8):
  for x in range(0,im.width,8):
   for yy in range(y,y+8):
    for xx in range(x,x+8,2):out.append(im.getpixel((xx,yy)) | (im.getpixel((xx+1,yy))<<4))
 return bytes(out)
def unpack4(data,w,h):
 vals=bytearray(w*h);k=0
 for y in range(0,h,8):
  for x in range(0,w,8):
   for yy in range(y,y+8):
    for xx in range(x,x+8,2):b=data[k];k+=1;vals[yy*w+xx]=b&15;vals[yy*w+xx+1]=b>>4
 return bytes(vals)
def palfiles(name,pal5):
 rgb=expand(pal5);(O/f'{name}.pal').write_text('JASC-PAL\n0100\n16\n'+''.join(f'{r} {g} {b}\n' for r,g,b in rgb))
 (O/f'{name}.gbapal').write_bytes(b''.join(struct.pack('<H',r|(g<<5)|(b<<10)) for r,g,b in pal5))
F=[front(),front(1)];B=indexed(64,64,N);B.paste(back(),(-1,0));I=[icon(0),icon(1)]
assets={'front_1':F[0],'front_2':F[1],'front':sheet(F,N),'back':B,'icon_1':I[0],'icon_2':I[1],'icon':sheet(I,iconpal)}
for k,im in list(assets.items()):
 if not k.startswith('icon'):assets[k+'_shiny']=putpal(im,S)
for k,im in assets.items():
 save(im,k); raw=pack4(im);(O/f'{k}.4bpp').write_bytes(raw); assert unpack4(raw,*im.size)==im.tobytes()
palfiles('normal',normal5);palfiles('shiny',shiny5)
(O/'icon_shared_pal4.pal').write_bytes((P/'icon_palettes/pal4.pal').read_bytes())
(O/'icon_shared_pal4.gbapal').write_bytes(b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in iconpal))
# Validate encoded PNG bit depth, index 0, dimensions, palette entries and exact shiny identity.
checks=[]
for k,im in assets.items():
 path=O/f'{k}.png';data=path.read_bytes();assert data[24]==4 and data[25]==3
 with Image.open(path) as re:
  assert re.mode=='P' and re.info.get('transparency')==0 and len(re.getpalette())==48
  assert re.tobytes()==im.tobytes() and max(re.getdata())<=15
  if not k.startswith('icon'):assert re.getpalette()==[v for c in (S if k.endswith('_shiny') else N) for v in c]
  else:assert re.getpalette()==[v for c in iconpal for v in c]
  checks.append({'asset':k,'dimensions':list(im.size),'bit_depth':4,'visible_indices':len(set(im.getdata())-{0}),'raw_bytes':len(pack4(im)),'bbox':im.getbbox(),'raw_roundtrip':True})
for k in ('front','front_1','front_2','back'):assert assets[k].tobytes()==assets[k+'_shiny'].tobytes()
for pth in ['normal','shiny','icon_shared_pal4']:assert (O/f'{pth}.gbapal').stat().st_size==32
assert F[0].tobytes()!=F[1].tobytes() and I[0].tobytes()!=I[1].tobytes()
assert B.getbbox()[3]==64
(O/'validation.json').write_text(json.dumps({'status':'PASS','assets':checks,'battle_palette_entries':16,'transparency_index':0,'shiny_pixel_indices_identical':True,'palette_binary_bytes':32,'shared_icon_palette_index':4,'source_commit':'167aa6d537b109bb229c231ddce4616974c4da71','rom_integration':'not tested'},indent=2)+'\n')
# Render the original pixel art as nearest-neighbor inspection sheet, no resampling/quantizing of reference.
canvas=Image.new('RGB',(1180,790),'#e9e8e1');draw=ImageDraw.Draw(canvas)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20);sm=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15);bold=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
draw.text((24,15),'PEOPLE  /  PSYCHIC · FIGHTING',font=bold,fill='#24242b');draw.text((24,53),'Original hand-placed indexed pixel art  •  64 × 64 battle sprites  •  4bpp',font=sm,fill='#56565d')
def panel(im,x,y,label,scale=4):
 draw.rectangle((x,y,x+im.width*scale-1,y+im.height*scale-1),fill='#f8f6ed',outline='#b5b3aa')
 rgba=im.convert('RGBA');canvas.paste(rgba.resize((im.width*scale,im.height*scale),Image.Resampling.NEAREST),(x,y),rgba.resize((im.width*scale,im.height*scale),Image.Resampling.NEAREST));draw.text((x,y+im.height*scale+5),label,font=font,fill='#24242b')
for j,(k,label) in enumerate([('front_1','Front 1'),('front_2','Front 2'),('back','Back (cropped)'),('front_1_shiny','Shiny proposal')]):panel(assets[k],24+j*285,91,label)
for j,(k,label) in enumerate([('back_shiny','Shiny back'),('icon_1','Icon 1'),('icon_2','Icon 2')]):panel(assets[k],24+j*285,401,label,4 if j==0 else 6)
# Native scale examples and both palette rows.
for j,k in enumerate(['front_1','back','front_1_shiny','icon_1']):
 im=assets[k].convert('RGBA');canvas.paste(im,(880+j%2*86,405+j//2*80),im)
draw.text((880,568),'Native size',font=sm,fill='#56565d')
for j,(pal,name) in enumerate([(N,'Normal'),(S,'Shiny (provisional)')]):
 draw.text((335,637+j*51),name,font=sm,fill='#24242b')
 for i,c in enumerate(pal):
  x=335+i*32;y=657+j*51;draw.rectangle((x,y,x+29,y+23),fill=c,outline='#9f9d95');
  if i==0:draw.line((x,y,x+29,y+23),fill='#555555',width=2)
draw.text((24,752),'Palette index 0 transparent  •  shared battle indices  •  iconPalIndex = 4  •  GBA BGR555',font=sm,fill='#56565d')
canvas.save(O/'People_GBA_Preview.png')
print(json.dumps(checks,indent=2))
