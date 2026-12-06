"""Original compact Lifegiver side pose on blank indexed canvas, stock pose scale only."""
from PIL import Image,ImageDraw
from pathlib import Path
R=Path(__file__).resolve().parent.parent
pal=Image.open(R.parent/'targeted-r5/lifegiver/overworld.png').getpalette()
im=Image.new('P',(32,32),0);im.putpalette(pal);d=ImageDraw.Draw(im)
# Rear legs sit behind a single low belly, attached at the shoulder and hip.
d.polygon([(14,22),(17,23),(17,27),(16,29),(13,29),(14,26)],fill=1)
d.polygon([(15,23),(16,24),(16,27),(15,28)],fill=4)
d.polygon([(19,22),(22,22),(22,28),(20,29),(18,29),(19,26)],fill=1)
d.polygon([(20,23),(21,23),(21,27),(20,28)],fill=4)
# A tapered tail grows from hip and curls up to a terminal opal.
d.polygon([(12,19),(9,17),(7,16),(6,14),(7,12),(9,14),(10,16),(14,18)],fill=1)
d.polygon([(12,19),(9,18),(7,16),(7,14),(8,15),(10,17),(13,18)],fill=4)
d.polygon([(4,10),(6,10),(8,12),(8,14),(6,16),(4,15),(3,13)],fill=1)
d.polygon([(4,11),(6,11),(7,13),(6,15),(4,14)],fill=12)
d.point((5,11),fill=7);d.point((6,12),fill=13);d.point((4,14),fill=14)
# Horizontal back, deep connected belly and chest, 14px body run.
d.polygon([(10,17),(14,15),(20,16),(23,18),(24,23),(21,25),(13,25),(9,22),(8,19)],fill=1)
d.polygon([(10,18),(14,16),(20,17),(23,19),(22,23),(20,24),(13,24),(10,22),(9,20)],fill=4)
d.polygon([(11,18),(15,17),(21,18),(21,20),(15,21),(10,20)],fill=5)
d.line([(11,23),(17,24),(21,23)],fill=6,width=1)
# Folded neck frill attached to shoulder, not a separate circular fan.
d.polygon([(19,14),(22,12),(24,15),(24,19),(22,23),(20,22),(18,18)],fill=1)
d.polygon([(20,15),(22,13),(23,16),(23,20),(21,22),(19,18)],fill=5)
d.line([(20,15),(21,18),(22,21)],fill=7,width=1)
# Forward low head and short snout.
d.polygon([(22,15),(25,14),(28,16),(29,19),(27,21),(24,21),(22,19)],fill=1)
d.polygon([(23,16),(25,15),(27,16),(28,18),(27,20),(24,20),(23,18)],fill=4)
d.line([(24,19),(27,19)],fill=6,width=1)
d.point((26,17),fill=1);d.point((27,17),fill=7)
# Near hip and shoulder feet emerge from the same continuous body silhouette.
d.polygon([(12,23),(15,23),(15,26),(13,29),(10,29),(10,28),(12,27)],fill=1)
d.polygon([(13,24),(14,24),(14,26),(12,28),(11,28)],fill=4)
d.polygon([(20,22),(23,22),(24,26),(24,28),(22,29),(19,29),(19,28),(21,27)],fill=1)
d.polygon([(21,23),(22,23),(23,26),(23,28),(21,28),(20,28),(22,26)],fill=4)
d.line([(10,29),(13,29)],fill=1);d.line([(20,29),(24,29)],fill=1)
im.save(R/'lifegiver/side_pose.png')
