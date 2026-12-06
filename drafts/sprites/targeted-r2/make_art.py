"""Produce one bounded, indexed R2 art alternative from the R1 inputs."""
from PIL import Image, ImageDraw
from pathlib import Path
root = Path(__file__).resolve().parent
r1 = root.parent/'targeted-r1'
# Yulgard: replace the side-on head/neck plane with a broad rear-quarter nape.
a = Image.open(r1/'yulgard/back.png'); assert a.mode == 'P' and a.size == (64,64)
b = a.copy(); d = ImageDraw.Draw(b)
# Clear the forward-facing head protrusion, not the plume or raised arm.
d.polygon([(29,11),(43,11),(49,20),(49,30),(43,37),(28,33),(24,24)], fill=0)
# An offset, broad posterior head/neck with dark silhouette and curved mask rim.
d.polygon([(28,13),(35,10),(42,13),(46,19),(45,27),(40,34),(31,34),(26,29),(25,21)], fill=1)
d.polygon([(29,15),(35,12),(41,15),(43,20),(41,27),(37,31),(31,30),(28,25),(27,20)], fill=3)
d.polygon([(34,13),(40,15),(43,20),(42,26),(39,29),(37,23)], fill=4)
d.line([(27,26),(30,31),(35,33),(40,31),(44,27)],fill=7,width=2)
d.line([(30,31),(34,34),(39,34),(43,30)],fill=6,width=2)
# Rear shoulder bridge, visible behind both coloured pauldrons.
d.polygon([(25,29),(30,34),(36,36),(42,32),(46,34),(43,41),(28,41),(23,36)],fill=1)
d.polygon([(28,33),(34,37),(40,34),(43,36),(40,40),(30,39)],fill=3)
d.line([(31,35),(35,38),(40,36)],fill=4,width=1)
# Re-seat the near pauldron over the new shoulder, preserving original colors.
d.polygon([(13,30),(17,27),(24,29),(30,34),(26,39),(17,38),(12,35)],fill=1)
d.polygon([(15,31),(19,29),(25,31),(28,34),(25,37),(17,36)],fill=9)
d.line([(16,32),(20,30),(24,31)],fill=13,width=1)
# Preserve palette and transparency of original indexed image.
assert b.getpalette()==a.getpalette(); b.save(root/'yulgard/back.png')
# Lifegiver: rebuild only top open-fan contour and gold fold ribs; lower body and folded frame unchanged.
a = Image.open(r1/'lifegiver/anim_front.png'); assert a.mode=='P' and a.size==(64,128)
b=a.copy(); d=ImageDraw.Draw(b)
# A scalloped solar fan, still near-white and bounded by the existing 64 px cell.
# Keep central head/body unedited from y>=25.
for x,y in [(15,9),(17,6),(19,5),(24,3),(27,5),(31,7),(36,3),(40,5),(44,8),(47,12)]:
 if a.getpixel((x,y))==0: d.point((x,y),fill=5)
# Give the left and right lobes a distinct fold notch and narrower dark crease.
d.line([(20,8),(24,12),(28,18)],fill=5,width=1)
d.line([(39,7),(36,12),(34,18)],fill=5,width=1)
d.line([(15,13),(20,16),(26,22)],fill=6,width=1)
d.line([(45,14),(41,18),(38,22)],fill=6,width=1)
# Restore white glare alongside ribs; retain sparse existing pink, mint, lilac accents.
for x0,y0,x1,y1 in [(18,10,22,13),(39,9,43,12),(13,16,17,19),(43,18,47,21)]:
 for y in range(y0,y1):
  for x in range(x0,x1):
   if b.getpixel((x,y)) in (5,6): b.putpixel((x,y),7)
assert list(b.getdata())[64*64:]==list(a.getdata())[64*64:]
assert b.getpalette()==a.getpalette(); b.save(root/'lifegiver/anim_front.png')
print('Yulgard changed pixels',sum(x!=y for x,y in zip(Image.open(r1/'yulgard/back.png').getdata(),Image.open(root/'yulgard/back.png').getdata())))
print('Lifegiver changed pixels',sum(x!=y for x,y in zip(a.getdata(),b.getdata())))
