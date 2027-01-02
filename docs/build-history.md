# How we built the AAC

This is the running engineering record for the American Aesthetic Conference. The [skills index](../README.md) explains how to repeat each workflow. This record explains why we changed course. Evidence below is for College Football 27 build 4343401, not a guarantee for a later patch.

## From a design to a playable school

Start with an approved concept, not an export. For uniforms, separate the original mark, number art, placement, equipment combinations and material finish. Compare the flat source to a fitted view before trusting a screenshot. For stadiums, verify the silhouette from actual camera positions and inspect surface response at more than one light angle. A beautiful offline render can hide a missing runtime binding.

The first team pipeline preserved an existing editor catalog. Its package reopened, but players disappeared in Play Now and changing teams could leave the previous card on screen. We moved to a fresh TeamBuilder import through TLA, then selectively restored approved editor work. This gave us two useful controls: what the import supplied by itself, and what changed when we added our own assets. [Import procedure](../skills/aac-cfb-integration/references/import.md)

## Breakthrough 01 · More choices without duplicating every piece

**Problem.** Five base uniforms per school did not describe the collection. Treating every outfit as four new designs inflated the equipment picker. Importing the base sets a second time would have added 80 duplicate slots. Matching by color alone would have erased real differences.

**Method.** Treat a preset as a list of references. Map a school's published identity and source position to a destination, then resolve the helmet, jersey, pants and socks individually. Compare template, artwork, placement, palette, number treatment, material, facemask and bumpers. Reuse a piece within a school only if those properties match. Keep standalone options even when no preset uses them. If two outfits differ only by helmet, the other three references should be identical when the underlying pieces truly match.

**Accounting.** The starting 221 slots comprised 80 primaries, 138 retained extras, two equipment overrides and one replacement. We appended 114 to reach 335 combinations. Overrides and revisions occupied existing positions. The four equipment links per slot yielded 1,340 references, not 1,340 unique designs. Another 33 Polo helmets and one Chrome Hearts alternate were tracked separately. These counts describe a catalog snapshot, not creative approval or proof that every piece was deduplicated.

**Why the preview still broke.** A valid link could load an overloaded group or point to an inconsistent embedded identity. We corrected 932 embedded identities, five shoe links and missing local memberships. One shared black helmet host served 27 of 32 starting selections. We spread pieces across paired recipe and item groups, counting original occupants. The [Cap3 procedure](../skills/aac-cfb-integration/references/uniforms.md) is a tested allocation strategy, not a memory limit.

**Evidence and limits.** The mounted test found all 1,247 custom pairs and 40,393 expected memberships. Initial players returned; switching from New Mexico State to Donda and back worked in the recorded sequence. Donda Home 2 showed white numbers initially but darker reflective ones after cycling. That discrepancy remains a regression case, not proof of a font change. Recheck both directions and the stock occupant before clearing a route.

## Breakthrough 02 · The field was right and the school was wrong

The first TLA test had the intended names in the mod databases and the correct field in the game, yet Play Now still showed New Mexico. The active roster retained all 16 original identities. The stadium labels also differed between databases. Replacing the field again would not have changed those sources.

We preserved internal team joins, updated display names, abbreviations, colors, chants and city references, and staged the matching roster. We kept the bowl venue separate. A test with a new venue number showed the correct pregame identity but stalled loading. The registered 715 route reached kickoff without manually loading a roster. Because more than one variable changed, the result establishes a working combination, not that the roster alone controls every widget. Reverify after roster updates and test new Dynasty saves separately.

## Breakthrough 03 · A registered mesh is not a rendered roof

Offline reads found the intended geometry, but the canopy was absent. Comparing the same triangle positions across variants let us stop reshaping the roof and inspect how the renderer selected geometry and materials. The successful test used private geometry and two existing material sections on a once-placed stand. A live return view showed the perforated canopy. The alternate comparison was not needed and was not proved.

The full build used both wings and mapped 38 additional meshes to 29 existing shader keys. Both wings were visible at kickoff. This is not a universal mesh budget. Preserve each school's private assets, reconcile shared shader registrations rather than replacing the whole table, and test unaffected venues. Native foliage improved the silhouette; the earlier angular tree models are not an acceptable fallback. [Venue procedure](../skills/aac-cfb-integration/references/venues.md)

