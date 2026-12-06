"""Install a species-scoped visual follower retreat in pinned GBA pokemonHnS.

Usage: python install_display_offset.py HNS_CHECKOUT SPECIES_NAME=PIXELS ...
Example: python install_display_offset.py ../pokemonHnS GROUDON=12
The displacement is applied only to the final sprite draw coordinates (x2/y2),
after normal follower movement. Tile coordinates, path and collision are untouched.
Run on a disposable checkout; names are test registration slots.
"""
from pathlib import Path
import re,subprocess,sys
h=Path(sys.argv[1]).resolve();pin='751823abaf677020bcd72c45fe3e7cb2b8a576e4'
assert subprocess.check_output(['git','-C',str(h),'rev-parse','HEAD'],text=True).strip()==pin
pairs=[]
for arg in sys.argv[2:]:
 name,amount=arg.split('=');assert re.fullmatch(r'[A-Z][A-Z0-9_]*',name)
 amount=int(amount);assert 1<=amount<=16
 pairs.append((name,amount))
assert pairs and len(set(n for n,_ in pairs))==len(pairs)
p=h/'src/event_object_movement.c';s=p.read_text()
needle='movement_type_def(MovementType_FollowPlayer, gMovementTypeFuncs_FollowPlayer)'
assert s.count(needle)==1 and 'sFollowerR2AppliedX' not in s
lookup='\n'.join(f'    if (OW_SPECIES(objectEvent) == SPECIES_{n}) return {v};' for n,v in pairs)
code='''static u8 MovementType_FollowPlayer_R2Callback(struct ObjectEvent *objectEvent, struct Sprite *sprite)
{
    return gMovementTypeFuncs_FollowPlayer[sprite->sTypeFuncId](objectEvent, sprite);
}

static s16 FollowerR2Retreat(struct ObjectEvent *objectEvent)
{
LOOKUP
    return 0;
}

void MovementType_FollowPlayer(struct Sprite *sprite)
{
    struct ObjectEvent *objectEvent = &gObjectEvents[sprite->sObjEventId];
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s16 amount, offsetX = 0, offsetY = 0;
    // Undo our last draw displacement before the ordinary engine movement.
    sprite->x2 -= sFollowerR2AppliedX;
    sprite->y2 -= sFollowerR2AppliedY;
    UpdateObjectEventCurrentMovement(objectEvent, sprite, MovementType_FollowPlayer_R2Callback);
    amount = FollowerR2Retreat(objectEvent);
    if (!objectEvent->invisible) {
        if (objectEvent->currentCoords.x > player->currentCoords.x)
            offsetX = amount;
        else if (objectEvent->currentCoords.x < player->currentCoords.x)
            offsetX = -amount;
        else if (objectEvent->currentCoords.y > player->currentCoords.y)
            offsetY = amount;
        else if (objectEvent->currentCoords.y < player->currentCoords.y)
            offsetY = -amount;
    }
    sprite->x2 += offsetX;
    sprite->y2 += offsetY;
    sFollowerR2AppliedX = offsetX;
    sFollowerR2AppliedY = offsetY;
}
'''.replace('LOOKUP',lookup)
s=s.replace(needle,code)
needle='void UpdateFollowingPokemon(void) { // Update following pokemon if any'
assert s.count(needle)==1;s=s.replace(needle,'static s16 sFollowerR2AppliedX;\nstatic s16 sFollowerR2AppliedY;\n\n'+needle)
needle2='        objEvent = &gObjectEvents[objId];\n        objEvent->invisible = TRUE;'
assert s.count(needle2)==1;s=s.replace(needle2,'        objEvent = &gObjectEvents[objId];\n        sFollowerR2AppliedX = 0;\n        sFollowerR2AppliedY = 0;\n        objEvent->invisible = TRUE;')
needle3='void RemoveFollowingPokemon(void) {\n    struct ObjectEvent *objectEvent = GetFollowerObject();'
assert s.count(needle3)==1;s=s.replace(needle3,needle3+'\n    sFollowerR2AppliedX = 0;\n    sFollowerR2AppliedY = 0;')
p.write_text(s)
print('Installed display-only follower offset for',pairs)
