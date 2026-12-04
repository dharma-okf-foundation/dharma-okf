# Dharma-OKF Profile of the Open Knowledge Format

**Profile version:** `dharma-okf/1.0`
**Base specification:** Open Knowledge Format **v0.2**, as specified at
[`GoogleCloudPlatform/open-knowledge-format@ad30107`](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/ad30107c31c06aec8a7d5636e0d1058118604e6f/SPEC.md) (`SPEC.md`)
**Status:** Draft · **Date:** 2026-09-06 · **Maintainer:** Dharma OKF Foundation
**Content licence:** CC BY-SA 4.0 (see `LICENSE-CONTENT`)

---

## 0. What this document is

Dharma-OKF is a **profile** of the Open Knowledge Format: it conforms to the base specification without modification, adds a small set of documented extensions, and applies rules stricter than the base in a few places. It does not fork OKF, does not redefine any base field, and does not require changes to OKF to be consumable.

This is the same relationship DCAT-AP holds to W3C DCAT — a domain profile that constrains and extends a general base vocabulary while remaining readable by unmodified base consumers.

**We do not maintain a copy of the base specification.** Earlier revisions of this repository vendored and locally edited upstream's `okf/SPEC.md`, which produced a version-number collision (two different documents both declaring "v0.2") and a recurring merge conflict on a file this project does not own. That practice is retired. The base is cited, never copied.

### Why the base is pinned to a commit, not to `main`

The base specification's own §12 defers the runtime protocol, attester ABI, portability, sandboxing, and attestation caching to future revisions. A profile that tracked `main` would let upstream drift silently change what our bundles claim to be. Re-pinning is therefore a deliberate, dated act, recorded in §7 — not something that happens by itself.

The value of that discipline was demonstrated within two weeks of adopting it. This profile originally pinned `780fe9d`, the commit that introduced OKF v0.2. Two hours later upstream published `3fcbb9f`, which removed the word "(Draft)" from the version line — the same specification, now final rather than provisional. Under a `main`-tracking policy that reclassification would have altered what this profile claimed without anyone deciding anything. Instead it is §7 re-pinning decision **RP-001**, dated and recorded.

> **Reader note (2026-07-28).** `raw.githubusercontent.com` is currently serving a mixed pre-/post-v0.2 state on upstream's `main` branch: `okf/src/reference_agent/bundle/document.py` returns the v0.1 file, while `okf/src/reference_agent/viewer/generator.py` returns the v0.2 file that imports symbols from it. Read the base at the pinned commit, not at `main`.

---

## 1. Conformance to the base

Base §11 defines a conformant bundle as one where every non-reserved `.md` file has a parseable YAML frontmatter block, every frontmatter block has a non-empty `type`, and reserved filenames (`index.md`, `log.md`) follow §8/§9 when present.

**Every Dharma-OKF bundle satisfies base conformance.** Measured across the corpus at this revision: **448 concept documents in 13 bundles** — 310 of `type: Concept` and 138 of `type: Reference` — each carrying parseable frontmatter with a non-empty `type`. Sub-directory `index.md` files are frontmatter-free and use the base §8 bullet form.

Base §4.1 states that producers MAY include additional keys and that consumers MUST NOT reject documents carrying unrecognized fields. Every extension in §2 relies on that guarantee and on nothing else.

### 1.1 A known deviation, disclosed

Bundle-root `index.md` files in this corpus carry a frontmatter block richer than the single `okf_version` key base §8 contemplates (they also carry `type`, `title`, `description`, `bundle_version`, `tags`, `resource`, `authors`, `license`). Base §11 does not reject this, and upstream's own reference viewer skips `index.md` entirely when walking a bundle, so it is inert in practice. It is disclosed here rather than quietly relied upon, and is a candidate for simplification in a future profile revision.

---

## 2. Profile extensions

These keys are additions permitted by base §4.1. A base consumer that ignores every one of them still reads a valid, useful bundle; the body prose carries the same content in human-readable form. **None of them redefines or shadows a base field.**

### 2.1 The `not:` field — the profile's reason for existing

```yaml
not:
  - term: "Religion"
    why: "Implies a belief system with founder, book, and creed; Dharma has no founder, predates any text, and is discovered, not converted to."
    instead: "Keep Dharma untranslated; gloss per context (cosmic order, svadharma, inherent nature)."
  - term: "Duty"
    why: "Strips the cosmic and metaphysical dimensions, reducing Dharma to social obligation; duty is imposed, Dharma is inherent."
```

A list of mappings, each naming a specific mistranslation of the concept.

| Key | Requirement | Meaning |
|---|---|---|
| `term` | mandatory | The rejected rendering, quoted as it circulates in the wild. |
| `why` | mandatory | One or two sentences on how the substitution fails — what it imports or strips. |
| `instead` | recommended (mandatory on the first entry) | The positive instruction: what to do in place of the rejected term. |

**Purpose.** These bundles exist because certain Sanskrit terms have no English equivalent, and the substitutes in general circulation carry doctrinal cargo that inverts the source meaning. `not:` is a machine-readable negative constraint: a consuming agent can use it as a prompt-injection guard (via `instead`), a RAG negative filter, or an output check. See `INTEGRATION.md`.

**Body echo.** Every document carrying `not:` also opens its body with a human-readable `**Not:** <term>, <term>, …` line. The frontmatter is the machine surface; the echo keeps the constraint visible to a reader who never parses YAML.

**Applicability.** `not:` is carried by every `type: Concept` document (310 of 310). It is not required on `type: Reference` documents, which describe source texts rather than concepts, and none carry it.

**Provenance.** See §6.

### 2.2 School attribution

| Key | Requirement | Meaning |
|---|---|---|
| `darshana` | mandatory on `Concept` | YAML list. The philosophical school(s) the treatment is drawn from. A term's meaning is school-relative; this records which school's meaning is being given. Carried by 310 of 310 Concepts. |
| `school_scope` | optional | Prose nuance where a list is too blunt — e.g. that a term is cross-darśana in some senses and school-specific in others. |
| `text_source` | optional | Primary textual anchor grounding the `not:` claims (e.g. `YS 2.9`, `Cha. Sha. 1.102`). |

**Why this is not `tags`.** `darshana` is a doctrinal claim with truth conditions, not a categorization convenience. The same term (`karma`, `guṇa`, `kaivalya`, `yoga`) appears in multiple bundles under different schools with genuinely different referents; flattening that into `tags` would erase the distinction these bundles exist to preserve.

### 2.3 Identity and display

