"""Use R1 side cells with softened internal leg borders and an 8px in-cell retreat."""
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parent
src=Image.open(root.parent.parent/'targeted-r1/yartamuti/overworld.png')
assert src.mode=='P' and src.size==(384,64)
src.save(root/'overworld.png')
