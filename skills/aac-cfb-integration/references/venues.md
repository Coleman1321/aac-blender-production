# When a stadium looks like its donor

Trace the team's home venue number through the map, level entry, world key, detached scene, placements, geometry, materials, textures and bundles. Check venue visuals and field art separately. Preserve stock bowl and neutral-event routes.

In one test, venue 715 loaded while a new 730 stalled even with updated keys. An unused number is not a registered venue. In that build the custom world Flags matched the low 24 bits of FNV-1a over the lowercase UTF-8 world path, with bit 24 set. Validate against known examples and check collisions before using that convention. The key is not the venue number or a memory address.

## Geometry and lighting

Inspect how many times each mesh is placed. Use a private, once-placed target for unique additions. Check local transforms, bounds, section layout, material variation, mesh resource, chunk, shader registry and actual shader bindings. An asset in a bundle may never be drawn.

A roof became visible using private geometry and two existing stand material slots. A later build mapped 38 extra meshes to 29 existing shader keys. Neither number is a universal limit. Check the combined shader table for lost entries.

Check silhouettes up close and at broadcast distance. Fix angular outlines in geometry and broken lighting transitions in normals. Preserve intentional corners. Verify glass, metal, concrete, vegetation and padding under different light. Inspect grounded trees, hills, plausible supports, closed stand backs, both branded goalpost pads, crowd positions, floating light effects and lower detail levels.

## Entrances and cameras

Record from before Advance through kickoff. Match each cut using scene order, duration, landmarks and direction. Separate an empty opener from the wide shot after the coach.

- Inspect animated fly-ins, camera banks, MUSE selectors and external NIS camera tracks. Check the entire path against the stands, not just its initial point.
- Look for an existing empty branch before moving cameras. In the reference build the generic and plus runouts shared a midrun wide selector. Routing only the affected home ID to the empty branch avoided a behind-stands shot in one observed intro. Reverse-compare the graph; check for dead time, other teams and randomized alternatives.
- Locate visitor and home presentation anchors separately. Verify identity and orientation, align the route to the actual arch and observe approach, threshold and exit. Never copy a locator index or coordinates blindly between schools.