| Key | Requirement | Meaning |
|---|---|---|
| `id` | recommended | ASCII slug, stable across renames. |
| `iast` | recommended on `Concept` | IAST transliteration. |
| `devanagari` | recommended on `Concept` | Devanāgarī script form. |
| `bundle` | recommended | The owning bundle. |
| `bundle_version` | recommended | **The bundle revision this document belongs to — one value per bundle, carried by every document in it.** Uniform from the 2026-09 normalization wave. The field identifies the revision a document is *part of*, not the wave in which it was last edited: that history lives in `CHANGELOG.md` and in git, which record it better than a frontmatter key can. Present on all 442 documents, and identical to the value in the bundle's root `index.md`. Distinct from the base `okf_version` and from the git release tag — see §7. |
| `related` | recommended | Paths to sibling concepts, in the **relative form** §3.1 requires of bodies (`../concepts/karma.md`, `karma.md`) — 1,500 entries at this revision, normalized in the 2026-09 wave from a bundle-absolute form the corpus had used since Wave 0. One link convention now holds in bodies and frontmatter alike. **Advisory only, and not equivalent to the body-link graph** — see the traversal note in §3.1. |
| `reception_note` | optional | How a term is distorted in contemporary reception, where that distortion is a documented historical construction rather than a simple mistranslation. Used in bundles covering commercially or politically captured vocabulary. |

### 2.4 Reference-document extensions

Carried by `type: Reference` documents describing primary source texts. All optional, applied where meaningful: `language`, `approximate_date`, `period`, `tradition`, `text`, `text_type`, `text_division`, `author`, `key_concepts_in_bundle`.

> `author` here is a top-level key on a Reference document and is unrelated to the base `sources[].author` credibility signal (base §5.1), which appears only inside a `sources` entry.

### 2.5 Per-claim attribution — footnotes keyed to `sources[].id`

Where a body claim rests on a specific source, the profile attributes it with a markdown footnote whose label **is** the `id` of a `sources` entry:

```markdown
Kaivalya is reached through viveka-khyāti, not through nirodha.[^sk-64]

[^sk-64]: Sāṃkhya Kārikā 64
```

```yaml
sources:
  - id: sk-64
    resource: references/samkhya-karika.md
    title: "Sāṃkhya Kārikā"
```

This is base §5.1's mechanism, adopted unchanged. The footnote label is the join key into `sources`; a consumer resolves attribution through the matching entry rather than by parsing the footnote prose.

**Why keyed and not positional.** The base specification gives the reason directly, and it applies with unusual force here: agents rewrite these documents, and *"a positional index misattributes silently the moment the list is reordered, whereas a stable `id` survives reordering."* A corpus whose entire purpose is preventing silent misattribution cannot afford an attribution mechanism that fails silently.

**This is additive, never a replacement.** Adopting `sources` and footnotes does **not** remove the `## Citations` body sections or their links into `references/`. Those body links are the sole source of graph edges for link-graph consumers — `related:` frontmatter is not traversed (§3.1) — so removing them would silently delete the bundle's relationship graph. Base §13.1 explicitly permits a consumer to keep parsing a legacy `# Citations` list, so nothing requires the deletion. **Frontmatter `sources` and body citation links coexist; the footnote is a third layer over both.**

Adoption is staged with the trust and provenance families (§5, Level 3), since `sources[].id` is what a footnote binds to.

---

## 3. Rules stricter than the base

A profile may constrain what the base permits. These are the constraints.

### 3.1 Link form: relative, not absolute

**Base §6.1 recommends** the bundle-relative absolute form (`/concepts/karma.md`) "because it is stable when documents are moved within their subdirectory."

**This profile requires the relative form** (`../concepts/karma.md`, `./karma.md`) in document bodies.

This is a deliberate divergence from the base's recommendation, and it is a **workaround, not a preference**. Upstream's reference viewer discards absolute-form links when building its graph:

```python
# okf/src/reference_agent/viewer/generator.py :: _extract_links
if "://" in target or target.startswith("/"):
    continue
```

A bundle authored exactly as base §6.1 advises therefore renders with no edges between its concepts. Since the profile's value depends on the relationship graph being visible to consumers, the profile follows the implementation rather than the recommendation, and discloses that it is doing so. This rule will be revisited if upstream resolves the discrepancy in either direction.

**Escaping-path note for consumers.** Sixty-two body links in this corpus resolve outside their bundle root: **thirty-six cross-bundle links** expressing school-relativity, where one Sanskrit term is a different technical object in a different darśana, and **twenty-six** pointing at the repository-root `GENEALOGIES.md`. Both are deliberate, and both lie outside what a bundle-scoped resolver is obliged to follow. Upstream's proposed fix for the viewer's link handling ([`open-knowledge-format#14`](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/14), acceptance criterion 5) rejects paths that escape the bundle root, so a base-conformant consumer may drop every one of them. The profile accepts that: these relationships hold *between* bundles, and a bundle-scoped graph cannot express them by definition. `okf_validate.py --profile` reports the count so this disclosure stays measurable, and never scores it.

**Traversal note for consumers.** The `related:` key (§2.3) is frontmatter and is **not** traversed by link-graph consumers, which read bodies only. **The two views are not equivalent, and this revision stops claiming they are.** Measured at this revision: of 1,500 `related:` entries, **609 are also expressed as a body link and 891 are not**, across 251 documents. The gap is uneven. Five bundles — `ayurveda-consciousness`, `jyotisha-kala`, `mimamsa-dharma`, `nyaya-vaisheshika` and `upanishadic-core` — express **none** of their sibling relationships as body links; `dharmic-ethics` expresses all sixty of its own.

**What that means in practice.** A consumer reading bodies alone sees a real but partial relationship graph. **179 of 310 `Concept` documents carry no concept-to-concept body link at all**, and satisfy the Level 2 presence floor (§5) on citations into `references/` instead. The remaining sibling relationships live only in `related:`. A consumer wanting the corpus's full asserted relationship graph must read both keys; one reading bodies only gets every relationship the graph can currently prove, and should not take it for the whole set.

**Disclosed, not resolved.** Promoting the 891 into document bodies would make the two views agree, and is the obvious repair; it is scoped for a later wave rather than claimed here as done. The previous revision of this note asserted that every `related:` relationship was also a body link. That was never measured, and it is false.

### 3.2 A `references/` sub-bundle is required

Base §6.3 makes `references/` a convention. This profile makes it a requirement: every bundle carries a `references/` sub-bundle in which each cited primary text is a first-class `type: Reference` document, so citations are traversable inside the bundle rather than being dead prose. Present in 13 of 13 bundles (132 Reference documents).

### 3.3 Human verification is required for published concepts

See §5, Level 3. A Dharma-OKF concept asserts doctrinal content; the profile requires that a human tradition-bearer has confirmed it, recorded as `verified: { by: human:<id>, at: <ISO 8601 datetime with an explicit UTC offset> }` (base §5.2). Machine-only verification does not satisfy this profile, though it satisfies the base.

> **The `at` form is the base's, not a looser one.** Earlier revisions of this section wrote `at: <date>`. Base §5 is explicit that *"Every timestamp-valued key in OKF is an ISO 8601 datetime with an explicit UTC offset"*, and a profile may constrain what the base permits but not relax it. Followed literally, `<date>` would have reproduced the corpus's date-only `timestamp` problem inside the key that supersedes it. Corrected 2026-09-11; `okf_validate.py` reports a non-conforming `at` as a finding.

