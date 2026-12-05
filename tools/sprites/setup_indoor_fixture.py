from pathlib import Path
import shutil,re,subprocess
h=Path('hns')
if subprocess.check_output(['git','-C',h,'rev-parse','HEAD'],text=True).strip() != '751823abaf677020bcd72c45fe3e7cb2b8a576e4':
 raise SystemExit('Fixture requires the pinned HnS revision')
if subprocess.check_output(['git','-C',h,'status','--porcelain','--untracked-files=no']):
 raise SystemExit('Use a clean disposable HnS checkout')
# One independent build and one test slot per form. All four slots use the standard six-cell animation.
slots=['pidgey','spearow','taillow','hoothoot']
for stage,slot in zip(sorted(Path('pilot-r2').iterdir()),slots):
 print(stage,slot)
 for file in ['anim_front.png','front.png','back.png','icon.png','normal.pal','shiny.pal']:
  shutil.copyfile(stage/file,h/'graphics/pokemon'/slot/file)
 shutil.copyfile(stage/'follower.png',h/f'graphics/object_events/pics/pokemon/{slot}.png')
p=h/'src/pokemon_icon.c';s=p.read_text()
for slot in slots:s=re.sub(r'(\[SPECIES_'+slot.upper()+r'\] = )\d+,',r'\g<1>1,',s)
p.write_text(s)
p=h/'src/intro.c';s=p.read_text().replace('#include "global.h"','#include "global.h"\n#include "overworld.h"',1)
key='SetPokemonCryStereo(gSaveBlock2Ptr->optionsSound);\n        InitHeap(gHeap, HEAP_SIZE);'
assert key in s
p.write_text(s.replace(key,key+'\n        SetMainCallback2(CB2_NewGame);',1))
p=h/'src/new_game.c';s=p.read_text().replace('MAP_GROUP(NEW_BARK_TOWN_PLAYERS_HOUSE_2F), MAP_NUM(NEW_BARK_TOWN_PLAYERS_HOUSE_2F), 1, 0, 0','MAP_GROUP(NEW_BARK_TOWN_PLAYERS_HOUSE_1F), MAP_NUM(NEW_BARK_TOWN_PLAYERS_HOUSE_1F), -1, 9, 6')
key='gSaveBlock1Ptr->versionId = SAVE_VERSION;'
s=s.replace(key,key+'''
    {
        u16 slot = SPECIES_PIDGEY;
        u16 keys = REG_KEYINPUT;
        if (!(keys & L_BUTTON)) slot = SPECIES_SPEAROW;
        if (!(keys & R_BUTTON)) slot = SPECIES_TAILLOW;
        if (!(keys & L_BUTTON) && !(keys & R_BUTTON)) slot = SPECIES_HOOTHOOT;
        CreateMon(&gPlayerParty[0], slot, 5, 31, TRUE, 1, OT_ID_PLAYER_ID, 0);
        gPlayerPartyCount = 1;
    }
''',1)
p.write_text(s)
