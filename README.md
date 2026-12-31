# AAC Blender Production

A project skill for people and agents reviewing football stadiums and uniforms in Blender and Football Asset Editor (FAE). It gives the reviewer a repeatable way to answer three different questions: **Does it match the design? Did it survive export? Does it work in the game?**

[Read the skill](skills/aac-blender-production/SKILL.md) · [Production handoff](HANDOFF.md) · [Copy the review form](REVIEW.md)

## What you get

The skill is a Markdown instruction file, not a Blender add-on. It describes how to set up a comparison, model connected spaces, review lettering and materials, render evidence and check exports. It contains links to the six source workflows. No third-party implementation, game data, team artwork, local configuration, scene files or executables are included.

## Use it in a project

1. Download this repository. Copy the **aac-blender-production** directory from **skills/** into **.agents/skills/** at your project root. The final file should be **.agents/skills/aac-blender-production/SKILL.md**. If it already exists, compare before replacing it.
2. In a new project session, select the skill by name or give the reviewer the file directly. A human can follow the same steps without an agent.
3. Supply your own approved views, editable source, project builder, Blender environment with Python (bpy) and, for native verification only, a compatible FAE setup. Record the actual versions used. Nothing here installs those tools.
4. Start with an audit. Specify what can change and what is locked. Use the [review form](REVIEW.md) for results. Review-only work should leave the source untouched.

**Example request**

> Use $aac-blender-production in audit mode. Compare the current stadium to the approved broadcast camera and tunnel view. Check the fascia lettering, roof clearance and obstructed seats. Give me a count and locations for sampled failures, identify estimates and tell me what remains untested. No edits or launch.

For a first check without FAE, compare a neutral and a lit render of the same scene with the same camera. The framing and silhouette should agree. Mark the native and gameplay stages **not tested**.

## Scope

The guide does not run tests by itself, import teams, repair runtime lookups or authorize publishing. Its job is to make decisions and evidence portable. Start with the [handoff](HANDOFF.md) before changing a scene.