This is the profile's strictest rule and the one it most cares about. Base §5.3 derives a trust tier from `verified`, and a `human:` actor yields the `human-reviewed` tier. Rendered in frontmatter, that field carries the claim a transmitted tradition has always made: a person who holds the teaching has checked it.

**Corollary, binding on tooling.** Automated tooling operating on this corpus MAY write `generated:`. It MUST NOT write `verified:`. That field records a human review event and is produced by nothing else. A rewriter that stamps `verified:` while reformatting YAML does not merely misuse a field — it converts the profile's central trust claim into noise, asserting that a person checked documents no person checked.

### 3.4 Progressive disclosure — an `index.md` in every directory

Base §8 says an `index.md` **MAY** appear in any directory. This profile requires one in **every** directory containing concept documents, using the base §8 form: no frontmatter, sections of `* [Title](file) - description.` bullets.

The reason is the corpus's primary consumer. An agent traversing a bundle one level at a time cannot see what a directory holds without an index; it must either load every file or guess. For a 448-document corpus intended for context-window-bounded consumption, progressive disclosure is not a nicety.

**Measured state at this revision (machine-checked, §8): 39 of 39 directories carry an `index.md`.** The 2026-09 wave added the 21 that were missing — every `concepts/` directory in all thirteen bundles, and the `references/` directories in the eight bundles from `upanishadic-core` forward. Their 390 entries are generated from each document's own `title:` and `description:`, grouped and ordered as in the bundle root index.

Bundle-root `index.md` files exist in all thirteen bundles and enumerate their concepts, so the corpus is navigable — but only from the root, in one hop, with no intermediate listing. Scheduled with the normalization work in §5.

> Verified clean: **no sub-directory `index.md` carries frontmatter.** The frontmatter deviation disclosed in §1.1 is confined to the thirteen bundle-root indexes.

---

## 4. Base features declined, with reasons

A profile is as much what it refuses as what it adds. These base features are deliberately unused. Their absence is meaningful and should not be read as incompleteness.

### 4.1 `stale_after` — declined

Base §5.5 marks a concept stale on a given date. Upstream's own worked example ties it to a review cadence: `acme_retail` sets `stale_after: 2026-12-31` because "the cost-allocation standard is reviewed annually."

**A non-translatable has no review cadence.** The meaning of *ṛta* is not scheduled for revision in Q4. Setting a date would assert a freshness claim this project cannot honour; setting a far-future date would be theatre. Base behaviour makes the omission correct rather than merely acceptable — `is_stale()` returns `False` when the key is absent, so Dharma-OKF concepts report as never-stale, which is the accurate answer.

Corrections to a concept are handled as content revisions (`bundle_version` patch bump + `CHANGELOG.md`), not as expiry. See `VERSIONING.md`.

### 4.2 Attested Computation — not applicable

Base §10 defines `type: Attested Computation` with `runtime`, `parameters`, `computation`, `executor`, and `attester`, so a consumer can confirm a number was produced by a sanctioned computation. Dharma-OKF publishes vocabulary, not computed values. Nothing in this corpus is executable and no concept resolves to a figure. The family is unused in full.

### 4.3 `resource` — largely unused

Base §4.1 recommends `resource` as a URI for the underlying asset a concept describes. Dharma-OKF concepts describe ideas rather than resolvable assets; base §4.1 explicitly contemplates this ("absent for concepts that describe abstract ideas"). `Reference` documents describing published texts are the natural place for it and may adopt it in a future revision. **This is also where the edition-provenance question lands** after §5's 2026-09-22 amendment exempted `Reference` documents from `sources`: a published text's edition is a property of the text, recorded in a top-level `resource`, not a claim about what the document derives from.

---

## 5. Conformance levels and current coverage

Conformance is stated as levels, each independently checkable, with the corpus's actual position at this revision. **This table is the honest state of the corpus, not an aspiration.**

**It is generated, not maintained.** Every figure below is emitted by `okf/tools/okf_validate.py --corpus --profile --json` (§8) and pasted without edit. Until 2026-09-06 it was kept by hand and had drifted — Level 2 read 8/13 while two of those eight bundles had no relationship graph at all. A hand-maintained conformance table is a claim; a generated one is a measurement.

> **The Level 3 row was neither, until 2026-09-10.** The checker returned the literal `"level_3": False`, and two tests asserted that literal against itself. Proved rather than argued: twenty-one `dharmic-ethics` documents were given all four trust families in a scratch clone, and this table still read **L3 0/13** with the whole suite green. A row that cannot change is not a measurement even when its value is correct. `okf_validate.py` 2.2 scores the four families per document and the same experiment now moves the row to 1/13; a `process:` verifier in place of a `human:` one moves it back. The figure below read 0/13 until 2026-11-25 because it was counted, and reads 11/13 now for the same reason.

| Level | Requirement | Bundles conformant |
|---|---|---|
| **0 — Base** | Satisfies base §11 (parseable frontmatter, non-empty `type`, §8/§9 reserved files) | **13 / 13** |
| **1 — Profile core** | Every `Concept` carries `not:` and `darshana:`; a `references/` sub-bundle is present (§2.1, §2.2, §3.2) | **13 / 13** |
| **2 — Graph interoperable** | **(a) form** — body links use the relative form only (§3.1) · **(b) presence** — every `Concept` carries ≥1 resolvable body link · **(c) integrity** — zero bracket-only or bare-path citation forms | **13 / 13** |
| **2b — Progressive disclosure** | Every directory holding concepts carries a base §8 `index.md` (§3.4) | **13 / 13** |
| **3 — Trust and provenance** | `generated:`, `verified:` with at least one `human:` actor, and `okf_profile:` present on every `Concept` and `Reference` document; `sources:` present and non-empty on every `Concept` (§2.5, §3.3) | **11 / 13** |

**Level 2 re-specified 2026-09-06 — the presence floor.** The rule previously tested link *form* alone. It therefore awarded Level 2 to bundles that had **no links to get wrong**, and withheld it from the bundle with the largest relationship graph. Two of the eight bundles then scored conformant — `upanishadic-core` and `cosmology-creation` — contribute **no graph edges whatsoever**. A rule that rewards absence over a fixable defect is measuring the wrong thing, and clause (b) is the correction: it is the same logic as the Level 3 pilot gate (*edge count ≥ 90% of resolvable body links*), applied one level down where it belongs.

**Level 2 closed by the 2026-09 normalization wave, all three clauses.** What was repaired:

