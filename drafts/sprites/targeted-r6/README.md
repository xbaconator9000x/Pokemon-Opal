# R6 isolated follower redraws

R5 Lifegiver follower and R4 Yartamuti down face failed the owner's visual review. This directory is a new candidate; it does not alter either source, battle art, menu palette, approved sprites, Thorpus, Yulgard, or main.

`lifegiver/side_pose.py` draws one indexed side pose from a blank canvas. Original GBA Heart & Soul Torkoal supplied the low quadruped side camera/ground contact and Bulbasaur the compact player-relative scale. No stock pixels are copied. The side was reviewed at native 32×32 before `lifegiver/make_sheet.py` generated two grounded frames each for south, north and side. The coloured opal is on visible side and south tail endpoints; north hides the endpoint. The test fixture retains the existing confirmed menu palette registration.

`yartamuti/redraw_down.py` starts from the R4 oversized sheet and changes only the two down cells: a joined short snout, smaller set-back opal eye points, quiet closed mouth, and softened inherited internal ring. Side art and the previously tested 30px side-only display offset are unchanged. Both down cells are exposed unobstructed in the private source panel; actual mGBA follower/player overlap still partly hides the face. That means in-engine facial art acceptance remains open.

Regenerate in order: `python lifegiver/side_pose.py`, `python lifegiver/make_sheet.py`, `python yartamuti/redraw_down.py`. Fixture source: pinned non-Expansion GBA Heart & Soul `751823abaf677020bcd72c45fe3e7cb2b8a576e4`.
