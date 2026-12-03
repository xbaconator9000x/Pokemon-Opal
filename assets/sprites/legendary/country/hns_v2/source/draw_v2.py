from PIL import Image, ImageDraw, ImageCms
from pathlib import Path
import numpy as np
import struct, sys
import v1_geometry as v1
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'graphics/pokemon/yartamuti';OUT.mkdir(parents=True,exist_ok=True)
# V2 battle palette: saturated sandstone and restrained opal. Keep the same
# slot roles as V1 so the shiny colours can carry through consistently.
NORMAL=[(152,208,160),(56,16,24),(96,24,32),(144,32,32),(184,40,32),(216,56,40),(240,104,40),(248,152,64),(248,200,112),(184,120,72),(248,224,168),(48,104,112),(112,208,184),(208,248,224),(240,160,144),(120,32,32)]
SHINY=v1.SHINY
OW_NORMAL=v1.NORMAL
OW_SHINY=v1.SHINY
PAL0=v1.PAL0
def indexed(size):
 return Image.new('P',size,0)
def lab(x):
 a=Image.fromarray(x.astype(np.uint8),'RGB')
 return np.array(ImageCms.profileToProfile(a,ImageCms.createProfile('sRGB'),ImageCms.createProfile('LAB'),outputMode='LAB')).astype(np.float32)
def quantize_pixels(rgb,pal):
 # No dithering. Assign high-resolution study samples to explicit BGR555
 # palette roles in perceptual colour space prior to area-voted rasterisation.
 lab_src=lab(rgb);lab_pal=lab(np.array([pal[1:]],dtype=np.uint8)).reshape(15,3)
 # PIL LAB has signed a/b components stored as offset unsigned; ordinary distance.
 return np.argmin(((lab_src[:,:,None,:]-lab_pal[None,None,:,:])**2).sum(axis=-1),axis=-1).astype(np.uint8)+1
def study_sprite(rect,sz,loc):
 src=Image.open(ROOT/'source/pixel_art_study.png').convert('RGB').crop(rect)
 rgb=np.asarray(src);r,g,b=rgb.astype(np.int16).transpose(2,0,1)
 mask=~((r>150)&(b>135)&(g<100)&(b>g+75))
 # Supervise the silhouette instead of trusting AI's virtual pixel grid. Area
 # votes determine each native opaque/transparent and material assignment.
 mapped=quantize_pixels(rgb,NORMAL)
 ch=[]
 for k in range(1,16):
  field=Image.fromarray(((mapped==k)&mask).astype(np.uint8)*255)
  ch.append(np.asarray(field.resize(sz,Image.Resampling.BOX),dtype=np.uint8))
 weights=np.stack(ch,axis=-1).astype(np.float32)
 cov=np.asarray(Image.fromarray(mask.astype(np.uint8)*255).resize(sz,Image.Resampling.BOX),dtype=np.float32)
 a=(weights.argmax(axis=-1)+1).astype(np.uint8)
 a[cov<120]=0
 dst=indexed((64,64));dst.paste(Image.fromarray(a).convert('P'),loc)
 return dst
