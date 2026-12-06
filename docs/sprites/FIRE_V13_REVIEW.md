# Approved fire starter review

Reviewed Purin, Pinura and Purinina in order. Battle and party assets came from [the approved V2 archive](https://github.com/xbaconator9000x/Pokemon-Opal/blob/10baae88d6a4e31103c0c9b0166d1c72287ae188/assets/sprites/fire/v2/Gondara_Fire_Starter_Complete.zip), Git blob `6dfe14e7fc1978d3ee80ed63e1e6bdd08ddb78a8`, ZIP SHA-256 `97690585fd2fef014c209c6b9846ba26c95c5edfdbfab89cb69174c12f28c807`. Follower art came from Library `libfile_35dc6cfbd3788191853316f9af599a76`, `Gondara_Fire_Followers_V13.zip`, SHA-256 `5f1ce26c3c3688f7748ca06bbad557e6a84bb759f585850b3683bfedd936e7a1`. The test engine was the original GBA pokemonHnS at `751823abaf677020bcd72c45fe3e7cb2b8a576e4`. Disposable mGBA ROM SHA-256 `d9aa29e66fbc39567b68cac705e45c945a7b9150056508dccbdbb3e06380730a`.

## Format and importer

The pinned graphics importer reproduced front animation, both separate front frames, back, icon and V13 follower binaries for all three forms byte-for-byte. Normal battle palettes match the V13 follower palettes, which suits this engine's dynamic follower palette loading. Normal and shiny follower geometry have identical indices. Each party icon uses source shared palette slot 0.

The V13 follower sheets retain south, north and west idle/step cells on a 192×32 indexed canvas. East mirrors west. All poses end on row 29. Purin north/south is 16 px high. Pinura's four north/south bodies are 15 px wide and 21 px high. Purinina's north/south height is 30 px. The V13 west rear flame tail, near/far paw clusters and corrected lower jaw are visible in the source cells.

## Visual and mGBA review

Actual mGBA 0.10.5 battles showed opponent fronts and player-side cropped backs for all three forms in normal and shiny colours. The faces remain dark eyed, the muzzle and underbite remain readable, and the final form reads as a front-heavy quadruped. Dark shiny fur and cream flames display correctly. The party screen showed all three icons with the engine's shared palette.

A compact New Bark player-house route displayed the V13 followers in west, mirrored east, north and south. They walked and stopped beside the table and crossed the doorway to town and back. Native-scale review found no concrete pixel defect requiring a new art candidate. The approved battle archive and V13 follower package remain unchanged.

Private captures are `fire-battle-review.png`, Library `libfile_23bfe489e63081919a9cb533ea7cccd3`, and `fire-indoor-review.png`, Library `libfile_f7edcc74142c8191b974dd0d520c4e44`. These include upstream game art and stay outside the repository.

## Open checks

The native importer checked both front frames. This pass did not establish a separate pixel-perfect live emulator match for each second animation frame. An independent shiny indoor route and final species registration remain open. The test used temporary Pidgey, Spearow and Taillow slots in a disposable checkout.
