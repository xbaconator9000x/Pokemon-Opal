"""Validate one standard six-frame form. Usage: validate.py HNS FORM_DIR"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

PIN = "751823abaf677020bcd72c45fe3e7cb2b8a576e4"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def palette(path):
    lines = path.read_text().splitlines()
    require(lines[:3] == ["JASC-PAL", "0100", "16"] and len(lines) == 19, str(path))
    return bytes(int(c) for line in lines[3:] for c in line.split())


def validate(hns, root):
    sha = subprocess.check_output(["git", "-C", hns, "rev-parse", "HEAD"], text=True).strip()
    require(sha == PIN, "wrong upstream revision")
    gfx = hns / "tools/gbagfx/gbagfx"
    normal = palette(root / "normal.pal")
    shiny = palette(root / "shiny.pal")
    slot = int((root / "icon-slot.txt").read_text())
    require(slot in range(3), "invalid shared icon palette")
    icon = palette(hns / f"graphics/pokemon/icon_palettes/icon_palette_{slot}.pal")
    with tempfile.TemporaryDirectory() as temp:
        for name, size, colors in [
            ("front", (64, 64), normal), ("anim_front", (64, 128), normal),
            ("back", (64, 64), normal), ("icon", (32, 64), icon),
            ("follower", (192, 32), normal),
        ]:
            path = root / (name + ".png")
            im = Image.open(path)
            require(im.mode == "P" and im.size == size and path.read_bytes()[24] == 4,
                    f"{name}: indexed 4bpp geometry")
            require(im.info.get("transparency") == 0 and bytes(im.getpalette()) == colors,
                    f"{name}: transparency or palette mismatch")
            if name != "icon":
                alt = Image.open(root / (name + "_shiny.png"))
                require(alt.size == size and alt.mode == "P" and alt.info.get("transparency") == 0
                        and alt.tobytes() == im.tobytes() and bytes(alt.getpalette()) == shiny,
                        f"{name}: shiny geometry or palette")
            cells = ([(x, 0, x+32, 32) for x in range(0,192,32)] if name == "follower"
                     else [(0,y,im.width,y+im.width) for y in range(0,im.height,im.width)])
            frames = [im.crop(box) for box in cells]
            require(all(f.getbbox() for f in frames), f"{name}: empty frame")
            for a, b in zip(frames[::2], frames[1::2]):
                require(a.tobytes() != b.tobytes(), f"{name}: duplicate animation frames")
            if name == "anim_front":
                require(frames[0].tobytes() == Image.open(root/"front.png").tobytes(), "still front")
            out = Path(temp) / (name + ".4bpp")
            flags = ["-mwidth","4","-mheight","4"] if name == "follower" else []
            subprocess.run([gfx,path,out,*flags], check=True)
            require(out.stat().st_size == im.width*im.height//2, f"{name}: tile size")
            require(out.read_bytes() == (root/out.name).read_bytes(), f"{name}: tile bytes")
        for name in ["normal", "shiny"]:
            out = Path(temp) / (name+".gbapal")
            subprocess.run([gfx,root/(name+".pal"),out], check=True)
            require(out.stat().st_size == 32 and out.read_bytes() == (root/out.name).read_bytes(),
                    f"{name}: hardware palette")
    print(f"{root.name}: format PASS")


if __name__ == "__main__":
    validate(Path(sys.argv[1]).resolve(), Path(sys.argv[2]))
