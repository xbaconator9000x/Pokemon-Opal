# Targeted R5 — Lifegiver and Yartamuti only

Baseline is R4 draft `ef83f336866198676078e6f982210d3cc00b80ac` and pinned original non-Expansion GBA Heart & Soul `751823abaf677020bcd72c45fe3e7cb2b8a576e4`. Candidate files are in [`targeted-r5`](../../drafts/sprites/targeted-r5/README.md). Yulgard, all Water assets, approved packs, menu palette registration, and main were not changed. The owner's R4 Thorpus approval is preserved.

## Format and engine

`make_candidates.py` regenerates indexed front (64×64), animated front (64×128), back (64×64), and follower (192×32) assets from R4. The two battle palettes are byte-identical to R4. The disposable original GBA fixture built with `make modern`; the final ROM SHA-256 was `35e105cf3168c777ca6e3fe2533454ec4b6b54c2a497483a9fa643bcc2cbd4bc`. ROMs, saves, and upstream art are private.

## Art and actual mGBA evidence

- **Lifegiver battle:** Actual mGBA normal and shiny opponent captures show the natural frill and more distinctly coloured terminal opal. R4 and R5 battle frames were compared at native 240×160. The back crop has no visible tail endpoint, so it was not changed to force a stone into view.
- **Lifegiver follower:** Each of south, north and side has two alternating poses. Four planted foot contacts now change positions between frames while the low body, head, frill and tail mass stays aligned. The opal is placed on visible south and side tail endpoints; it is hidden in north. Actual mGBA side and south captures were taken after the final follower rebuild. The indexed six-cell strip is provided privately at native and 4× scale for art judgment.
- **Yartamuti side gap:** The R4 art and oversized indoor hide remain unchanged. On the same outdoor route, 24px side retreat is closer at rest but shows moving contact; prior 28px also shows transient contact. A 30px species-only draw offset showed visible separation in sampled left/right walking and stopped frames and is the closest *tested* setting that did. This fixture setting does not change tile movement or collision. A 32px control was also tested and gave more space. The 30px route's later north/south turn is not a side-clearance claim.
- **Yartamuti down face:** A private 8× indexed source crop makes the R4 small eye glints and reduced teeth visible. An actual outdoor down-facing mGBA frame is paired with it, but the following player partly occludes the face. Thus the source crop is visual art evidence, while that game frame proves only runtime registration, not an unobstructed facial judgment.

No production integration or art approval follows from the fixture checks. Private panels contain upstream game scenery and are not in Git.
