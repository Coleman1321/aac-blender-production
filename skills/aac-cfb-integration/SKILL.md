---
name: aac-cfb-integration
description: "Audit College Football 27 TeamBuilder imports, TLA and FAE merges, donor identity, roster precedence, uniform bundles, stalled Play Now previews, stadium materials, camera cuts and combined releases."
---

# College football integration

Use an isolated working copy. Begin read-only. Record the game build, editor, plugin, source revision, known working fallback and approved scope. The examples come from build 4343401. Recheck schemas and available slots after updates. Never treat example IDs as free slots.

1. [Import and identity](references/import.md): verify the school, roster and home venue separately.
2. [Uniforms](references/uniforms.md): trace equipment references and count actual bundle occupants.
3. [Venues](references/venues.md): verify scene selection, geometry, lighting, entrances and presentation.
4. [Test record](references/test-record.md): copy one per school. Track unresolved issues, not just passes.

## Combine and verify

Compare built-in switches, existing alternate routes and known working donors before adding records. Explain the options and tradeoffs before requesting another launch. Preserve the design unless a change is approved.

- Join the builders' manifests by resolved EBX GUID, resource ID and chunk GUID. Compare content hashes and bundle membership. Never let a later file silently replace an earlier conflicting edit. Merge shared shader tables and camera selectors by key, checking untouched branches.
- Reopen the combined project, export once and compare the independent package readback against the intended change set. Check missing dependencies, warnings, new records, duplicate IDs, untouched stock teams and neutral events. A clean merge does not prove that the game renders anything.
- Keep a known working fallback. Obtain permission for deployment and roster changes. Never change security settings. Test offline with one standalone package, verify the mounted manifest and active roster, then switch home schools in the same session. Compare a cold launch when order matters.
- Mark **offline**, **exported**, **mounted** and **observed in game** separately. Test Dynasty only in an authorized disposable save; verify conference membership, schedules, roster, uniforms, stadium and persistence after reopening.
- After each test, record the change, evidence, rejected alternatives, uncertainty and next action. Preserve the records when retiring old binary builds.

For AAC work, update the [production journal](../../docs/changes.md) with every change. Add a [case study](../../docs/build-history.md) for breakthroughs and record [font results](../../docs/fonts.md) per view. When installed separately, use the project’s own documentation directory instead.


## Mandatory collar and player-name checks (all catalogs)
Trace each designed collar on its specific template and inspect the worn front, V, left, right, rear and inside edge at full size and in motion-ready poses. Check baked textures as well as separate layers. Redraw and retest until no clipping, mismatched seams, stray pixels or gaps; do not compensate by shrinking the entire jersey. Preserve approved chest placement and intentional collar text. Mark obscured angles unverified. Log proof and version per colorway. A front approval is not collar or full-kit approval. Check player surnames separately from fixed artwork and verify in game, not only the editor. Preserve explicit name exceptions including Under Armour.


### 2027-01-01 | Uniform review gates
Check local stock layout and stripe dependencies separately from custom memberships before editing helmet transforms. Test either the single control or the complete repair, never both. For names check the external font overlay color texture and the item nameplate token independently; zero blend alone is not OFF. Test with a real player and preserve printed artwork. Compare collar ribbing, stripe and inset proportions against the approved original in front, side, back and bent poses. A stock match establishes origin, not quality. See docs/build-history.md.


### Earned stickers
Resolve prideStickerTextureMap to its internal TextureMap object and use TextureName. Count base sheets separately from linked helmets and player awards. Check both profiles and partial/full progression. Never infer award totals from prideStickerCount alone.


2027-01-01 | Check TEAM.THPS (19 stock schools), direct and ES sticker maps, then Player.NumPrideStickers independently. Supreme passed offline fit checks only. See build history.


2027-01-01 | Direct helmet fields alone did not render the earned sheet. A private material preset on the shared red helmet worked in the editor. Hold the shell and art constant, step only the in-memory threshold and restore it. Rear views confirmed 0/1/2/12/24/48 simulated marks. Check shared preset isolation and actual package availability before integration. No Dynasty award or reload proof. Separately, the 16-venue Play Now test exited during home selection after Northwestern, before any stadium loaded. Retry via conference filter; do not attribute this to a venue or the uninstalled sticker pilot.
