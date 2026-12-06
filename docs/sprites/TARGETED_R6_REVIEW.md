# Targeted R6 visual redo — draft only

Based on draft R5 `fcf244bcf32cc5e23bfa9f25360c76f6bc91d9d4` and pinned original GBA Heart & Soul `751823abaf677020bcd72c45fe3e7cb2b8a576e4`. The [isolated candidate](../../drafts/sprites/targeted-r6/README.md) changes only Lifegiver's follower and Yartamuti's two down-facing cells. It does not modify battle/menu art, Yulgard, Water, approved sprites, or main.

## Visual gate

R5 was viewed at native scale and enlarged and rejected as upright and bulky. Sandile is absent from the pinned source. Torkoal's 27px side frame was selected for low quadruped staging; Bulbasaur's 15–19px poses were consulted for compact scale. A new single Lifegiver side pose was drawn on a blank indexed 32px canvas, viewed at 1× and 8× against the stock side frame, and accepted to complete a six-cell candidate. It has a horizontal body, connected fore/hind limbs, a forward head/frill, ground-row contacts and a tail-terminal coloured opal. The six-cell strip and actual player comparison were reviewed at native scale. This remains an art candidate, not owner approval.

Yartamuti's R4 two-cell down face was viewed at 1× and 4×. The R6 candidate shortens and joins the muzzle, reduces the opal glints to one point per eye and closes the mouth without bright teeth. Both down frames are shown unobstructed in a private indexed panel. Whether the softer face is sufficiently expressive remains an art judgment. Side cells and R5's 30px display-only spacing setting are unchanged.

## Format and runtime

Lifegiver remains indexed 192×32 with its source palette; its six cell boxes range from 15–27px wide and reach ground row 30. Yartamuti remains indexed 384×64 with unchanged palette and transparency; only its two down cells differ (302 pixels). The confirmed icon palette file in the disposable fixture matches the R1 candidate byte-for-byte. The separate palette installer declined to rerun because slot 5 already existed; no menu registration was changed. The original GBA fixture built successfully (private ROM SHA-256 `e19cfb56afe7c3194926d1605497a8a551134a698cdd137a8c3b1cf32c8934a1`). Actual mGBA indoor captures cover Lifegiver left, right, north and south walking/stops next to the player. Outdoor captures cover Yartamuti down, side and the preserved side spacing/oversized hide route. The down face is partly occluded by the player in the actual outdoor frame, so that frame is runtime evidence only; the unobstructed facial comparison is indexed source art, not emulator proof.

Private panels include stock graphics and game scenery and are not committed. Do not promote this candidate without the owner's visual review.
