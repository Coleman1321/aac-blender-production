# Dynamic jersey numbers | first preview comparison

A new number texture is not proof that the game used it. The game can fall back to a stock design, or show the correct number shape with the wrong finish. We are testing player-driven digits, not a fixed image of one player number or a change to the menu typeface.

## What passed

The Clean 2.4.6 export index contains 450 distinct number-array paths, each with one EBX, one resource and one chunk record. That is **not** 450 different fonts. Front, back, shoulder and helmet placements can use separate arrays. The earlier 451 host checks were from a different stage and are not a font count.

Use [the read-only checker](../skills/aac-cfb-integration/scripts/number_paths.py) with a compatible tab-separated project index: record kind in column 1, EBX and resource path in column 2, and the chunk owner path as the second pipe-delimited element in column 6. Run `python number_paths.py index.tsv`. This checks grouping, not pixels, runtime binding or font ownership.

## In-game experiment

| Control | Expected path evidence | Live result |
| --- | --- | --- |
| Donda, catalog slot 7 | One custom jersey number array | Pending |
| BAPE, catalog slot 23 | Separate front, back and shoulder arrays | Front 0 visually matched in Play Now; other views pending |

1. Verify the mounted build and replacement team. Use the actual catalog order, not the initial selector position. Match the correct piece by team and slot, never by an unqualified numeric suffix.
2. Capture a stock comparison and the approved source digits. Compare the top of 1, open or closed 4, angle of 7, counters of 8 and the gap between digits. Match lighting and camera distance. Record color and finish separately.
3. Check at least two player numbers on each jersey, front and back, then shoulder and helmet where applicable. Confirm the number follows the player. Switch to another preset and back, then compare the menu with gameplay and replay.
4. If it falls back, inspect the selected part, array reference, texture layers, bundle membership and stock fallback. If only the tint changes, check palette and material inputs before rebuilding the glyphs. If it only fails after cycling, repeat from a cold start.
5. Record build, team, label, player number, view, exact observed match or mismatch, evidence and repeatability. Only then promote the result to a breakthrough. A Play Now pass says nothing about a reloaded Dynasty.
## First visual result: BAP-08-SX

The menu label was read from the uniform document rather than inferred from its position. With the Sax blue jersey selected, the live front zero and the decoded custom front layer both had four clipped exterior corners and a straight rectangular counter. The pink BAP-17-PK control showed an outlined zero. The number file is distinct from the static chest print.

This supports a visual match for a single glyph. It does not rule out a similar stock fallback. Confirm the array by comparing distinctive player digits against stock and source at the same position. Do not generalize this result to all fonts or to Dynasty.
