# Opal native architecture style rules

The style benchmark is the actual H&S stock architecture. A 15-opaque-colour hardware limit is not a target number of shades; use only shades that communicate the material, geometry or functional feature.

- Draw at 1× native size on the 16 × 16 metatile grid first. Use crisp contours, consistent roof projection and 16 px entrance frames.
- A roof or wall plane is a large flat colour group, with one coherent light/shadow plane rather than scattered highlights, texture or dithering.
- Windows use broad flat glass, one clear frame and at most one meaningful divider. Repeated tiny panes, bolts, bricks, highlights and masonry texture are omitted.
- Reuse Opal’s native silhouettes, compatible structure cells, palette families, terrain patterns, and compatible primary-bank references rather than producing independent oversized illustrations.
- Preserve distinctive Australian silhouettes. Vegetation can retain more local colour clustering, comparable to stock H&S vegetation, but unnecessary tone variants should be merged.
- Pedestrian bridge materials match the quay; no vehicular road infrastructure. The actual game continues to use the stock H&S primary bank; no stock building imagery is reproduced in the original sprite assets.

## V3 perspective and native resolution
Do not force a landmark into house-scale tiles. Allocate additional **whole 16-pixel map cells** while leaving the door and player-relative scale constant. More pixels for a broad roof/terrace/deck improve the camera read, not an excuse for microtexture. Use staggered rear/front geometry and top planes; low front-facing walls. Plant crowns should be viewed from slightly above, with rounded upper canopy clusters, shortened exposed trunks and forward leaves foreshortened over their own bases. The existing primary's trees are the perspective benchmark. The city/bridge precinct split allows larger geometry without exceeding the GBA secondary tile budget.

## V4 corrections: preserve identity, not bulk
Original species silhouettes are authoritative: edit existing pieces, keep distinct leaf structures and trunk shapes, reuse compatible original palettes and source pixels, and adjust only shading/projection details. Avoid making every canopy a round generic dome. Match H&S's economical native pixel clusters and lower-edge shadows, not its exact tree asset. Keep landmark geometry distinctive; extra map cells should make negative space and broad planes readable rather than create thick steel, tall oversized pylons or wide unnecessary deck surfaces. Retain the accepted Sail Hall and ferry unchanged.

## V5 user correction
The earlier user-preferred bridge reference is the silhouette benchmark: one substantial arch with triangular braces, integrated sandstone towers (square capped tops and visually continuous masonry), and a flagstone walk with blue rails. Preserve this recognizable silhouette and perspective before simplifying. Avoid concentric skinny chords, disconnected pylons, bolt texture or road markings. Distinctive design is not expendable.
