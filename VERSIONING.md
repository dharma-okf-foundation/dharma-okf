# VERSIONING.md — The Dharma-OKF Update Contract

**Status: declared 2026-07-02, before any known external consumer existed. This document states the repository's standing policy so that no future consumer can be surprised by it.**

## The Two Surfaces

This repository deliberately offers two consumption surfaces, and both are first-class:

1. **`main` is a living vocabulary.** Concept files on main are enriched over time: sharper `not:` fields, added citations, documented error genealogies, new cross-bundle warnings. If you want the best current state of the vocabulary, consume main. (This is the Schema.org model: published terms improve in place.)
2. **Release tags are immutable archival snapshots.** They mark the repository state at a publication event, in two forms: legacy `vX.Y.Z` (through 2026-08-06) and namespaced `bundle/<name>/vX.Y.Z` (from 2026-09-07 — see Tag History below). Tags are never moved, deleted, or rewritten after publication. If you need citation stability (academic reference, reproducible pipelines, dataset provenance), pin a commit SHA; a tag names a state, but only a namespaced tag also names a bundle.

Nothing about in-place enrichment on main affects the meaning of a citation to a tag. That is the whole contract in one sentence.

## Version Axes (four, kept distinct)

| Axis | Where | Means |
|------|-------|-------|
| **Release tag** | git tags (`bundle/shakta-darshana/v0.8.2`; legacy `v0.8.0`) | A snapshot of the **whole repository** at a publication event. **No tag isolates one bundle's files**; a namespaced tag names which bundle it was cut for, a legacy tag does not — see Tag History below |
| **`okf_profile`** | each file's frontmatter (`"dharma-okf/1.0"`) | The Dharma-OKF PROFILE version. See `PROFILE.md` §7 |
| **`bundle_version`** | each file's frontmatter (`"0.8.0"`) | The bundle revision this document belongs to. **One value per bundle**: every document in a bundle carries the same one, and it matches the bundle's root `index.md`. A patch bump (`0.1.1` → `0.1.2`) signals an in-place enrichment wave over that bundle |
| **`okf_version`** | each file's frontmatter (`"0.2"`) | The OKF FORMAT specification version. Changes only when the file format itself changes |

## Rules of Change

1. **Corrections** (typos, broken links, factual errors): committed to main any time; noted in CHANGELOG.md if substantive.
2. **Enrichments** (added genealogies, strengthened `not:` fields, new citations): committed to main in documented waves; **a wave that touches a bundle bumps that bundle's `bundle_version` once, and the new value is written to every document in the bundle and to its root `index.md`**; every wave gets a CHANGELOG.md entry naming the files and the nature of the change.

   > **Amended 2026-09-07.** The rule previously bumped only the files a wave touched, which left a bundle carrying two or three values at once and made `bundle_version` an edit marker rather than an identifier. Two costs decided it. A reader could not tell a bundle's revision from any document in it, only from the root index. And the 2026-09 normalization wave touched 390 of 442 documents, so the "subset" the rule assumed had stopped being one. Which wave last edited a file is recorded in `CHANGELOG.md` and in git, where it belongs.

   > **Known gap — now closed.** This rule was not applied consistently for much of the corpus's history.
   >
   > **Closed 2026-08-06:** seven bundle-root indexes trailed their newest tag and have been reconciled — `dharma-foundation`, `yoga-darshana`, `vedanta-epistemology`, `bhakti-marga`, `dharmic-ethics`, `shakta-darshana`, `sankhya-darshana`. **All thirteen bundle-root indexes now match their bundle's newest release tag.** See `CHANGELOG.md`, *Bundle-root index reconciliation*.
   >
   > **Closed 2026-09-07:** `dharma-foundation`'s documents carried no `bundle_version` at all — the bundle predates the key — as did 56 more across five other bundles, 93 in total. **All 442 documents now carry one.** The root-index key split is unified in the same pass: **six** indexes used `version:` and **seven** used `bundle_version:` (an earlier revision of this note said twelve and one, which was never measured), and all thirteen now use `bundle_version:`. `PROFILE.md` §1.1's disclosed key list moved with it.
3. **New concepts or removals** within a live bundle: minor bump (`0.1.x` → `0.2.0` content version) + changelog + release note.
4. **Tags never move.** A post-release fix means main advances; if the release must reference the fixed state, a new patch tag is created (`v0.8.1`); the old tag stays.
5. **Slugs are permanent.** Concept filenames/IDs never change after publication (the bridge contract of the two-stack architecture). Disambiguation is done by suffix at creation time (`chakra-tantra`, `maya-shakta`), never by rename.

## Guidance for Consumers

- **RAG / training pipelines:** consume main for the best vocabulary; record the commit SHA you ingested for provenance.
- **Academic citation — cite the bundle name and the commit SHA.** Format: *Dharma-OKF Foundation, `<bundle>`, `<bundle_version>`, commit `<sha>`, year, URL.* A tag may be cited **in addition**, never instead: tags do not uniquely identify a bundle (see Tag History below). Example: *Dharma-OKF Foundation, `yoga-darshana`, 0.2.1, commit `e5cc501`, 2026, https://github.com/dharma-okf-foundation/dharma-okf*.
- **Diffing releases:** scope the diff to the bundle you care about — `git diff <sha-a> <sha-b> -- okf/<bundle>/`. **Do not diff two tags blind:** several tags share a commit, so `git diff v0.7.0 v0.8.0` returns empty. Resolve first with `git rev-parse v0.7.0^{commit}`.

