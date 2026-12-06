"""Register the supplied Lifegiver icon palette in a disposable pinned pokemonHnS checkout.

Usage: python register_icon_palette.py HNS_CHECKOUT TEST_SPECIES
Example: python register_icon_palette.py ../pokemonHnS TAILLOW
This changes only the specified checkout. Run against a clean one.
"""
from pathlib import Path
import re, shutil, subprocess, sys
hns=Path(sys.argv[1]).resolve();species=sys.argv[2].upper();root=Path(__file__).resolve().parent
pin='751823abaf677020bcd72c45fe3e7cb2b8a576e4'
assert subprocess.check_output(['git','-C',str(hns),'rev-parse','HEAD'],text=True).strip()==pin
palette=hns/'graphics/pokemon/icon_palettes/icon_palette_5.pal'
assert not palette.exists(), 'Use a clean checkout; slot 5 is already present'
palette.write_bytes(b'\r\n'.join((root/'icon_palette_5.pal').read_bytes().splitlines())+b'\r\n')
graphics=hns/'src/graphics.c';text=graphics.read_text();needle='    INCBIN_U16("graphics/pokemon/icon_palettes/icon_palette_2.gbapal"),'
assert text.count(needle)==1
text=text.replace(needle,needle+'\n    INCBIN_U16("graphics/pokemon/icon_palettes/icon_palette_0.gbapal"),\n    INCBIN_U16("graphics/pokemon/icon_palettes/icon_palette_0.gbapal"),\n    INCBIN_U16("graphics/pokemon/icon_palettes/icon_palette_5.gbapal"),')
graphics.write_text(text)
icon=hns/'src/pokemon_icon.c';text=icon.read_text();pattern=r'(\[SPECIES_'+re.escape(species)+r'\] = )\d+,'
text,count=re.subn(pattern,r'\g<1>5,',text);assert count==1, 'test species missing';icon.write_text(text)
shutil.copyfile(root/'icon.png',hns/f'graphics/pokemon/{species.lower()}/icon.png')
print('Registered dedicated slot 5 in this checkout; slots 0–2 unchanged')