def touchups(im,which):
 # Hand-authored native corrections after area-voted conversion. Keep eye
 # glints, squared paired incisors and individually separated toes readable.
 # Palette indices are shared between the normal and shiny art.
 def pt(k,xy):im.putpixel(xy,k)
 def points(k,*xy):
  for q in xy:pt(k,q)
 if which==0:
  points(11,(12,38),(15,37))
  points(12,(13,37),(13,38),(14,38),(14,39))
  points(13,(14,37),(5,38))
  points(14,(15,38))
  points(10,(4,48),(4,49),(5,49),(7,48),(7,49))
  points(9,(8,49))
  points(2,(6,48),(6,49))
  # Toes are small broad ivory slabs; dark divisions and golden underside.
  points(10,(7,58),(8,58),(10,58),(11,58),(26,58),(26,59),
         (28,59),(29,59),(32,59),(50,58),(51,58),(53,58),(54,58))
  points(9,(7,59),(10,59),(25,60),(28,60),(31,60),(50,59),(54,59))
  points(2,(9,58),(9,59),(27,59),(27,60),(30,59),(30,60),(52,58),(52,59),(55,58),(55,59))
  points(13,(51,34),(49,36));points(14,(50,35))
 elif which==1:
  points(11,(12,39),(15,38))
  points(12,(13,38),(13,39),(14,40),(15,39))
  points(13,(14,39),(5,39))
  points(14,(15,40))
  points(10,(4,50),(5,50),(6,50),(7,50))
  points(2,(6,50));points(9,(7,51));points(10,(7,50))
  points(10,(2,59),(3,59),(5,59),(6,59),(8,59),
         (24,57),(24,58),(27,58),(28,58),(30,58),
         (50,57),(51,57),(53,57),(54,57),(56,57))
  points(9,(2,60),(5,60),(8,60),(23,59),(27,59),(30,59),(50,58),(53,58),(56,58))
  points(2,(4,59),(4,60),(7,59),(7,60),(25,58),(25,59),(29,58),(29,59),(52,57),(52,58),(55,57),(55,58))
  points(13,(51,34),(50,36));points(14,(50,35))
 else:
  points(12,(55,18),(56,19),(57,20));points(13,(56,18));points(14,(57,19))
  points(10,(60,26),(59,27));points(9,(60,27))
  points(13,(33,42),(36,45));points(14,(35,44))
 # Any edge-adjacent single pixels from rasterisation that are neither part
 # of eye/seam nor outline are removed only when fully isolated on four sides.
 a=np.array(im);out=a.copy()
 for y in range(1,63):
  for x in range(1,63):
   k=int(a[y,x]);adj=[int(a[y-1,x]),int(a[y+1,x]),int(a[y,x-1]),int(a[y,x+1])]
   if k in (3,4,5,6,7,15) and len(set(adj))==1 and adj[0] in (3,4,5,6,7,15):out[y,x]=adj[0]
 return Image.fromarray(out).convert('P')
def front_frames():
 a=study_sprite((22,80,608,545),(61,48),(1,14))
 b=study_sprite((653,80,1235,553),(61,49),(1,13))
 return [touchups(a,0),touchups(b,1)]
def back():
 return touchups(study_sprite((10,684,608,1213),(62,55),(1,9)),2)
class BigCanvas:
 # Geometric redraw of the accepted V1 follower construction, at the new
 # native 64px grid. Each contour is rasterised directly at the expanded
 # coordinate positions (not a 2x nearest-neighbour bitmap enlargement).
 # Outline width stays one pixel. Art is centred and grounded at y=62.
 def __init__(self,size):
  assert size==32
  self.im=indexed((64,64));self.d=ImageDraw.Draw(self.im)
 def pos(self,x,y):
  return (round((x-15.5)*1.5+31.5),round((y-29)*1.5+62))
 def p(self,c,*pts,edge=None):
  self.d.polygon([self.pos(*p) for p in pts],fill=c,outline=edge)
 def l(self,c,*pts,w=1):
  self.d.line([self.pos(*p) for p in pts],fill=c,width=w)
 def dot(self,c,x,y):
  self.d.point(self.pos(x,y),fill=c)
 def r(self,c,x,y,x2,y2):
  self.d.rectangle((self.pos(x,y),self.pos(x2,y2)),fill=c)
