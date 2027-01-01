# AAC Production Skills

[How we built the AAC](docs/build-history.md) · [Change log](docs/changes.md) · [Custom number tests](docs/fonts.md)

Two installable workflows for custom college football projects. Start with the problem you see.

| Category | Question | Guide |
| --- | --- | --- |
| Design and Blender | Does the stadium or uniform match the approved design? | [Blender production](skills/aac-blender-production/SKILL.md) |
| Import and identity | Why does the right field load under the wrong school name? | [TeamBuilder, TLA and rosters](skills/aac-cfb-integration/references/import.md) |
| Uniforms | Why do previews freeze, disappear or carry over? | [Preview and bundle checks](skills/aac-cfb-integration/references/uniforms.md) |
| Stadiums and presentation | Why does a roof disappear or a camera end up behind the stands? | [Venues, materials and entrances](skills/aac-cfb-integration/references/venues.md) |
| Release QA | Can all schools load together? | [Integration skill](skills/aac-cfb-integration/SKILL.md) · [Test record](skills/aac-cfb-integration/references/test-record.md) |

## Install

Copy either complete folder under `skills/` into your project's `.agents/skills/`. Keep the references beside each SKILL.md. Compare before replacing existing files. Start a fresh session and invoke the skill by name, or follow it manually.

> Use $aac-cfb-integration in audit mode. Trace one home team from its roster entry to the field, check shared uniform routes and tell me which claims still require a live test. Do not change files.

These are instructions, not a mod download. Bring your own authorized sources and tools. The public edition excludes game files, saves, artwork, local environment details and project-specific build scripts.

## Blender workflow

[Production handoff](HANDOFF.md) · [Review form](REVIEW.md)

> Use $aac-blender-production in audit mode. Compare the current stadium to the approved broadcast camera and tunnel view. Check the fascia lettering, roof clearance and obstructed seats. Give me a count and locations for sampled failures, identify estimates and tell me what remains untested. No edits or launch.

For a first check without FAE, compare a neutral and a lit render of the same scene with the same camera. The framing and silhouette should agree. Mark the native and gameplay stages **not tested**.
