# Handoff: AAC Blender Production

## Start with the decision

Use this workflow to review an existing design or carry out a specific revision. The skill gives instructions to a reviewer. It does not include a renderer, a seat counter, a camera calibration script, an FAE importer or a game test harness. Use the project's existing tools and working files. If something is missing, state which check that blocks.

| Mode | Permitted output | Stop condition |
| --- | --- | --- |
| Audit | Findings, annotated views and measurements | Report defects without modifying the source |
| Revision | Editable change and comparable previews | Stop at the agreed scope; preserve locked details |
| Export check | Approved export and native readback report | Stop before installation or launch |

An accepted design is the baseline, not a request to rebuild it. Keep the current editable revision and the last known working fallback. Record intermediate decisions in text rather than duplicating whole scenes. Never remove a unique source or a dependency to meet a storage target.

## 1. Establish the baseline

Collect the brief, source revision, approved views, original artwork and builder. Record the actual Blender, Python/bpy and FAE versions, unit scale and export axes. Keep the scene, its parameterized source and named cameras linked. Reopen the source without saving changes. Resolve missing assets before judging a material.

For each requested change write one observable test. For example: “From either side, the stripe group passes over the shoulder crown and down the middle of the upper arm, with the original spacing.” If the brief says only the stripe moves, record the numbers, crest and colors as locked.

## 2. Fit the reference before editing

Match lens, sensor, camera shift, position, rotation, aspect ratio and subject scale. Pick visible anchors such as field corners, tunnel edges or jersey seams. Compare the same view first, then use a second angle to test depth. Record estimated dimensions as estimates. If all landmarks drift together, check the camera before moving the model.

## 3. Inspect the relevant parts

### Stadiums

- Follow one continuous route from outside through the gate, concourse, stairs and tunnel to the bowl. Inspect aisle openings, accessible routes, supports, rails, thresholds and roof clearance. Mark disconnected sections by location. This is a model review, not a building-code certification.
- Inspect both end zones and all four field corners for floating, duplicate or obstructing geometry. Sample suite, broadcast and player views. Record the target, sample count and obstructions for each group. A clear broadcast camera does not establish a clear view from every seat.
- Count modeled seats, crowd placement points and configured capacity separately. Do not turn sampled visibility into a capacity estimate.
- Review signs together with their backing. Compare wording, letter shapes, spacing, contrast, alignment, mounting depth and fasteners. Check close up and at viewing distance. Flag a static screen as a placeholder, not a working video board.

### Uniforms and helmets

- Use authorized original art or clean layers. Keep fabric shadows, mesh holes and photographed highlights out of the graphic. Check artwork, base material and decal finish independently.
- Compare front, back, left, right, helmet crown and detail views. Check a single digit and a pair, including position-dependent glyphs. Inspect at gameplay scale as well as close up.
- Distinguish a graphic that shares a chrome shell finish from a vinyl sticker on chrome. Rotate the light or view to see whether the highlight behaves as intended. Do not assume a Blender shader transfers to the game.

## 4. Render and diagnose

Keep the framing fixed for a neutral clay pass and the authored lighting. If a defect appears in both, check geometry, normals and joins. If it appears only under authored lighting, inspect UV seams, texture scale, shadows and material assignments before rebuilding geometry. Check less flattering angles and detail crops too.

Record device, renderer, resolution, sample count and elapsed time for a representative view. Compare performance only under equivalent settings. Retain the evidence needed to reproduce the decision, not every exploratory render.

## 5. Reopen and report

| Stage | Evidence to collect | What it cannot prove |
| --- | --- | --- |
| Blender | Matched renders, measurements, camera IDs and observed defects | Export fidelity |
| Native editor | Reopened exported project, matching axes, scale, attachments, dependencies, material slots, UVs, silhouettes and level-of-detail transitions | Runtime loading |
| Game | Separately authorized observation of the exact build, mode, team and preset | Untested teams, combinations or modes |

After native reopen, compare unchanged presets and unrelated team assets to the baseline. If the original looks correct but the reopened file differs, isolate the export or mapping step. If both match but the game fails, report a runtime issue separately. A file can exist while its runtime lookup is missing.

Use **pass**, **fail**, **blocked** or **not tested** per stage. Record the first divergence, supporting evidence and next smallest useful check. Do not claim success for a stage that was not observed.

## Worked example (illustrative, not a project result)

A suite fascia reads correctly in a close-up but the railing hides the last two letters from two of eight sampled seats. The clay pass shows the same obstruction. Report “2/8 sampled views obstructed,” name the seats and camera IDs, and keep the source unchanged during an audit. For an approved revision, adjust only the allowed mounting position and repeat those same eight views. Leave FAE and game status untested until separately checked.

## Where the guidance comes from

The [skill's six source links](skills/aac-blender-production/SKILL.md#reviewed-upstream-guidance) cover production review, modeling, signage, rendering, validation and reference matching. This project applies them to stadium circulation, sightlines, lettering, apparel placement and native readback. The linked projects are references, not installed dependencies. Check their own terms before reusing code or assets.
