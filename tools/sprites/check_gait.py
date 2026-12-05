"""Check side gait for a grounded, standard six-cell bird. Run after validate.py."""
import argparse
import re
from pathlib import Path

from PIL import Image


def contact(frame):
    bottom = frame.getbbox()[3] - 1
    return bottom, [x for x in range(frame.width) if frame.getpixel((x, bottom))]


def inspect(form, engine, bird):
    follower = Image.open(form / "follower.png")
    reference = Image.open(engine / f"graphics/object_events/pics/pokemon/{bird}.png")
    anims = (engine / "src/data/object_events/object_event_anims.h").read_text()
    body = anims.split("sAnim_GoWest2F[] =", 1)[1].split("};", 1)[0]
    sequence = re.findall(r"ANIMCMD_FRAME\((\d+),\s*(\d+)\)", body)
    if sequence != [("4","6"), ("5","6"), ("5","6"), ("4","6")]:
        raise ValueError("review the source walking cadence before using this comparison")
    points = []
    for index in (4,5):
        box = (index*32, 0, (index+1)*32, 32)
        frame = follower.crop(box)
        y, toes = contact(frame)
        target_y, ref_toes = contact(reference.crop(box))
        if y != target_y:
            raise ValueError(f"pose {index}: contact row {y}, reference {target_y}")
        for x in toes:
            if not any(frame.getpixel((adj, y-1)) for adj in range(max(0,x-1),min(32,x+2))):
                raise ValueError(f"pose {index}: unsupported contact pixel at ({x},{y})")
        points.append(toes)
        print(f"pose {index}: row {y}, foot columns {toes}, {bird} {ref_toes}")
    if points[0] == points[1]:
        raise ValueError("identical ground contact; inspect the grounded walk")
    print("Review the upper body, weight transfer and idle transitions at 1x.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("engine",type=Path)
    parser.add_argument("form",type=Path)
    parser.add_argument("--bird",choices=("pidgey","spearow","taillow"),default="spearow")
    args = parser.parse_args()
    inspect(args.form,args.engine,args.bird)
