"""Draw an isolated indexed R3 Yulgard back and luminous Lifegiver fan."""
from pathlib import Path
from PIL import Image, ImageDraw
from collections import Counter
root=Path(__file__).resolve().parent
r1=root.parent/'targeted-r1'
# New Yulgard back built from transparency, using the source palette only.
ref=Image.open(r1/'yulgard/back.png');assert ref.mode=='P' and ref.size==(64,64)
a=Image.new('P',(64,64),0);a.putpalette(ref.getpalette());d=ImageDraw.Draw(a)
# Rear legs and broad torso; legs intentionally meet foreground crop.
d.polygon([(22,38),(41,39),(45,49),(46,63),(35,63),(33,54),(30,54),(28,63),(13,63),(16,52)],fill=1)
d.polygon([(20,43),(28,42),(31,52),(25,62),(17,62),(18,53)],fill=3)
d.polygon([(34,42),(40,42),(44,52),(44,63),(36,63),(33,54)],fill=3)
d.polygon([(20,37),(26,31),(39,31),(45,37),(41,49),(36,53),(31,48),(27,52),(19,48),(17,42)],fill=1)
d.polygon([(23,36),(29,34),(37,34),(42,38),(39,46),(34,49),(31,45),(27,49),(21,44)],fill=3)
d.polygon([(24,36),(31,38),(32,43),(28,46),(22,42)],fill=4)
d.polygon([(35,38),(40,36),(41,42),(36,46),(33,43)],fill=4)
# Left lowered arm and fist.
d.polygon([(18,32),(22,37),(17,43),(14,50),(9,53),(5,49),(7,43),(11,36)],fill=1)
d.polygon([(11,40),(17,37),(18,41),(14,48),(10,49),(8,46)],fill=3)
d.polygon([(5,48),(10,47),(13,51),(12,57),(8,59),(4,55)],fill=1)
d.polygon([(6,50),(10,50),(11,55),(8,57),(5,54)],fill=4)
# Right raised arm and five-pronged open hand.
d.polygon([(42,35),(47,32),(51,27),(54,20),(58,20),(58,27),(54,35),(51,41),(44,43),(40,39)],fill=1)
d.polygon([(44,36),(48,34),(52,27),(55,25),(56,29),(52,37),(46,40)],fill=3)
d.polygon([(53,20),(51,15),(53,12),(55,13),(56,19),(57,12),(59,11),(60,14),(59,22),(61,17),(63,18),(63,23),(59,29),(54,29),(50,25)],fill=1)
d.polygon([(54,17),(55,22),(58,22),(59,18),(58,25),(54,27),(52,24)],fill=4)
# Rear shoulders and separate pauldrons; not a front-facing chest.
d.polygon([(16,30),(24,27),(30,31),(28,40),(19,41),(11,37)],fill=1)
d.polygon([(14,33),(22,29),(27,33),(26,38),(19,39),(13,36)],fill=9)
d.line([(14,34),(20,31),(25,33)],fill=13,width=2)
d.point((18,34),fill=11)
d.polygon([(37,29),(44,27),(50,32),(48,40),(39,41),(35,35)],fill=1)
d.polygon([(39,31),(44,29),(48,33),(47,38),(40,39),(37,35)],fill=9)
d.line([(40,31),(46,32),(47,36)],fill=13,width=2)
# Masked rear head: compact solid nape, no eye or oval void.
d.polygon([(24,15),(29,11),(36,11),(42,16),(44,23),(41,31),(36,35),(29,34),(23,29),(21,22)],fill=1)
d.polygon([(26,17),(30,13),(36,14),(40,18),(42,23),(39,29),(35,32),(29,31),(24,27),(23,21)],fill=3)
d.polygon([(28,16),(32,14),(37,16),(39,20),(37,27),(34,31),(30,29),(26,25)],fill=4)
d.line([(24,25),(28,30),(34,33),(39,29)],fill=6,width=2)
d.line([(27,28),(32,32),(37,30)],fill=7,width=1)
# Three swept crown spikes emerge from the rear crown, not an eye or face.
for poly,light,magenta in [
 ([(25,16),(20,12),(13,8),(5,7),(11,4),(21,5),(30,11)],[(13,7),(19,7),(25,12)],[(8,6),(13,5),(18,6)]),
 ([(25,19),(20,17),(11,15),(5,17),(10,12),(18,12),(30,17)],[(10,15),(19,14),(25,18)],[(9,14),(14,13)]),
 ([(24,23),(18,22),(11,24),(7,27),(10,21),(17,19),(27,21)],[(11,23),(17,21),(22,23)],[(10,22),(13,21)])]:
 d.polygon(poly,fill=1);d.line(light,fill=13,width=2);d.line(magenta,fill=9,width=1)