| Failure | Was | Now |
|---|---|---|
| **(a) form** — bundle-absolute body links | **400** across `dharma-foundation` 136 · `vedanta-epistemology` 89 · `yoga-darshana` 84 · `bhakti-marga` 46 · `dharmic-ethics` 45 | **0** |
| **(b) presence** — `Concept` documents with no resolvable body link | **50** — `upanishadic-core` 26 · `cosmology-creation` 23 · `sankhya-darshana` 1 | **0** |
| **(c) integrity** — citation forms that render as literal text and produce no edge | **153** — `upanishadic-core` 97 bracket-only + 1 bare-path · `cosmology-creation` 55 bare-path | **0** |

The (b) and (c) gaps were one defect wearing two spellings: **a citation written `see [references/x.md]` or `see references/x.md` is not a link at all**, so §2.5's graph edges were never created. Repairing the citation form created the links, which closed the presence floor for 49 of the 50; the last, `sankhya-darshana/concepts/sesvara-samkhya.md`, had no citation to convert and was written by hand.

> **What clause (b) does and does not certify.** The presence floor asks for **≥1 resolvable body link**, and a citation into `references/` satisfies it. It is therefore not a guarantee of a concept-to-concept graph: **179 of 310 `Concept` documents carry no concept-to-concept body link**, and pass on citations. See the traversal note in §3.1 for the measured split and what a body-only consumer should expect.

**Level 2b closed in the same wave.** The 21 missing `index.md` files were added, taking directory coverage from 18 of 39 to **39 of 39** (§3.4).

**First bundle at Level 3 — `dharmic-ethics` 0.5.4, 2026-11-25.** The human verifier reviewed all 21 documents (15 `Concept`, 6 `Reference`) against their text as published at `7c78a6a`, and recorded one `verified: { by: human:sanjay@dharmaokf.foundation, at: … }` per document, between 19:06 and 20:15 at −05:00. Each decision was bound to the git blob of the file reviewed, and each block was pasted by the verifier, not by tooling (§3.3). Tooling then checked every block against the recorded decision and every file against its reviewed text, and changed nothing but `bundle_version`. Measured after: `verified` on **21 of 442** documents, the required set complete on **21 of 442**, Level 3 **1 / 13**. Of the other twelve, ten fail on `verified (human:)` alone; `dharma-foundation` and `sankhya-darshana` fail on `sources` as well, as the paragraph below records.

**Second bundle at Level 3 — `mimamsa-dharma` 0.10.2, 2026-11-26.** The human verifier reviewed all 32 documents (25 `Concept`, 7 `Reference`) and recorded one `verified:` block per document between 07:55 and 16:15 at −05:00, under the same blob-bound procedure. The first pass returned seven "needs changes" notes, all naming one defect: apostrophes escaped twice, so readers saw `''` where `'` was meant. The defect sat in 104 places in 28 files. It was corrected at `f5f2f53` as a type-1 correction with no version bump, and that commit is disclosed in `CHANGELOG.md`. Every decision made on text that the correction changed was voided and made again against the corrected text. Four documents the correction did not touch kept their decisions, which were bound to unchanged blobs. Tooling then checked every block against its recorded decision and changed nothing but `bundle_version` and the bundle index's release line. Measured after: `verified` on **53 of 442** documents, the required set complete on **53 of 442**, Level 3 **2 / 13**. Of the other eleven, nine fail on `verified (human:)` alone; `dharma-foundation` and `sankhya-darshana` fail on `sources` as well.

**Third bundle at Level 3 — `bhakti-marga` 0.4.4, 2026-11-26.** The human verifier reviewed all 24 documents (15 `Concept`, 9 `Reference`) against their text at `6da6b27`, and recorded one `verified:` block per document between 16:50 and 17:21 at −05:00, under the same blob-bound procedure. The review returned no change requests, and the check of every block against its recorded decision passed the first time. Tooling changed nothing but `bundle_version`. Measured after: `verified` on **77 of 448** documents, the required set complete on **77 of 448**, Level 3 **3 / 13**. The other ten fail on `verified (human:)` alone, since `sources` closed on all 310 Concepts the same day (below).

**Fourth bundle at Level 3 — `sankhya-darshana` 0.13.5, 2026-11-26.** The human verifier reviewed all 28 documents (20 `Concept`, 8 `Reference`, including the Kapila Gītā Reference added at `6da6b27`) against their text at `76188f3`, and recorded one `verified:` block per document between 18:29 and 20:55 at −05:00, under the same blob-bound procedure. The review returned no change requests. The first check of every block against its recorded decision passed on 26 of 28: one block carried the time of an earlier Confirm, and one file carried a second block. The verifier corrected both by hand, and the recheck passed on 28 of 28. Tooling changed nothing in the documents but `bundle_version`; the bundle-root index also corrected two stale notes (`reference_count` 7 → 8, and a superseded *Queued Next* line). Measured after: `verified` on **105 of 448** documents, the required set complete on **105 of 448**, Level 3 **4 / 13**. The other nine fail on `verified (human:)` alone.

**Fifth bundle at Level 3 — `yoga-darshana` 0.2.3, 2026-11-28.** The human verifier reviewed all 32 documents (26 `Concept`, 6 `Reference`) against their text at `c2d8744`, under the same blob-bound procedure, between 2026-11-27 13:30 and 2026-11-28 15:46 at −05:00. The review returned one change request: two Devanagari section headings in `samprajnata-samadhi.md` carried vowel-length errors (`साविर्तक`, `सावीचार`). They were corrected to `सवितर्क` and `सविचार` in a text-only commit, `29ef0bb`, and the verifier re-reviewed that document against its corrected text before confirming it. The first check of every block against its recorded decision passed on 30 of 31 pasted: one `by` line differed in letter case, and the verifier corrected it by hand. The recheck passed on 32 of 32. Tooling changed nothing in the documents but `bundle_version`; the bundle-root index also corrected three stale notes in its *Bundle Metadata* block (`okf_schema` 0.1 → 0.2, the two missing `primary_sources`, and `sankhya-darshana` added to `related_bundles`). Measured after: `verified` on **137 of 448** documents, the required set complete on **137 of 448**, Level 3 **5 / 13**. The other eight fail on `verified (human:)` alone.

**Sixth bundle at Level 3 — `ayurveda-consciousness` 0.11.2, 2026-11-28.** Before the review began, a pre-read check of the bundle's text and index files found a diacritic error (`prajñāpāradha` for *prajñāparādha*, in four places), two dropped apostrophes, and two cross-bundle notes in the bundle-root index that did not yet name `sankhya-darshana`. They were corrected in a text-only commit, `0e26ef0`, so the review saw the corrected text. The human verifier then reviewed all 34 documents (26 `Concept`, 8 `Reference`) against their text at `0e26ef0`, and recorded one `verified:` block per document between 16:25 and 16:50 at −05:00, under the same blob-bound procedure. The review returned no change requests. The first check of every block against its recorded decision passed on 33 of 34: one block carried the time of an earlier Confirm. The verifier corrected it by hand, and the recheck passed on 34 of 34. Tooling changed nothing in the documents but `bundle_version`. Measured after: `verified` on **171 of 448** documents, the required set complete on **171 of 448**, Level 3 **6 / 13**. The other seven fail on `verified (human:)` alone.