## Breakthrough 04 · Fix the shot selection, not just the camera

An empty opening shot, a road team outside the tunnel and a cut behind the stands were different problems. We traced the visitor presentation anchor separately from animated fly-ins and the shared runout sequence. Moving the wide shot still left an obstruction after the coach. Instead, we moved only the target team’s condition to an existing empty branch. We also audited 55 tradition switches per school, disabling 154 inherited values across 880 checks. The next Donda intro had neither the reported crowd gesture nor the bad cut. One randomized intro cannot certify all variants or audio.

## Current evidence and next tests

- [Dynamic number fonts](fonts.md): packaged paths verified, first front-zero preview match; gameplay pending.
- Combined stadiums: the first in-memory composition found 17,201 distinct entry names. That is not final export or gameplay proof. Later camera, pad, foliage and material changes require a fresh combined check. In seven venues the pad material was reached through host venue visuals rather than the private alias. Check both ends in the game.
- Production still to verify: all-school live run, persistence in Dynasty, custom practice routing and ASN presentation. Treat community previews as references, not installed features.

## Keep this history current

For each change add a dated [log entry](changes.md), including negative results. For a breakthrough add a numbered section with the original symptom, alternatives, decisive comparison, exact change, observed evidence, limitations, rollback and reusable rule. Link the matching skill and update it in the same revision. Never include private logs, account details, paths, unlicensed assets, private community posts or save files.

### 2027-01-01 | Twisted helmet decals with unchanged placement
A rotated or distorted mark can resemble a slider edit. Compare the helmet payloads before modifying the design: all 355 were unchanged after bundle reassignment. Resolve every layout and stripe through the target bundle, including stock dependencies. Missing local references (417 layout uses and 34 stripe uses) are exposure, not proof of a visible failure.

Deduplicate by holder and referenced asset. In a fresh composition append only missing asset, resource and chunk memberships. Do not replace entire bundles. For a control, Off-White 02 and 06 share a side design: add the missing triple to 02 only and leave 06 unchanged. Alternatively, from the untouched baseline add all 333 triples across 222 holders (299 layouts, 34 stripes). Never stack variants. An initial check compared unfiltered roots with target holders; filter first. Verify the projected membership set independently, reject repeat or mixed application, and reverse only the additions. Both paths restored the baseline offline. Cap3 remained intact. Test both selection orders cold using the same model; repeat in Dynasty before claiming a runtime fix. If distortion remains, investigate model mapping and preview caching rather than assuming a placement edit.


### 2027-01-01 | Why six helmet links missed Michigan
Stock league TEAM.THPS enables 19 teams; only six have directly linked sheets. Michigan blue uses an ES appearance preset; Ohio State has both. Inspect both sources without altering shared presets. A switch is not proof of visible art or earned progress. Four replacements inherited enabled switches; Supreme did not.

On an isolated copy, extract one original star and mute the static cluster only on the target. Bake 48 ordered placements, preserve creator metadata, verify compressed alpha levels and compare against all 20 shell masks. Zero outside pixels; inspect hardware at distance in game. Toggle only the league team flag, reopen and reverse against the baseline. Keep alternate template experiments separate. Player.NumPrideStickers is six bits in the examined templates, not a texture threshold. Before release verify package dependencies, compare Ohio State against Supreme with two players over weeks on a disposable Dynasty, log wearer left/right, and verify persistence after reload. No live result yet.


2027-01-01 | Direct helmet fields alone did not render the earned sheet. A private material preset on the shared red helmet worked in the editor. Hold the shell and art constant, step only the in-memory threshold and restore it. Rear views confirmed 0/1/2/12/24/48 simulated marks. Check shared preset isolation and actual package availability before integration. No Dynasty award or reload proof. Separately, the 16-venue Play Now test exited during home selection after Northwestern, before any stadium loaded. Retry via conference filter; do not attribute this to a venue or the uninstalled sticker pilot.