def follower_frames():
 old=v1.Canvas;v1.Canvas=BigCanvas
 try: ow=[v1.south(0),v1.south(1),v1.north(0),v1.north(1),v1.west(0),v1.west(1)]
 finally:v1.Canvas=old
 # Redraw the larger eyes as coherent little opal clusters, not disconnected
 # scaled single-pixel flecks. Identical eyes across each gait pair.
 for i,im in enumerate(ow):
  if i<2:
   pts={12:[(25,50),(25,51),(26,51),(39,50),(40,51),(39,51)],
        13:[(26,50),(38,50),(38,51)],14:[(25,52),(40,52)]}
  elif i<4:
   pts={12:[(44,48),(45,48)],13:[(45,47),(46,47)],14:[(43,48)]}
  else:
   pts={11:[(21,42),(21,43)],12:[(22,42),(22,43),(23,43)],
        13:[(23,42)],14:[(22,44)],8:[(24,42)]}
  for k,ps in pts.items():
   for xy in ps:im.putpixel(xy,k)
 return ow
def save(im,name,pal,bit=4):
 im=im.copy();im.putpalette([x for rgb in pal for x in rgb]);im.save(OUT/name,bits=bit,transparency=0)
def palette(name,colors):
 (OUT/(name+'.pal')).write_text('JASC-PAL\n0100\n16\n'+''.join(' '.join(map(str,c))+'\n' for c in colors))
 (OUT/(name+'.gbapal')).write_bytes(b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in colors))
def pack(name,images):
 data=bytearray()
 for im in images:
  for y in range(0,im.height,8):
   for x in range(0,im.width,8):
    for yy in range(y,y+8):
     for xx in range(x,x+8,2):data.append(im.getpixel((xx,yy))|(im.getpixel((xx+1,yy))<<4))
 (OUT/name).write_bytes(data)
def stack(images,horizontal=False):
 w,h=images[0].size
 im=indexed((w*len(images),h) if horizontal else (w,h*len(images)))
 for i,a in enumerate(images):im.paste(a,(w*i,0) if horizontal else (0,h*i))
 return im
def make():
 fs=front_frames();b=back();ow=follower_frames()
 # Retain approved direction of the existing shared icon and footprint.
 icons=[v1.icon(0),v1.icon(1)]
 for colors,suf in [(NORMAL,''),(SHINY,'_shiny')]:
  for name,im in [('front',fs[0]),('front_2',fs[1]),('anim_front',stack(fs)),('back',b)]:
   save(im,name+suf+'.png',colors)
 for colors,suf in [(OW_NORMAL,''),(OW_SHINY,'_shiny')]:
  save(stack(ow,True),'overworld'+suf+'.png',colors)
  for name,im in zip(['south_0','south_1','north_0','north_1','west_0','west_1'],ow):
   (OUT/'frames').mkdir(exist_ok=True)
   save(im,'frames/'+name+suf+'.png',colors)
 for i,im in enumerate(icons):save(im,'icon_'+str(i)+'.png',PAL0)
 save(stack(icons),'icon.png',PAL0)
 for name,colors in [('normal',NORMAL),('shiny',SHINY),('overworld_normal',OW_NORMAL),('overworld_shiny',OW_SHINY),('icon_palette_0',PAL0)]:palette(name,colors)
 for name,ims in [('front.4bpp',[fs[0]]),('front_2.4bpp',[fs[1]]),('anim_front.4bpp',fs),('back.4bpp',[b]),('overworld.4bpp',ow),('icon.4bpp',icons)]:pack(name,ims)
 # regenerate same footprint geometry
 foot=indexed((16,16));d=ImageDraw.Draw(foot)
 d.polygon([(3,8),(5,6),(10,6),(12,8),(13,11),(11,13),(5,13),(3,11)],fill=1)
 d.rounded_rectangle((2,4,5,6),radius=1,fill=1);d.rounded_rectangle((6,2,9,5),radius=1,fill=1);d.rounded_rectangle((10,4,13,6),radius=1,fill=1)
 save(foot,'footprint.png',[(255,255,255),(0,0,0)],1)
 raw=bytearray()
 for y in (0,8):
  for x in (0,8):
   for yy in range(y,y+8):raw.append(sum(foot.getpixel((x+i,yy))<<i for i in range(8)))
 (OUT/'footprint.1bpp').write_bytes(raw)
if __name__=='__main__':make()