**Seventh bundle at Level 3 — `jyotisha-kala` 0.12.2, 2026-11-28.** A pre-read check found that the bundle called the almanac sense of *yoga* a "fifth" referent of the word while it names only three earlier senses. At the verifier's request it was corrected to "fourth" in a text-only commit, `06252b2`, together with a missing anusvāra (*saṃhitā*) in the `ayurveda-consciousness` index. The human verifier reviewed all 34 documents (26 `Concept`, 8 `Reference`) under the same blob-bound procedure, and recorded one `verified:` block per document between 17:20 and 19:35 at −05:00. One block, for `yoga-panchanga.md`, had been confirmed on the text before the correction and was committed with it. It was taken out again in `65502ac`, the corrected text was shown to the verifier as a one-line Was/Now, and the verifier confirmed it and pasted a new block. The review returned no change requests. The check of every block against its recorded decision passed on 34 of 34. Tooling changed nothing in the documents but `bundle_version`. Measured after: `verified` on **205 of 448** documents, the required set complete on **205 of 448**, Level 3 **7 / 13**. The other six fail on `verified (human:)` alone.

**Eighth bundle at Level 3 — `nyaya-vaisheshika` 0.9.2, 2026-11-30.** Before the review page was published, a pre-read check of the bundle's text and index files found a missing visarga (`paratah` for *parataḥ*, in seven places), two cross-bundle warnings in the bundle-root index that did not yet name `sankhya-darshana`, and reference-index headings that did not match their entries. With the verifier's approval these were corrected, and a cross-bundle note naming `mimamsa-dharma` was added to `pramanya.md`, in a text-only commit, `e6a7204`, so the review saw the corrected text. The human verifier then reviewed all 37 documents (27 `Concept`, 10 `Reference`) against their text at `e6a7204`, and recorded one `verified:` block per document between 10:10 and 10:44 at −05:00, under the same blob-bound procedure. The review returned no change requests. The first check of every block against its recorded decision passed on 36 of 37: one file held an empty line where its block belonged. The verifier pasted the block, and the recheck passed on 37 of 37. Tooling changed nothing in the documents but `bundle_version`. Measured after: `verified` on **242 of 448** documents, the required set complete on **242 of 448**, Level 3 **8 / 13**. The other five fail on `verified (human:)` alone.

**Ninth bundle at Level 3 — `cosmology-creation` 0.7.4, 2026-11-30.** Before the review page was published, a pre-read check of the bundle's text and index files found twelve cross-references naming the wrong version of another bundle, a Brahmā-year row in the root index's key-number table that did not match the concept text, *Chaturdaśa* where the bundle's IAST requires *Caturdaśa* (six places), reference descriptions and reception notes written without diacritics, and a cross-bundle warning that did not name `sankhya-darshana`. With the verifier's approval these were corrected, and a fifth deduplication note on Śakti at two levels (`shakta-darshana` and this bundle) was added, in a text-only commit, `34c6a30`, so the review saw the corrected text. The human verifier then reviewed all 38 documents (26 `Concept`, 12 `Reference`) against their text at `34c6a30`, and recorded one `verified:` block per document between 12:10 and 17:54 at −05:00, under the same blob-bound procedure. The review returned no change requests. The first check of every block against its recorded decision passed on 37 of 38: one block had been pasted after `timestamp:` rather than after `okf_profile:`. The verifier moved it; the move also took the neighbouring `okf_version:` line, which tooling put back unchanged, and the recheck passed on 38 of 38. Tooling changed nothing else in the documents but `bundle_version`. Measured after: `verified` on **280 of 448** documents, the required set complete on **280 of 448**, Level 3 **9 / 13**. The other four fail on `verified (human:)` alone.

**Tenth bundle at Level 3 — `shakta-darshana` 0.8.3, 2026-12-01.** Before the review page was published, a pre-read check of the bundle's text and index files found a `concepts/index.md` grouped differently from the root index's tiers and five index lines that had lost their opening quotation; the 36-tattva count giving *puruṣa* as the 13th tattva where it is the 12th; cross-references that placed *satkāryavāda* in `cosmology-creation` and *avidyā* in `upanishadic-core` (they belong to `sankhya-darshana` v0.13 and `vedanta-epistemology` v0.3) and two pointers to wiki pages outside the repository; Devī-Bhāgavata Purāṇa 7.28 described as the Satī origin narrative of the Mahāvidyās, where that chapter is the Durgama battle; Raktabīja placed in Devī Māhātmya chapter 7 rather than 8; missing diacritics; and a cross-bundle warning that did not name `sankhya-darshana`. With the verifier's approval these were corrected in a text-only commit, `e68cf81`, so the review saw the corrected text. The human verifier then reviewed all 38 documents (26 `Concept`, 12 `Reference`) against their text at `e68cf81`, and recorded one `verified:` block per document between 2026-11-30 19:52 and 2026-12-01 12:34 at −05:00, under the same blob-bound procedure. The review returned no change requests, and the first check of every block against its recorded decision passed on 38 of 38. Tooling changed nothing else in the documents but `bundle_version`. Measured after: `verified` on **318 of 448** documents, the required set complete on **318 of 448**, Level 3 **10 / 13**. The other three fail on `verified (human:)` alone.

**Eleventh bundle at Level 3 — `dharma-foundation` 0.1.6, 2026-12-04.** Before the review page was published, a pre-read check of the bundle's text and index files found statements that contradicted the bundle's own files: sound and meaning placed at one at *madhyamā* where the file's own table gives *paśyantī*; Ahaṃkāra called the third evolute of Prakṛti where the bundle gives it as the second, after Mahat; the fourfold *sādhana-catuṣṭaya* called two; the Sāṃkhya tattvas counted as 24 where the corpus counts 25 (and the evolutes of Prakṛti as 24 where they are 23); āsana called one-eighth of one limb; a heading that pointed to a figure the file does not contain; and *Talātala* misspelt. It also found missing diacritics, five `reception_note` fields in ASCII, three titles not in IAST (Ahaṃkāra, Citta, Cakra), and no Devanagari on any document, where every other bundle carries it. With the verifier's approval these were corrected, and `iast:` and `devanagari:` fields and the Devanagari heading were added to the 25 Concepts, in a text-only commit, `37b0cf6`, so the review saw the corrected text. The human verifier then reviewed all 42 documents (25 `Concept`, 17 `Reference`) against their text at `37b0cf6`, and recorded one `verified:` block per document between 13:28 and 13:49 at −05:00 on 2026-12-04, under the same blob-bound procedure. The review returned no change requests, and the first check of every block against its recorded decision passed on 42 of 42. Tooling changed nothing else in the documents but `bundle_version`. Measured after: `verified` on **360 of 448** documents, the required set complete on **360 of 448**, Level 3 **11 / 13**. The other two fail on `verified (human:)` alone.