# Centerline back plate guides posterior perspective.
d.line([(32,34),(31,40),(32,47),(33,52)],fill=2,width=2)
assert 0 not in [a.getpixel((32,25)),a.getpixel((34,39))]
a.save(root/'yulgard/back.png')
# Lifegiver: replace upper membrane with one luminous cool surface.
ref=Image.open(r1/'lifegiver/anim_front.png');assert ref.mode=='P' and ref.size==(64,128)
a=ref.copy();p=list(a.getpalette())
opal={12:(208,240,248),13:(224,216,248),14:(248,216,232)}
for i,rgb in opal.items():p[3*i:3*i+3]=rgb
a.putpalette(p)
d=ImageDraw.Draw(a)
# Clear previous opened fan only; the tail/body from y>=34 and folded frame remain original.
d.rectangle((3,1,53,33),fill=0)
# Scalloped six-lobe dark outline, then a near-white contiguous field.
outline=[(5,22),(6,15),(11,10),(15,7),(20,4),(25,3),(30,8),(35,3),(40,4),(45,8),(49,14),(52,20),(50,27),(45,31),(40,33),(35,31),(30,33),(24,30),(18,32),(12,30),(7,27)]
inner=[(7,21),(9,15),(14,11),(18,8),(24,6),(30,12),(35,6),(40,7),(44,11),(48,17),(49,22),(47,27),(42,29),(37,29),(31,30),(25,27),(19,29),(13,27),(9,25)]
d.polygon(outline,fill=7);d.line(outline+[outline[0]],fill=12,width=1)
# Connected gradients run along folds and edges, never round spots or yellow bands.
d.polygon([(8,17),(14,11),(18,9),(23,8),(21,12),(17,14),(12,20),(9,23)],fill=12)
d.polygon([(18,8),(24,6),(29,11),(28,15),(24,12),(20,12)],fill=13)
d.polygon([(36,7),(40,7),(44,11),(48,17),(49,21),(45,19),(43,15),(39,12)],fill=14)
d.polygon([(9,23),(13,26),(20,28),(25,27),(23,25),(17,24),(12,21)],fill=13)
d.polygon([(38,27),(44,28),(48,24),(49,21),(45,21),(42,24)],fill=12)
# Continuous pale fold lines connect the rim to the white center.
d.line([(15,8),(19,13),(23,19)],fill=13,width=1)
d.line([(24,5),(27,11),(29,17)],fill=12,width=1)
d.line([(36,5),(35,11),(34,18)],fill=13,width=1)
d.line([(45,10),(42,16),(38,23)],fill=14,width=1)
# Luminous white pathways between cool fold zones.
d.line([(30,11),(28,16),(25,22),(20,26)],fill=7,width=2)
d.line([(35,8),(36,15),(42,23),(46,27)],fill=7,width=2)
# Restore original character anatomy over the fan: head, muzzle, neck, body.
body=[(20,13),(26,13),(30,16),(34,14),(39,16),(42,22),(40,27),(36,32),(31,35),(26,33),(23,29),(18,26),(16,20)]
mask=Image.new('1',(64,64));ImageDraw.Draw(mask).polygon(body,fill=1)
for y in range(34):
 for x in range(64):
  if mask.getpixel((x,y)) and ref.getpixel((x,y))!=0:a.putpixel((x,y),ref.getpixel((x,y)))
# Keep most membrane white, with connected cool colour at folds and near the rim.
for y in range(11,26):
 for x in range(14,45):
  if not mask.getpixel((x,y)) and a.getpixel((x,y)) in (12,13,14):a.putpixel((x,y),7)
# Preserve folded frame and below the fan pixel-for-pixel.
assert [a.getpixel((x,y)) for y in range(34,128) for x in range(64)]==[ref.getpixel((x,y)) for y in range(34,128) for x in range(64)]
# No warm indexed colour in the newly drawn membrane outside body.
for y in range(1,34):
 for x in range(3,54):
  if not mask.getpixel((x,y)) and a.getpixel((x,y))!=0:assert a.getpixel((x,y)) in (7,12,13,14)
a.save(root/'lifegiver/anim_front.png')
a.crop((0,0,64,64)).save(root/'lifegiver/front.png')
assert all(a.getpixel((x,y)) not in (12,13,14) for y in range(64,128) for x in range(64))
for fn in ('normal','shiny'):
 src=(r1/'lifegiver'/f'{fn}.pal').read_text().splitlines();assert src[:3]==['JASC-PAL','0100','16']
 for i,rgb in opal.items():src[3+i]=' '.join(map(str,rgb))
 (root/'lifegiver'/f'{fn}.pal').write_bytes(('\r\n'.join(src)+'\r\n').encode())
print('Yulgard populated',sum(v!=0 for v in Image.open(root/'yulgard/back.png').getdata()))
print('Lifegiver membrane counts',Counter(a.crop((0,0,64,34)).getdata()))