## Tag History — a disclosed defect, not repaired

Tags mark repository-wide publication events. Where one commit published or enriched several bundles, several tags were applied to that one commit. **The 29 legacy tags resolve to 18 distinct commits; 16 of the 29 share just 5:**

| Commit | Tags |
|---|---|
| `fd71535` | `v0.1.2` · `v0.3.1` · `v0.4.1` · `v0.5.1` · `v0.7.1` |
| `e5cc501` | `v0.1.3` · `v0.2.1` · `v0.3.2` |
| `183effd` | `v0.4.2` · `v0.5.2` · `v0.6.1` |
| `e90f60c` | `v0.6.0` · `v0.7.0` · `v0.8.0` |
| `3a6d595` | `v0.7.2` · `v0.8.1` |

**Why they are not being fixed.** Rule 4 says tags never move. Rewriting sixteen published tags to correct a naming defect would break the only guarantee this contract makes, in order to tidy a cosmetic one. The defect is disclosed instead.

**Forward scheme — in force from 2026-09-07.** Per-bundle tags are namespaced `bundle/<name>/vX.Y.Z`, so a tag names exactly one bundle and cannot collide. Repository-wide milestones keep the bare `vX.Y.Z` form. Legacy tags stay exactly as they are and remain valid citations when paired with a bundle name.

The scheme's first thirteen tags were cut at `17fd5da` at the close of the 2026-09 normalization wave, one per bundle, each at that bundle's `bundle_version`:

| Bundle | Tag |
|---|---|
| `dharma-foundation` | `bundle/dharma-foundation/v0.1.4` |
| `yoga-darshana` | `bundle/yoga-darshana/v0.2.2` |
| `vedanta-epistemology` | `bundle/vedanta-epistemology/v0.3.3` |
| `bhakti-marga` | `bundle/bhakti-marga/v0.4.3` |
| `dharmic-ethics` | `bundle/dharmic-ethics/v0.5.3` |
| `upanishadic-core` | `bundle/upanishadic-core/v0.6.2` |
| `cosmology-creation` | `bundle/cosmology-creation/v0.7.3` |
| `shakta-darshana` | `bundle/shakta-darshana/v0.8.2` |
| `nyaya-vaisheshika` | `bundle/nyaya-vaisheshika/v0.9.1` |
| `mimamsa-dharma` | `bundle/mimamsa-dharma/v0.10.1` |
| `ayurveda-consciousness` | `bundle/ayurveda-consciousness/v0.11.1` |
| `jyotisha-kala` | `bundle/jyotisha-kala/v0.12.1` |
| `sankhya-darshana` | `bundle/sankhya-darshana/v0.13.3` |

**What the new scheme does and does not fix.** These thirteen also share one commit, so the *repository-wide* nature of a tag is unchanged: `git diff bundle/yoga-darshana/v0.2.2 bundle/bhakti-marga/v0.4.3` is still empty, and checking out a namespaced tag still yields the whole corpus, not one bundle. What changes is that the tag name is now unambiguous on its own — `bundle/mimamsa-dharma/v0.10.1` says which bundle it was cut for and at which revision, which `v0.10.1` never did. Scope a diff to a bundle path as above; that guidance is unchanged and still necessary.

**Corpus tag state, 2026-09-07:** 42 tags resolving to 19 distinct commits — 29 legacy across 18, and 13 namespaced at `17fd5da`.

**Later namespaced tags.** The table above records the scheme's first cut and is not rewritten. Tags cut since are listed here, newest first:

| Date | Tag | Event |
|---|---|---|
| 2026-11-28 | `bundle/ayurveda-consciousness/v0.11.2` | Human verification of all 34 documents; sixth bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-11-28 | `bundle/jyotisha-kala/v0.12.2` | Human verification of all 34 documents; seventh bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-11-30 | `bundle/nyaya-vaisheshika/v0.9.2` | Human verification of all 37 documents; eighth bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-11-30 | `bundle/cosmology-creation/v0.7.4` | Human verification of all 38 documents; ninth bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-12-01 | `bundle/shakta-darshana/v0.8.3` | Human verification of all 38 documents; tenth bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-12-04 | `bundle/dharma-foundation/v0.1.6` | Human verification of all 42 documents; eleventh bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-11-28 | `bundle/yoga-darshana/v0.2.3` | Human verification of all 32 documents; fifth bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-11-26 | `bundle/sankhya-darshana/v0.13.5` | Human verification of all 28 documents; fourth bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-11-26 | `bundle/bhakti-marga/v0.4.4` | Human verification of all 24 documents; third bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-11-26 | `bundle/mimamsa-dharma/v0.10.2` | Human verification of all 32 documents; second bundle at Profile Level 3 (`PROFILE.md` §5) |
| 2026-11-25 | `bundle/dharmic-ethics/v0.5.4` | Human verification of all 21 documents; first bundle at Profile Level 3 (`PROFILE.md` §5) |

## Changelog

In-place change waves are logged in [CHANGELOG.md](CHANGELOG.md), newest first. The first entry under this contract is the Genealogy Update (see [GENEALOGIES.md](GENEALOGIES.md)).

---

*Declared by the Dharma-OKF Foundation, 2026-07-02. License: CC BY-SA 4.0, matching the corpus.*