**Level 3 gap (all 13) — measured at `a76c43b`, 2026-11-24.** The trust and provenance families are adopted by this profile revision. Tooling applied the three it may write in two waves: the `dharmic-ethics` pilot (2026-09-22, gated on the rendering and round-trip acceptance test) and the remaining twelve bundles (2026-11-24, same test). Measured across the corpus: `generated` and `okf_profile` on **442 of 442** documents, `sources` on **306 of 310** `Concept` documents, `verified` on **0 of 442**, and **0 footnote definitions**. **Eleven bundles now fail Level 3 on one family alone — `verified (human:)`, which only the human verifier may supply (§3.3).** `dharma-foundation` and `sankhya-darshana` fail on `sources` as well, absent on 3 and 1 `Concept` documents whose bodies carry no citation link into `references/`. A `sources` list is derived only from such links, never inferred, so those four wait for a citation to be authored.

> **Corrected in place, disclosed.** Until 2026-11-24 this paragraph read *"0 of 442 documents carry any of the four … so no bundle is nearer than any other."* It was true when written and stale from 2026-09-23, when twenty-one `dharmic-ethics` documents received three families.

**`sources` closed on all 310 Concepts — 2026-11-26.** The four were Akṣara, Chakra and Loka in `dharma-foundation`, and Seśvara Sāṃkhya in `sankhya-darshana`. Each already cited primary texts by name, but none had a `type: Reference` document to link to. Six were authored: in `dharma-foundation`, the Māheśvara Sūtras, the Ṣaṭ-Cakra-Nirūpaṇa, the Śiva Saṃhitā, the Viṣṇu Purāṇa and the Bhāgavata Purāṇa; in `sankhya-darshana`, the Kapila Gītā. The existing citations were linked to them, and `sources` was derived from those links as before, never inferred. Seśvara Sāṃkhya keeps its deferral: its Reference identifies the text and does not treat the strand. Measured after: `sources` on **310 of 310** `Concept` documents, `generated` and `okf_profile` on **448 of 448**. **Eleven bundles now fail Level 3 on `verified (human:)` alone.** The six new References carry no `verified:` and are reviewed with their bundles.

**`sources` narrowed to `Concept` documents — amended 2026-09-22.** The Level 3 row previously required all four families on every `Concept` *and* `Reference`. It is now three families on both and `sources` on Concepts only.

The reason is in the base specification's own wording. Base §5.1 opens: *"`sources` records the materials a **concept** derives from."* Its lineage paragraph then separates two cases — *"when a `resource` points at another OKF concept, the derivation edge already exists in the bundle graph"*, whereas *"external leaf sources carry only their intrinsic signals."* A `type: Reference` document is this corpus's leaf. Measured: **all 761 linked citations in the corpus point at a Reference document, and not one points onward** — References are where the citation graph terminates by construction.

Requiring `sources` on a leaf asks it to name a parent it does not have. The only way to satisfy that requirement is to name a published edition, and **0 of the 138 Reference documents records one** — so it would be supplied by invention. A corpus whose stated purpose is refusing flattened and fabricated representation cannot manufacture textual provenance to pass its own gate.

**This narrows a requirement to where it is meaningful; it does not lower a bar.** Concepts are unchanged at four families and References still carry three, so every one of the 448 documents is still gated. §5 already scopes Level 3 away from the thirteen bundle-root indexes for a stated reason, so the precedent sits in this same section. The edition question is not abandoned: §4.3 already records that `Reference` documents *"are the natural place for [a top-level `resource`] and may adopt it in a future revision"*, which is where provenance for a published text belongs.

**Why this is not the Level 2 re-specification again.** That revision on 2026-09-06 moved a published figure **down**, from 8/13 to 5/13, because the old rule measured the wrong thing. This one moves no figure at all: Level 3 read 0/13 before the amendment and reads 0/13 after it, because the gate is held closed by `verified`, which only a human can supply. The amendment was proved rather than argued — 21 `dharmic-ethics` documents were given the narrowed set in a scratch clone and the row stayed **0/13**; adding 21 simulated `human:` verifications moved it to **1/13**; downgrading a single verifier to `process:` moved it back to **0/13**, naming *"absent on 1 of 21"*. The same experiment run against the previous checker fails `dharmic-ethics` on *"sources: absent on 6 of 21 document(s)"*, which is the behaviour this amendment removes.

**Scope: the 448 `Concept` and `Reference` documents.** The thirteen bundle-root `index.md` files are outside Level 3, as they are outside every other figure this table reports. They are already a disclosed deviation (§1.1) and a candidate for simplification rather than for four more keys, and they do not agree among themselves on `type:` — five say `Bundle`, five `Collection`, two `Index`, one `BundleIndex` — so a trust family applied to them would produce metadata no consumer could query. Sub-directory indexes carry no frontmatter at all (§3.4) and are out by construction.

**What Level 3 gates, and what it only reports.** The four families above are the gate. Everything else is reported and never scored, on the same principle as the escaping-link and `related:` disclosures: a missing `generated.by` (base §5.2 makes it REQUIRED), an `at` that is not an ISO 8601 datetime, a `sources` entry with no `resource` (base §5.1 makes it REQUIRED), a footnote label matching no `sources[].id`, and an `okf_profile` value that is not this profile's. **Footnotes are deliberately not gated:** §2.5 attributes a claim *where a body claim rests on a specific source*, so a document with no such claim is conformant without one, and gating on them would impose a rule this section does not state.

**`verified` ships as a bare mapping.** Base §5.2 defines `verified` as a list of `{ by, at }` events and requires consumers to treat a bare mapping as a one-element list. Both forms are conformant; this profile writes the bare mapping, because this corpus records one human confirmation per document and a single-element list is ceremony. A document with genuinely independent checks may use the list form.

**`timestamp` is retained at Level 3, and frozen.** Base §13.1 supersedes `timestamp` with `generated.at` and permits a consumer to fall back to the legacy key when `generated` is absent, so nothing requires its removal. This profile keeps it, for the same reason §2.5 keeps the `## Citations` body sections when adopting `sources`: base §13.1 supersedes both mechanisms in one clause with identical permissive language, and this profile has already ruled that adoption is additive. It is also the corpus's only record of each document's real last content change, and `generated.at` is derived **from** it; deleting the source after deriving from it would remove the only way to audit the derivation.

**It is deliberately not reformatted.** 436 of the 448 documents carry a date-only `timestamp` and the remaining twelve, all in `cosmology-creation/references/`, carry ISO datetimes. Rewriting the 436 into datetimes would invent a time of day that was never recorded. The date-only values stand as written; `generated.at` is where the ISO form lives. **The 436 close by supersession, not as a deferred defect.** `okf_validate.py` reports them at INFO and will continue to.

