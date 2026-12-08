"""Verify our index contract, shadow corners and private Ilex fixture semantics."""
from pathlib import Path
import hashlib
import numpy as np
from hns_io import H,l,lv,met,attrs,T,palette
from PIL import Image
import json
n=Path(__file__).resolve().parent/'native'
fresh=np.fromfile(n/'map.bin','<u2').reshape(l.shape)
assert np.array_equal(fresh&0xfc00,l&0xfc00)
at=np.fromfile(n/'attributes.bin','<u2')
desc=np.fromfile(n/'metatiles.bin','<u2').reshape(-1,8)
assert np.array_equal(at[:len(attrs[1])],attrs[1])
assert np.array_equal(desc[:len(met[1])],met[1])
def av(i,other):
 return int(at[i-640] if other and i>=640 else attrs[i>=640][i%640])
for old,new in zip(lv.flat,(fresh&1023).flat):
 assert av(int(old),False)==av(int(new),True)
i=np.array(Image.open(n/'secondary.png'));expect=i.reshape(-1,8,16,8).transpose(0,2,1,3).reshape(-1,64)
assert i.max()<=15 and len(expect)<=384
assert (expect[:,::2]|expect[:,1::2]<<4).tobytes()==(n/'secondary.4bpp').read_bytes()
p=np.fromfile(n/'10.gbapal','<u2')
expected=(palette[8][12:16].astype(np.uint16)//8)
assert np.array_equal(p[12:16],expected[:,0]|expected[:,1]<<5|expected[:,2]<<10)
for a,b in [('stock-row-collision','final-row-north'),('stock-corner','final-corner')]:
 d=n.parent/'evidence'
 assert (d/(a+'-trace.json')).read_bytes()==(d/(b+'-trace.json')).read_bytes()
print(json.dumps({'shadow_grass_rgb555_matches_stock':True,'stock_collision_elevation_and_attributes_match':True,'raw_tile_slots':len(expect),'max_index':int(i.max()),'revised_native_sha256':hashlib.sha256((n/'secondary.4bpp').read_bytes()).hexdigest(),'matched_mGBA_traces':True},indent=2))