**Verifier identity.** This profile's human verifier actor is `human:sanjay@dharmaokf.foundation`. The domain-qualified form is used deliberately: these documents are intended for third-party ingestion and citation, and a bare local identifier would be permanently ambiguous outside this repository.

---

## 6. Provenance of the `not:` field

Recorded to the standard this project applies to error genealogies elsewhere (`GENEALOGIES.md`): named source, date, chain, and evidence a reader can verify without trusting this document.

### The sequence

The `not:` field with its `term` / `why` / `instead` structure, and the accompanying `**Not:**` body-echo convention, were defined in this project's canonical concept template on **2026-06-24** and published in the `dharma-foundation` bundle on **2026-06-18** (structured form ratified 2026-06-24).

### The evidence upstream

`not:` is **not part of the base specification** and appears nowhere in `SPEC.md`. It appears in upstream's sample bundle, in two independent places.

**1. The commit message.** Commit [`780fe9d30b5bbca8931256edf1d0290d6bda5462`](https://github.com/GoogleCloudPlatform/knowledge-catalog/commit/780fe9d30b5bbca8931256edf1d0290d6bda5462), 2026-07-24, describes the new `acme_retail` bundle verbatim as:

> Structured to match conventions observed in public OKF bundles (kebab-case markdown filenames, top-level domain dirs, **dharma-style not: field on gross-margin**, saschb2b-style # Cited by on policy references).

**2. The file itself.** `okf/bundles/acme_retail/metrics/gross-margin.md` carries the full three-key structure and the body echo:

    not:
      - term: "revenue minus product cost only"
        why: "that is the pre-FY2026 definition (see gross-margin-legacy)…"
        instead: "revenue minus full COGS (product cost + inbound fulfillment + …)"

### Why this cites a commit hash rather than a pull request

**Verified 2026-08-05:** commit `780fe9d` is served by multiple independent repositories — confirmed at `GoogleCloudPlatform/knowledge-catalog`, `inematds/okf`, and `Kosaki-1AE/KQI`. Repositories in a GitHub fork network share a git object store, so a content-addressed hash resolves at any member. If the origin repository were renamed, relocated or deleted, the object would persist.

A pull-request URL does not. Upstream's own `toolbox/mdcode/demo/README.md` already references the format as `github.com/google/okf`, a repository that does not presently resolve — so a relocation appears to be contemplated. Were it to happen, a `/pull/227` link would break while the hash would not. **Cite the hash.**

### What this note does and does not claim

It records a sequence and points at verifiable artifacts. It asserts **no ownership of the field, no priority claim requiring anyone's acknowledgement, and no obligation on any party.** `not:` is offered as a profile extension that any producer may adopt freely, and this project would welcome its standardization in a future base revision.

---

## 7. Versioning

Four independent axes. Conflating them has caused real confusion in this project's history and the distinction is load-bearing.

| Axis | Key | Meaning |
|---|---|---|
| Base format | `okf_version: "0.2"` | The **upstream** specification version this document targets, at the commit pinned above. Not a Dharma-OKF version. |
| Profile | `okf_profile: "dharma-okf/1.0"` | This profile's version. |
| Bundle content | `bundle_version` | A bundle's content revision. Patch-bumped on enrichment; see `VERSIONING.md`. |
| Release | git tag (`bundle/sankhya-darshana/v0.13.3`; legacy `v0.13.0`) | An immutable snapshot of the **whole repository** at a publication event. `main` is the living vocabulary; tags are frozen. **No tag isolates one bundle's files — see §7.1.** |

### 7.1 What a release tag does and does not identify — disclosed

Earlier revisions of this document described a release tag as a *"per-bundle immutable snapshot."* **Measured against the remote, that is not what the tags are, and the description is withdrawn.**

Tags here mark repository-wide publication events. When one commit published or enriched several bundles at once, several tags were applied to that single commit. **The 29 legacy tags resolve to 18 distinct commits; 16 of the 29 share just 5 commits:**

| Commit | Tags |
|---|---|
| `fd71535` | `v0.1.2` · `v0.3.1` · `v0.4.1` · `v0.5.1` · `v0.7.1` |
| `e5cc501` | `v0.1.3` · `v0.2.1` · `v0.3.2` |
| `183effd` | `v0.4.2` · `v0.5.2` · `v0.6.1` |
| `e90f60c` | `v0.6.0` · `v0.7.0` · `v0.8.0` |
| `3a6d595` | `v0.7.2` · `v0.8.1` |

Two consequences a consumer must know:

1. **A tag alone does not identify a bundle.** `v0.5.2` is the same git object as `v0.4.2` and `v0.6.1`. A citation reading "Dharma-OKF v0.5.2" is ambiguous unless the bundle is named alongside it.
2. **Diffing two tags can return nothing.** `git diff v0.7.0 v0.8.0` is empty — they are the same commit. `VERSIONING.md` carried exactly that command as its worked example for comparing releases; it has been corrected.

**These tags are not being repaired.** `VERSIONING.md` rule 4 states that tags never move, and rewriting sixteen published tags to fix a naming defect would break the one guarantee the contract actually makes. The defect is disclosed, the citation guidance is corrected to lead with the commit SHA, and the naming scheme changes going forward.

**Forward scheme — in force from 2026-09-07.** Per-bundle tags are namespaced — `bundle/<name>/vX.Y.Z` — so a tag names exactly one bundle and cannot collide. Repository-wide milestones keep the bare `vX.Y.Z` form. Legacy tags stay exactly as they are and remain valid citations when paired with a bundle name.

The scheme's first thirteen tags were cut at `17fd5da` at the close of the 2026-09 normalization wave, one per bundle, each at that bundle's `bundle_version`: `bundle/dharma-foundation/v0.1.4`, `bundle/yoga-darshana/v0.2.2`, `bundle/vedanta-epistemology/v0.3.3`, `bundle/bhakti-marga/v0.4.3`, `bundle/dharmic-ethics/v0.5.3`, `bundle/upanishadic-core/v0.6.2`, `bundle/cosmology-creation/v0.7.3`, `bundle/shakta-darshana/v0.8.2`, `bundle/nyaya-vaisheshika/v0.9.1`, `bundle/mimamsa-dharma/v0.10.1`, `bundle/ayurveda-consciousness/v0.11.1`, `bundle/jyotisha-kala/v0.12.1`, `bundle/sankhya-darshana/v0.13.3`. **The corpus now carries 42 tags resolving to 19 distinct commits.**

**What the scheme fixes, and what it does not.** Consequence 1 above is repaired going forward: a namespaced tag identifies a bundle without help. Consequence 2 is not, and the disclosure stands. These thirteen tags also share a commit — by construction this time, since one wave closed across every bundle at once — so `git diff bundle/yoga-darshana/v0.2.2 bundle/bhakti-marga/v0.4.3` is empty, and checking out any of them yields the whole corpus rather than one bundle. A tag here has never been a per-bundle artifact and still is not. It is now a per-bundle *name* for a repository-wide state.

**How to cite this corpus.** Bundle name **and** commit SHA. The SHA is unambiguous across both schemes; a tag is not. See `VERSIONING.md` §Guidance for Consumers.

**Re-pinning the base.** Moving to a newer base revision is a deliberate, dated decision recorded in `CHANGELOG.md` — never automatic, and never a silent follow of `main`. A base minor bump does not oblige a profile revision; a profile revision does not oblige a base re-pin.

### Re-pinning log

| ID | Date | From → To | Reason |
|---|---|---|---|
| **RP-002** | 2026-09-06 | `GoogleCloudPlatform/knowledge-catalog@3fcbb9f` → [`GoogleCloudPlatform/open-knowledge-format@ad30107`](https://github.com/GoogleCloudPlatform/open-knowledge-format/commit/ad30107c31c06aec8a7d5636e0d1058118604e6f) | **Upstream relocated the specification.** OKF moved to a dedicated repository on 2026-08-14; on 2026-08-21 the former location was declared a frozen snapshot, no longer maintained. Specification delta across the move is confined to a single change: every timestamp-valued key is stated as an ISO 8601 datetime with an explicit UTC offset (upstream `62432a0`). Verified `diff 3fcbb9f:okf/SPEC.md → ad30107:SPEC.md` = 19 removed / 22 added lines, all of it that change. §6 link forms, §11 conformance, and the type system are unchanged. Assessed as **descriptive, not normative**: the accompanying “not conformant” prose and the §11 consumer MUST were both removed upstream before publication. No behavioural effect on this corpus, which uses no `stale_after`, `usage_window`, or `last_modified`. No profile rule is affected; no bundle requires revision. |
| **RP-001** | 2026-08-05 | `780fe9d` → [`3fcbb9f`](https://github.com/GoogleCloudPlatform/knowledge-catalog/commit/3fcbb9f828c2f23d109c855ee403c3a4c81f3a96) | Upstream removed "(Draft)" from the OKF v0.2 version line. Specification text otherwise unchanged — a one-line reclassification from provisional to final. Verified: `git diff 780fe9d..3fcbb9f -- okf/SPEC.md` is that single line. No profile rule is affected; no bundle requires revision. |

**Provenance note on RP-002 — a downgrade, recorded.** §6 argues that `780fe9d` persists independently of its origin because fork-network members share a git object store. **That argument does not transfer.** `open-knowledge-format` is a fresh repository with its own root commit (`81f3689`, 2026-08-14) and six commits total; it is not a fork of `knowledge-catalog`, and neither repository can resolve the other's objects — verified by `git cat-file` in both directions. The new pin is therefore held in one place, not many. This is a genuine reduction in citation durability and is accepted rather than glossed: the alternative is pinning to a location its own maintainers have declared unmaintained.

**Upstream state at RP-002.** HEAD `ad30107` has not moved since 2026-08-21. Upstream issue [#201](https://github.com/GoogleCloudPlatform/knowledge-catalog/issues/201) — the viewer's handling of the very link form §6 recommends — remains **open and unanswered** after seven weeks, and `_extract_links` is **byte-identical** in the new repository. **The §3.1 divergence therefore stands, now verified against the canonical codebase rather than a frozen one.**

**Upstream state at RP-001.** Two further commits exist on upstream `main` (`599a240`, `930b65f`, both 2026-08-04), confined to `toolbox/mdcode` — Semantic Model IR and BigQuery property-graph DDL. Neither touches `okf/SPEC.md` nor the reference viewer, so the §3.1 link-handling divergence stands unresolved as of this pin.

**Watch item — fired 2026-09-06.** This section previously recorded that upstream referenced the format as `github.com/google/okf`, a repository that did not then resolve, and pre-committed the response: *"if the base specification relocates, the citation in this document is updated as a §7 re-pinning decision."*

It relocated. `GoogleCloudPlatform/open-knowledge-format` was created 2026-08-14; on 2026-08-21 upstream's `okf/README.md` declared the former location **"a frozen snapshot, no longer maintained"** and directed readers to file issues and pull requests at the new repository. The citation is updated as **RP-002**, above.

---

## 8. Validation

Profile conformance is machine-checkable, not merely asserted. A profile whose rules cannot be tested is a preference.

`okf/tools/okf_validate.py` **is** that two-layer checker, as of 2026-09-06. It reports **base conformance** (§1) and **profile conformance** (§5 levels 0–3) separately, so a consumer can tell "this is not OKF" from "this is OKF but not this profile."

```bash
python3 okf/tools/okf_validate.py <bundle>                      # Layer 1 — base only
python3 okf/tools/okf_validate.py okf --corpus --profile        # Layer 2 — the §5 table
python3 okf/tools/okf_validate.py okf --corpus --profile-strict --require-level 2
python3 okf/tools/okf_validate.py okf --corpus --json report.json
```

**The layers are deliberately independent.** Layer 1's behaviour is unchanged by the addition of Layer 2 — a bundle that fails every profile rule still exits 0 on a base run, because base conformance is a separate question and this document's whole architecture depends on the two not being conflated.

**Three rules Layer 1 does not carry**, each enforcing a §3 requirement that was previously unenforced: link **form** (§3.1), citation **integrity** — bracket-only `[x.md]` and bare-path forms that render as literal text and produce no graph edge — and `index.md` **presence** (§3.4). Their absence is why §3.1 and §3.4 were, by this section's own standard, preferences rather than rules until this revision.

`okf/tests/test_profile_layer.py` locks every figure in §5 against the corpus, so the table cannot drift without a test failing.

> **That sentence was false for the Level 3 row until 2026-09-10, and it was this document that said it.** The row was a constant, and the two tests covering it asserted the constant rather than the corpus, so nothing could have failed whatever the documents carried. Both are replaced, and four tests now build synthetic bundles and assert Level 3 is *reached* — a check that has only ever returned False cannot be told apart from a literal, which is how the original defect survived a full audit.

Base consumers need none of this. A bundle that fails every profile rule in §3 is still a conformant OKF bundle under base §11, and will still load, render, and be useful. That is the point of profiling rather than forking.

---

## 9. For consumers

- **If you consume plain OKF:** ignore this document. The bundles are base-conformant; unknown keys are safe to skip per base §4.1, and the body prose carries the same content.
- **If you want the anti-mistranslation constraints:** read `not:` from frontmatter and apply it as a negative filter or prompt constraint. `INTEGRATION.md` has worked patterns.
- **If you are building a profile of your own:** this document's shape — conformance claim, extensions, stricter rules, declinations, coverage table — is freely reusable. The corpus is CC BY-SA 4.0.

---

*Dharma OKF Foundation · profile `dharma-okf/1.0` · base OKF v0.2 @ `ad30107` · re-pinned 2026-09-06 (RP-002)*
