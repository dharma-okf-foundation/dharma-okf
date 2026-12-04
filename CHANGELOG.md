# CHANGELOG — Dharma-OKF

In-place change waves on `main`, newest first, per the contract in [VERSIONING.md](VERSIONING.md). Release tags remain immutable snapshots; this log covers what changes between them.

## 2026-12-04 — `dharma-foundation` 0.1.6: human-verified, the eleventh bundle at Level 3

**The human verifier reviewed all 42 `dharma-foundation` documents and recorded `verified:` on each. `verified(human:)` moves 318/448 → 360/448; Level 3 moves 10/13 → 11/13.** Released as `bundle/dharma-foundation/v0.1.6`.

### Before the review

A pre-read check of every file a reader sees, including the three index files, ran before the review page was published. With the verifier's approval its findings were corrected in a text-only commit, `37b0cf6` (VERSIONING.md change type 1):
- statements that contradicted the bundle's own files: sound and meaning are one at *paśyantī*, not *madhyamā* (`shabda.md`, as its own table gives it); Ahaṃkāra is the second evolute of Prakṛti, after Mahat (`ahankara.md`); the *sādhana-catuṣṭaya* has four parts (`viveka.md`); Sāṃkhya counts 25 tattvas (`samkhya-karika.md`) and Prakṛti has 23 evolutes (`prakriti.md`); āsana is one of the eight limbs (`yoga.md`); a heading no longer points to a figure the file lacks (`jiva.md`); *Talātala* (`loka.md`); Kaṭha Upaniṣad 1.3.3–4 (`atman.md`);
- diacritics restored (*Sat-Cit-Ānanda*, *Śakti*, *Aṣṭāṅga*, *Sañcita*, *Kriyamāṇa*, *Mahat*, *Śrīmad*, *yogaś citta-vṛtti-nirodhaḥ* and others) and five `reception_note` fields put in IAST;
- the titles Ahaṃkāra, Citta and Cakra are now in IAST in the documents and the index files; file names, tags, ids and link targets are unchanged, and quoted modern forms ("chakra energy", Leadbeater's *The Chakras*, the G2 genealogy title) are kept;
- the 25 Concepts carry `iast:` and `devanagari:` and the `# Title — देवनागरी` heading, as in the other twelve bundles.

### The review

Each of the 25 Concepts and 17 References was read against its text at `37b0cf6`, using the same blob-bound procedure as the ten releases before it. Confirmations ran between 13:28 and 13:49 (−05:00) on 2026-12-04. The review returned no change requests.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. The check passed on 42 of 42 at the first run.

### What changed

| File | Substance |
|---|---|
| `okf/dharma-foundation/**` (42) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.1.5 → 0.1.6 |
| `okf/dharma-foundation/index.md` | `bundle_version` 0.1.6 |
| `PROFILE.md` | §5 Level 3 row **11 / 13**, from the checker; a paragraph recording the eleventh bundle closed; the note above the table reads 11/13 |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `dharma-foundation`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.1.6; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `dharma-foundation` ✓ at every level, **L3 11/13**, trust line `verified(human:) 360/448 · required set 360/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other two bundles (`upanishadic-core`, `vedanta-epistemology`) wait only for their human review.

## 2026-12-01 — `shakta-darshana` 0.8.3: human-verified, the tenth bundle at Level 3

**The human verifier reviewed all 38 `shakta-darshana` documents and recorded `verified:` on each. `verified(human:)` moves 280/448 → 318/448; Level 3 moves 9/13 → 10/13.** Released as `bundle/shakta-darshana/v0.8.3`.

### Before the review

A pre-read check of every file a reader sees, including the three index files, ran before the review page was published. With the verifier's approval its findings were corrected in a text-only commit, `e68cf81` (VERSIONING.md change type 1):
- `concepts/index.md` is now grouped in the five tiers of the root index, and its lines are rebuilt from each file's own `description:`, which restores five lost opening quotation marks;
- `shattrimshat-tattva.md`: *puruṣa* is the 12th tattva, not the 13th;
- *satkāryavāda* is cited to `sankhya-darshana` v0.13 and *avidyā* to `vedanta-epistemology` v0.3 (in `shattrimshat-tattva.md`, `maya-shakta.md` and the root index's Cross-Bundle Warning 1); two pointers to wiki pages outside the repository were removed or redirected to `sankhya-darshana`;
- Devī-Bhāgavata Purāṇa 7.28 is described as the Durgama battle, in which Kālikā, Tāriṇī, Bhairavī, Bagalā and Chinnamastā emerge from the one Devī (`dasha-mahavidya.md`, `devi-bhagavata-purana.md`); Raktabīja is cited to Devī Māhātmya chapter 8 (`kali.md`, `devi-mahatmya.md`);
- diacritics restored (*pañca-kośa*, *prakāśa-vimarśa*, *Sapta-Mātṛkā*, *Sāṃkhya*, *sat-cit-ānanda*, *ahaṃ* and others);
- Cross-Bundle Warning 6 names the source school of the 25 tattvas, `sankhya-darshana` (v0.13).

### The review

Each of the 26 Concepts and 12 References was read in full against its text at `e68cf81`, using the same blob-bound procedure as the nine releases before it. Confirmations ran from 19:52 on 2026-11-30 to 12:34 on 2026-12-01 (−05:00). The review returned no change requests.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. The check passed on 38 of 38 at the first run.

### What changed

| File | Substance |
|---|---|
| `okf/shakta-darshana/**` (38) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.8.2 → 0.8.3 |
| `okf/shakta-darshana/index.md` | `bundle_version` 0.8.3 |
| `PROFILE.md` | §5 Level 3 row **10 / 13**, from the checker; a paragraph recording the tenth bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `shakta-darshana`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.8.3; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `shakta-darshana` ✓ at every level, **L3 10/13**, trust line `verified(human:) 318/448 · required set 318/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other three bundles (`dharma-foundation`, `vedanta-epistemology`, `upanishadic-core`) wait only for their human review.

## 2026-11-30 — `cosmology-creation` 0.7.4: human-verified, the ninth bundle at Level 3

**The human verifier reviewed all 38 `cosmology-creation` documents and recorded `verified:` on each. `verified(human:)` moves 242/448 → 280/448; Level 3 moves 8/13 → 9/13.** Released as `bundle/cosmology-creation/v0.7.4`.

### Before the review

A pre-read check of every file a reader sees, including the three index files, ran before the review page was published. With the verifier's approval its findings were corrected in a text-only commit, `34c6a30` (VERSIONING.md change type 1):
- twelve cross-references named the wrong version of another bundle: `yoga-darshana` is v0.2, `upanishadic-core` v0.6, `bhakti-marga` v0.4 (in `trigunas-cosmological.md`, `maya-cosmological.md`, `lila-cosmological.md`, `concepts/index.md` and `index.md`);
- the root index's key-number row for the Brahmā-year now reads 360 days and nights (720 Kalpas), as in the concept text;
- *Chaturdaśa* for *Caturdaśa* in `sapta-loka.md` and `concepts/index.md`, six places;
- the twelve reference descriptions, their index lines and three `reception_note` fields are now in IAST;
- Cross-Bundle Warning 3 names the source school of the tattva ladder, `sankhya-darshana` (v0.13);
- a fifth deduplication note, Śakti at two levels (`shakta-darshana` v0.8 and this bundle), was added to the root index.

### The review

Each of the 26 Concepts and 12 References was read in full against its text at `34c6a30`, using the same blob-bound procedure as the eight releases before it. Confirmations ran between 12:10 and 17:54 (−05:00) on 2026-11-30. The review returned no change requests.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. The first check passed on 37 of 38: in `sthiti.md` the block had been pasted after `timestamp:` rather than after `okf_profile:`. The verifier moved it; the move also took the neighbouring `okf_version: "0.2"` line, which tooling put back unchanged in its place. The recheck passed on 38 of 38.

### What changed

| File | Substance |
|---|---|
| `okf/cosmology-creation/**` (38) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.7.3 → 0.7.4 |
| `okf/cosmology-creation/index.md` | `bundle_version` 0.7.4; the heading, release-tag line and footer name v0.7.4 |
| `PROFILE.md` | §5 Level 3 row **9 / 13**, from the checker; a paragraph recording the ninth bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `cosmology-creation`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.7.4; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `cosmology-creation` ✓ at every level, **L3 9/13**, trust line `verified(human:) 280/448 · required set 280/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other four bundles (`dharma-foundation`, `vedanta-epistemology`, `upanishadic-core`, `shakta-darshana`) wait only for their human review.

## 2026-11-30 — `nyaya-vaisheshika` 0.9.2: human-verified, the eighth bundle at Level 3

**The human verifier reviewed all 37 `nyaya-vaisheshika` documents and recorded `verified:` on each. `verified(human:)` moves 205/448 → 242/448; Level 3 moves 7/13 → 8/13.** Released as `bundle/nyaya-vaisheshika/v0.9.2`.

### Before the review

A pre-read check of every file a reader sees, including the three index files, ran before the review page was published. With the verifier's approval its findings were corrected in a text-only commit, `e6a7204` (VERSIONING.md change type 1, `viz.html` regenerated):
- `paratah` for *parataḥ* (the visarga missing) in `pramanya.md`, `nyayamanjari.md`, `concepts/index.md` and `index.md`, seven places;
- the bundle-root index's Cross-Bundle Warnings 2 (guṇa vs triguṇa) and 5 (the Sāṃkhya tattvas) now name `sankhya-darshana` (v0.13), the source school, published after this bundle;
- `pramanya.md` gains a cross-bundle note naming svataḥ-prāmāṇya in its source school, `mimamsa-dharma` (v0.10);
- `references/index.md` is regrouped under Nyāya, Vaiśeṣika, and Late and synthesis, as in the bundle-root index; its old headings did not match their entries.

All 27 Devanagari headings were checked against their IAST and found correct.

### The review

Each of the 27 Concepts and 10 References was read in full against its text at `e6a7204`, using the same blob-bound procedure as the seven releases before it. Confirmations ran between 10:10 and 10:44 (−05:00) on 2026-11-30. The review returned no change requests.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. The first check passed on 36 of 37: `tarka.md` held an empty line where its block belonged. The verifier pasted the block, and the recheck passed on 37 of 37.

### What changed

| File | Substance |
|---|---|
| `okf/nyaya-vaisheshika/**` (37) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.9.1 → 0.9.2 |
| `okf/nyaya-vaisheshika/index.md` | `bundle_version` 0.9.2 and the release mention |
| `PROFILE.md` | §5 Level 3 row **8 / 13**, from the checker; a paragraph recording the eighth bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `nyaya-vaisheshika`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.9.2; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `nyaya-vaisheshika` ✓ at every level, **L3 8/13**, trust line `verified(human:) 242/448 · required set 242/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other five bundles wait only for their human review. Outside this bundle, `paratah` without the visarga remains once in `mimamsa-dharma/concepts/svatah-pramanya.md` (already verified) and nine times in `vedanta-epistemology`; they are left for those bundles' own reviews.

## 2026-11-28 — `jyotisha-kala` 0.12.2: human-verified, the seventh bundle at Level 3

**The human verifier reviewed all 34 `jyotisha-kala` documents and recorded `verified:` on each. `verified(human:)` moves 171/448 → 205/448; Level 3 moves 6/13 → 7/13.** Released as `bundle/jyotisha-kala/v0.12.2`.

### Before the review

A pre-read check of every file a reader sees found one content error. The bundle called the pañcāṅga *yoga* a "fifth" referent of the word while it names only three earlier senses: sādhana yoga (`dharma-foundation`), the darśana (`yoga-darshana`) and the horoscopic combinations. At the verifier's request it became "fourth" in `concepts/yoga-panchanga.md` and in the bundle-root index. The same text-only commit, `06252b2` (VERSIONING.md change type 1), gave the `ayurveda-consciousness` index its missing anusvāra: *saṃhitā*, *saṃhitās*.

All 26 Devanagari headings were checked against their IAST and found correct.

### The review

Each of the 26 Concepts and 8 References was read in full, using the same blob-bound procedure as the six releases before it. Confirmations ran between 17:20 and 19:35 (−05:00) on 2026-11-28. The review returned no change requests.

The block for `yoga-panchanga.md` had been confirmed on the text before the correction, and it was committed with `06252b2`. A confirmation binds to the text read, so `65502ac` took the block out again. The review page then showed the corrected text as a one-line Was/Now, and the verifier confirmed it and pasted a new block.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. The check passed on 34 of 34.

### What changed

| File | Substance |
|---|---|
| `okf/jyotisha-kala/**` (34) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.12.1 → 0.12.2 |
| `okf/jyotisha-kala/index.md` | `bundle_version` 0.12.2 and the release mention |
| `PROFILE.md` | §5 Level 3 row **7 / 13**, from the checker; a paragraph recording the seventh bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `jyotisha-kala`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.12.2; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `jyotisha-kala` ✓ at every level, **L3 7/13**, trust line `verified(human:) 205/448 · required set 205/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other six bundles wait only for their human review.

## 2026-11-28 — `ayurveda-consciousness` 0.11.2: human-verified, the sixth bundle at Level 3

**The human verifier reviewed all 34 `ayurveda-consciousness` documents and recorded `verified:` on each. `verified(human:)` moves 137/448 → 171/448; Level 3 moves 5/13 → 6/13.** Released as `bundle/ayurveda-consciousness/v0.11.2`.

### Before the review

A pre-read check of every file a reader sees, including the three index files, found three defects. They were corrected in a text-only commit, `0e26ef0` (VERSIONING.md change type 1, `viz.html` regenerated), before any document was confirmed:
- `prajñāpāradha` for *prajñāparādha* (the long ā on the wrong syllable) in `ayus.md`, `charaka-samhita.md` and `references/index.md`;
- `ones` for *one's* in `vikriti.md`, `prajnaparadha.md` and `concepts/index.md`;
- the bundle-root index's cross-bundle notes on prakṛti and the guṇas now name `sankhya-darshana` (v0.13), published after this bundle.

All 26 Devanagari headings were checked against their IAST and found correct.

### The review

Each of the 26 Concepts and 8 References was read in full against its text at `0e26ef0`, using the same blob-bound procedure as the five releases before it. Confirmations ran between 16:25 and 16:50 (−05:00) on 2026-11-28. The review returned no change requests.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. The first check passed on 33 of 34: `bhavaprakasha.md` carried the `at` of an earlier Confirm. The verifier corrected it by hand, and the recheck passed on 34 of 34.

### What changed

| File | Substance |
|---|---|
| `okf/ayurveda-consciousness/**` (34) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.11.1 → 0.11.2 |
| `okf/ayurveda-consciousness/index.md` | `bundle_version` 0.11.2 and the release mention |
| `PROFILE.md` | §5 Level 3 row **6 / 13**, from the checker; a paragraph recording the sixth bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `ayurveda-consciousness`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.11.2; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `ayurveda-consciousness` ✓ at every level, **L3 6/13**, trust line `verified(human:) 171/448 · required set 171/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other seven bundles wait only for their human review.

## 2026-11-28 — `yoga-darshana` 0.2.3: human-verified, the fifth bundle at Level 3

**The human verifier reviewed all 32 `yoga-darshana` documents and recorded `verified:` on each. `verified(human:)` moves 105/448 → 137/448; Level 3 moves 4/13 → 5/13.** Released as `bundle/yoga-darshana/v0.2.3`.

### The review

Each of the 26 Concepts and 6 References was read in full against its text at `c2d8744`, using the same blob-bound procedure as the four releases before it. Confirmations ran from 2026-11-27 13:30 to 2026-11-28 15:46 (−05:00). The bundle passed the apostrophe pre-flight before it was presented.

The review returned **one change request**. In `samprajnata-samadhi.md`, two Devanagari section headings had vowel-length errors: `साविर्तक` for Savitarka and `सावीचार` for Savicāra. The prefix *sa-* ("with") stays short before a consonant, and *vi-* is short in both words. The headings were corrected to `सवितर्क` and `सविचार` in a text-only commit, `29ef0bb` (VERSIONING.md change type 1, `viz.html` regenerated). The verifier then re-reviewed that document against its corrected text, shown with Was/Now lines, and confirmed it. No other file in the corpus carried either spelling.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. The first check passed on 30 of the 31 blocks pasted: `dvesha.md` carried the verifier address in different letter case. The verifier corrected it by hand, and the recheck passed on 32 of 32.

### What changed

| File | Substance |
|---|---|
| `okf/yoga-darshana/**` (32) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.2.2 → 0.2.3 |
| `okf/yoga-darshana/index.md` | `bundle_version` 0.2.3 and the two release mentions; three stale notes in the *Bundle Metadata* block corrected: `okf_schema` 0.1 → 0.2 (the bundle is on OKF v0.2), `primary_sources` adds the Bhagavad Gītā and Haṭha Yoga Pradīpikā (6 sources, matching `references/`), `related_bundles` adds `sankhya-darshana` v0.13 |
| `PROFILE.md` | §5 Level 3 row **5 / 13**, from the checker; a paragraph recording the fifth bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `yoga-darshana`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.2.3; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `yoga-darshana` ✓ at every level, **L3 5/13**, trust line `verified(human:) 137/448 · required set 137/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other eight bundles wait only for their human review.

## 2026-11-26 — `sankhya-darshana` 0.13.5: human-verified, the fourth bundle at Level 3

**The human verifier reviewed all 28 `sankhya-darshana` documents and recorded `verified:` on each. `verified(human:)` moves 77/448 → 105/448; Level 3 moves 3/13 → 4/13.** Released as `bundle/sankhya-darshana/v0.13.5`.

### The review

Each of the 20 Concepts and 8 References, including the Kapila Gītā Reference added at `6da6b27`, was read in full against its text at `76188f3`, using the same blob-bound procedure as the three releases before it. Confirmations ran between 18:29 and 20:55 (−05:00) on 2026-11-26. The review returned no change requests, and the bundle passed the apostrophe pre-flight before it was presented.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. The first check passed on 26 of 28. `bhagavad-gita-ch13.md` carried the `at` of an earlier Confirm, and `samkhya-tattva-kaumudi.md` carried a second block. The verifier corrected both by hand, and the recheck passed on 28 of 28.

### What changed

| File | Substance |
|---|---|
| `okf/sankhya-darshana/**` (28) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.13.4 → 0.13.5 |
| `okf/sankhya-darshana/index.md` | `bundle_version` 0.13.5 and the release mention; two stale notes corrected: `reference_count` 7 → 8 (the Kapila Gītā Reference), and the *Queued Next* line naming a v0.14 that is not decided, replaced by a release line |
| `PROFILE.md` | §5 Level 3 row **4 / 13**, from the checker; a paragraph recording the fourth bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `sankhya-darshana`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.13.5; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `sankhya-darshana` ✓ at every level, **L3 4/13**, trust line `verified(human:) 105/448 · required set 105/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other nine bundles wait only for their human review.

## 2026-11-26 — `bhakti-marga` 0.4.4: human-verified, the third bundle at Level 3

**The human verifier reviewed all 24 `bhakti-marga` documents and recorded `verified:` on each. `verified(human:)` moves 53/448 → 77/448; Level 3 moves 2/13 → 3/13.** Released as `bundle/bhakti-marga/v0.4.4`.

### The review

Each of the 15 Concepts and 9 References was read in full against its text at `6da6b27`, using the same blob-bound procedure as the two releases before it. Confirmations ran between 16:50 and 17:21 (−05:00) on 2026-11-26. The review returned no change requests, and the bundle passed the apostrophe pre-flight before it was presented.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling checked that every block's `by` and `at` equal the recorded decision, that every file is its reviewed text plus exactly those three lines, and that no line ending or byte-order mark changed. All 24 passed the first time.

### What changed

| File | Substance |
|---|---|
| `okf/bhakti-marga/**` (24) | `verified:` block after `okf_profile:`, 3 lines each, by the verifier. `bundle_version` 0.4.3 → 0.4.4 |
| `okf/bhakti-marga/index.md` | `bundle_version` 0.4.4 and the two release mentions |
| `PROFILE.md` | §5 Level 3 row **3 / 13**, from the checker; a paragraph recording the third bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `bhakti-marga`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.4.4; the new tag listed |

### Proved, not argued

`okf_validate --corpus --profile`: `bhakti-marga` ✓ at every level, **L3 3/13**, trust line `verified(human:) 77/448 · required set 77/448` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen · `pytest okf/tests` **199 passed**.

### Not in this release

The other ten bundles wait only for their human review.

## 2026-11-26 — `dharma-foundation` 0.1.5, `sankhya-darshana` 0.13.4: citations for the last four Concepts

**`sources` now on 310 of 310 Concepts (was 306). Six new `type: Reference` documents take the corpus from 442 to 448 documents. Eleven bundles now wait on `verified (human:)` alone.** Level 3 stays at 2/13, because §3.3 leaves `verified` to the human verifier.

### Why References, not inferred sources

A `sources` list is derived only from body links into `references/` (§2.5). The four Concepts already named their primary texts in `## Citations`, but as plain text, because no Reference document existed to link to. Each named text now has one, and each citation links to it. Nothing was inferred, and no citation was added that the Concept did not already make. Modern secondary works (Malhotra, Woodroffe, Aurobindo) stay as plain-text citations: in this corpus a Reference is a primary text.

### What changed

| File | Substance |
|---|---|
| `dharma-foundation/references/` (5 new) | `maheshvara-sutras`, `sat-cakra-nirupana`, `siva-samhita`, `vishnu-purana`, `bhagavata-purana` |
| `sankhya-darshana/references/kapila-gita.md` (new) | Bhāgavata Purāṇa 3.25-33 |
| `akshara.md` | Citation linked, and relabelled: it read "Śiva Sūtras (Māheśvara Sūtras)", which joins two different texts. The phoneme list that opens Pāṇini's grammar is the Māheśvara Sūtras; the Śiva Sūtras of Vasugupta are a Kashmir Śaiva text. The citation now names the first and says it is not the second. |
| `chakra.md`, `loka.md` | Two citations each linked; `sources:` added |
| `sesvara-samkhya.md` | Citation linked; `sources:` added. The chapter range corrected from 3.24-33 to 3.25-33: chapter 24 narrates Kapila's birth, and the dialogue with Devahūti runs from 25 to 33. **The concept-lock's deferral stands.** The Reference identifies the text and does not treat the Seśvara strand. |
| both `references/index.md` | Entries for the new documents; `sankhya-darshana`'s count goes from 7 to 8 |
| all documents of both bundles + root indexes | `bundle_version` 0.1.4 → 0.1.5 and 0.13.3 → 0.13.4 (VERSIONING.md rule 2) |
| both `viz.html` | Regenerated |
| `PROFILE.md` | §1 and §5 corpus figures; a paragraph recording `sources` closed |
| `okf/tests/test_profile_layer.py` | Corpus 448 / 138 References; relative links 1501 → 1507; bundle versions; the trust total read from `EXPECTED_CORPUS`, not typed |
| `README.md`, `CLAUDE.md`, `NOTICE` | Counts |

The new References are not `verified:`. Each will be read with its bundle when that bundle is reviewed.

## 2026-11-26 — `mimamsa-dharma` 0.10.2: human-verified, the second bundle at Level 3

**The human verifier reviewed all 32 `mimamsa-dharma` documents and recorded `verified:` on each. `verified(human:)` moves 21/442 → 53/442; Level 3 moves 1/13 → 2/13.** Released as `bundle/mimamsa-dharma/v0.10.2`.

### The review

Each of the 25 Concepts and 7 References was read in full: frontmatter, `not:` entries with their reasons, body and citations. The review used the same blob-bound procedure as `dharmic-ethics` 0.5.4, and confirmations ran between 07:55 and 16:15 (−05:00) on 2026-11-26.

The first pass at `a69da37` returned seven "needs changes" notes. All seven named one defect, over-escaped apostrophes, which was corrected at `f5f2f53` (entry below). Every confirmation on a file the correction changed no longer matched its blob, so it was set aside and made again against the corrected text. The four documents the correction did not touch (`arthavada`, `codana`, `dharma`, `nisedha`) kept their confirmations, because their blobs are identical at both commits. All 32 decisions are therefore bound to the text as it stands at `f5f2f53`.

Each block was **pasted by the verifier**, not written by tooling (§3.3). Tooling only checked three things: every block's `by` and `at` equal the recorded decision; every file is the text at `f5f2f53` plus exactly those three lines; and no line ending or byte-order mark changed. On the first check, one `at` (`sastra-dipika`) carried the time of an earlier confirmation, and the verifier corrected it before anything else was done.

### What changed

| File | Substance |
|---|---|
| `okf/mimamsa-dharma/**` (32) | `verified:` block after `okf_profile:`, 3 lines each, written by the verifier. `bundle_version` 0.10.1 → 0.10.2 |
| `okf/mimamsa-dharma/index.md` | `bundle_version` 0.10.2 and the release line. The closing note, which still read "staged for owner spot-check; nothing … uploaded" four months after publication, now records the publication and this release. It no longer points at a planning file outside the repository. |
| `PROFILE.md` | §5 Level 3 row **2 / 13**, from the checker; a paragraph recording the second bundle closed |
| `okf/tests/test_profile_layer.py` | `VERIFIED_BUNDLES` adds `mimamsa-dharma`; `EXPECTED_LEVELS` and the bundle-version map updated. The gate's logic is unchanged |
| `README.md`, `VERSIONING.md` | Bundle row at 0.10.2; the new tag listed |

### Proved, not argued

- `okf_validate --corpus --profile`: `mimamsa-dharma` passes at every level, **L3 2/13**. The trust figures are `verified(human:) 53/442` and `required set 53/442`.
- `okf_validate --strict`: **0 fail / 0 warn** on all thirteen bundles.
- `okf_viz.py --check`: **current** on all thirteen.
- `pytest okf/tests`: **199 passed**.

### Not in this release

The other eleven bundles: nine wait only for their human review. `dharma-foundation` and `sankhya-darshana` also wait for a citation on 3 Concepts and 1 Concept respectively.

## 2026-11-26 — `mimamsa-dharma`: over-escaped apostrophes corrected

**Correction (VERSIONING.md, change type 1). No `bundle_version` change; the bundle stays at 0.10.1.** The verifier found the defect during the human review of `mimamsa-dharma` ("edit conductor''s to conductor's"). A corpus scan then showed how far it went.

Since the bundle was added (`d7f85d3`), every apostrophe in it had been escaped one time too many. Readers saw `conductor''s` in the body. In single-quoted YAML values, `injunction''''s` parsed to `injunction''s`. The bundle's two directory indexes also repeated the descriptions with `''''`.

- **Fixed:** 104 places in 28 Markdown files: 20 Concepts, 5 References, the bundle `index.md` and the two directory indexes. `viz.html` was regenerated.
- **Text only:** the diff changes apostrophes and nothing else. Each file's parsed frontmatter equals its old value with `''` read as `'`.
- **Other bundles:** the other 12 had none of this.
- **Review tooling:** it now refuses to present a bundle that shows the reader a doubled apostrophe.

## 2026-11-25 — `dharmic-ethics` 0.5.4: human-verified, the first bundle at Level 3

**The human verifier reviewed all 21 `dharmic-ethics` documents and recorded `verified:` on each. `verified(human:)` moves 0/442 → 21/442; Level 3 moves 0/13 → 1/13.** Released as `bundle/dharmic-ethics/v0.5.4`.

### The review

Each of the 15 Concepts and 6 References was read in full against its text as published at `7c78a6a` — frontmatter, `not:` entries with their reasons, body, citations — and confirmed between 19:06 and 20:15 (−05:00) on 2026-11-25. Each decision was recorded bound to the git blob of the file reviewed, so a later edit to the text cannot inherit the confirmation.

Each block was **pasted by the verifier**, not written by tooling (§3.3):

```yaml
verified:
  by: human:sanjay@dharmaokf.foundation
  at: 2026-11-25T19:06:22-05:00      # per document, the time of that review
```

Tooling only checked: every block's `by` and `at` equal the recorded decision, every file is byte-identical to its reviewed text apart from the three lines, and no line ending or byte-order mark changed. One `at` carried the previous document's time on the first check; the verifier corrected it before anything else was done.

### What changed

| File | Substance |
|---|---|
| `okf/dharmic-ethics/**` (21) | `verified:` block after `okf_profile:` — 3 lines each, by the verifier. `bundle_version` 0.5.3 → 0.5.4 |
| `okf/dharmic-ethics/index.md` | `bundle_version` 0.5.4 and the two release mentions |
| `PROFILE.md` | §5 Level 3 row **1 / 13**, from the checker; a paragraph recording the first bundle closed |
| `okf/tests/test_profile_layer.py` | Level 3 gate rewritten (below); `EXPECTED_LEVELS` and the bundle-version map updated |
| `README.md`, `VERSIONING.md` | Bundle row at 0.5.4; the new tag listed |

### The gate, rewritten rather than loosened

`test_level_3_is_measured_against_the_corpus` held §3.3 with `has_verified == 0` — correct for as long as no human had verified anything, and wrong the moment one did. Deleting that assertion would have left nothing between a mechanical wave and an unauthorised `verified:` block. It is replaced by **`VERIFIED_BUNDLES`**, a declared set changed only in a commit that releases a verifier's review, plus measurements: `verified:` outside the set fails; an actor other than the profile's `human:` verifier fails; a declared bundle with any unverified document fails; the checker's `verified` count must equal a count re-derived from the files; and Level 3 must hold exactly where a bundle names no failure. `test_profile_strict_fails_at_level_3_and_says_why` now compares the printed `verified(human:)` figure with that re-derived count instead of the literal `0/442`.

Proved both ways in scratch copies: unchanged tree **passes**; a `verified:` block added to one `yoga-darshana` Concept **fails**; one `dharmic-ethics` actor changed to `process:nightly` **fails both tests**; one `dharmic-ethics` block removed **fails**.

### Proved, not argued

`okf_validate --corpus --profile`: `dharmic-ethics` ✓ at every level, **L3 1/13**, trust line `verified(human:) 21/442 · required set 21/442` · `okf_validate --strict` **0 fail / 0 warn** on all thirteen bundles · `okf_viz.py --check` **current** on all thirteen (`viz.html` embeds no frontmatter version or trust key) · `pytest okf/tests` **199 passed**.

### Not in this release

The other twelve bundles: ten wait only for their human review; `dharma-foundation` and `sankhya-darshana` also wait for a citation on 3 and 1 Concepts. Footnote attribution (§2.5) remains a later pass.

## 2026-11-24 — Level 3 machine families on the remaining twelve bundles

**`generated` and `okf_profile` now on 442 of 442 documents; `sources` on 306 of 310 Concepts. Level 3 reads 0/13 before and after — held closed by `verified`, as §3.3 requires. Eleven bundles now name `verified (human:)` as their only missing family.**

### What changed

| Commit | Substance |
|---|---|
| `a76c43b` | `generated:` and `okf_profile:` on the 421 documents of the twelve bundles that carried none; `sources:` on 291 of their 295 Concepts (693 entries). Frontmatter lines inserted after `okf_version:` only — 4,054 added, 0 removed. |
| this entry | `PROFILE.md` §5 Level 3 gap paragraph re-measured; this CHANGELOG entry, which `a76c43b` shipped without |

The method is the `dharmic-ethics` pilot's (2026-09-22), unchanged. `generated.by` is `guru/<YYYY-MM of the document's own timestamp>`, and `generated.at` derives from that `timestamp` — the twelve `cosmology-creation/references/` datetimes are used as written, the rest take the `00:00:00Z` floor. Neither is the run date. A Concept's `sources` lists the `references/` files its body already links to, in order of first link; nothing is drawn from `related:`, tags or `text_source`.

### Proved, not argued

Staged tree and published tree, byte-identical after push: `okf_validate --strict` **0 fail / 0 warn**, output identical to the baseline · `viz.html` byte-identical in all thirteen bundles · zero `verified:` lines anywhere · `pytest okf/tests` **199 passed** · clone-diff against the mirror empty both directions.

### Not in this wave

- **`verified:`** — on no document. Those 442 review events belong to the human verifier.
- **Four Concepts without `sources`** — `dharma-foundation/concepts/{akshara,chakra,loka}.md` and `sankhya-darshana/concepts/sesvara-samkhya.md` have no body link into `references/`. A citation is authored content, so it is not generated here. Those two bundles stay short of Level 3 until each cites a source.
- **`bundle_version` and tags** — unchanged. Each bundle is versioned and tagged when its human verification closes it, as `dharmic-ethics` will be.

## 2026-09-22 — Level 3 scoped to where it is meaningful; the `dharmic-ethics` pilot staged

**The Level 3 required set is now type-dependent: three trust families on every document, plus `sources` on `Concept` documents only. Level 3 reads 0/13 before and after — the amendment moves no published figure.**

### Why

Base §5.1 records what *"a **concept** derives from"*, and separates sources that point at another OKF document from *"external leaf sources [which] carry only their intrinsic signals"*. A `type: Reference` document is this corpus's leaf: all **761** linked citations point at one and none points onward. Requiring `sources` there asks a leaf to name a parent, and since **0 of 132** References record a published edition, the requirement could only be met by inventing one. Full reasoning in `PROFILE.md` §5.

The earlier reading of this constraint had concluded that Level 3 was blocked for every bundle. That was wrong in its premise, and the correction is recorded here rather than silently: base §5.1 names *"a path into a `references/` subdirectory"* as a conformant `resource`, and `PROFILE.md` §2.5's own worked example has always used exactly that form. Nothing had to be invented for the 310 `Concept` documents; their `sources` derive mechanically from citation links that were already written.

### What changed

| File | Substance |
|---|---|
| `PROFILE.md` | §5 Level 3 row narrowed; amendment note with the base-spec grounding and the measured experiment; §4.3 now names itself as the home for edition provenance |
| `okf/tools/okf_validate.py` | `TRUST_REQUIRED_BY_TYPE` replaces a single required set; `sources` is reported against its real denominator (Concepts) instead of all documents |
| `okf/tests/test_profile_layer.py` | Four tests. Three of them fail against the previous checker |

### Proved, not argued

Twenty-one `dharmic-ethics` documents were given the narrowed set in a scratch clone: the row stayed **0/13**, held closed by `verified`, which only a human may supply (§3.3). Twenty-one simulated `human:` verifications moved it to **1/13**; downgrading one verifier to `process:` moved it back, naming *"absent on 1 of 21"*. Against the previous checker the same corpus fails on *"sources: absent on 6 of 21 document(s)"* — the behaviour removed here.

Acceptance test from §5, run in advance: `viz.html` regenerates **byte-identical** over the pilot and base Layer 1 reports **0 fail / 0 warn**.

> **Amended in place, disclosed.** This entry first read *"Suite 195 → 199"*. On the tree carrying both commits the suite was **197 passed, 2 failed**. The figure had been measured on a tree with the spec commit applied and the 21 documents absent, then published as an expectation for the state after they landed — not the same tree. Both failures were 2026-09-10 tests asserting the corpus at all-zero trust keys, which the pilot correctly changed; neither commit was at fault. Repaired in the follow-up below. The suite is **199** at `main` once that lands. Corrected here rather than quietly replaced, per the practice this log set on 2026-09-07.

### Follow-up: two stale corpus assertions

`test_level_3_is_measured_against_the_corpus` asserted `has_generated == 0` and that every bundle names all four families; `test_profile_strict_fails_at_level_3_and_says_why` asserted the literal string `"generated 0/442"`. Both froze the corpus as it stood on 2026-09-10. They went red on a commit that was entirely correct, which is the signature of a snapshot masquerading as an invariant — and a test that must be hand-edited whenever the work progresses is one that eventually gets "fixed" by deleting its assertion.

Both now assert what stays true while Level 3 is open: `verified` is zero corpus-wide because §3.3 forbids tooling from writing it, no bundle reaches Level 3, and every bundle names `verified` as its reason. The three families that legitimately move are checked against a count **re-derived from the files**, so the test compares a measurement with a measurement rather than with a number somebody typed.

Proved both ways: retrofitting five further documents in a scratch clone leaves the suite at **199 passed** (it tracks progress), while writing a single unauthorised `verified:` block fails **both** tests (the gate still bites).

### Not in this wave

`verified:` is written on no document. §3.3 forbids tooling from writing it; those twenty-one review events belong to the human verifier, and Level 3 stays 0/13 until they are made. Footnote attribution (§2.5) remains a later pass. The other twelve bundles are untouched.

## 2026-09-07 — The normalization wave: Level 2 and Level 2b closed corpus-wide

**Twenty-five commits, 502 distinct files, counted through the commit carrying this entry. Level 2 moves 5/13 → 13/13; Level 2b moves 0/13 → 13/13.** Both were closed by mechanical repair, not by re-specification. Level 3 remains 0/13 and is the corpus's open frontier.

### What changed

| | |
|---|---|
| Bundle-absolute body links converted to the relative form §3.1 requires | **400** → 0 |
| Bracket-only pseudo-links `see [references/x.md]` converted to real links | **97** → 0 |
| Bare-path citations `see references/x.md` converted to real links | **56** → 0 |
| `Concept` documents with no resolvable body link | **50** → 0 |
| `related:` entries normalized from bundle-absolute to relative | **1,499** |
| Directories carrying an `index.md` | 18 of 39 → **39 of 39** |
| Cross-bundle links expressing school-relativity | **2** → **36** |
| Documents carrying a `bundle_version` | 349 of 442 → **442 of 442** |

**One link convention now holds across the corpus**, in document bodies and in `related:` frontmatter alike. Every citation that previously rendered as literal text is a link. Every directory a consumer can walk into announces what it holds.

### The claim that was finally made true

`README.md` has stated since Wave 0 that shared terms carry *"a `school_scope:` field, an index contrast note, and reciprocal cross-links."* The first two held. The third did not: the corpus contained **two** cross-bundle body links in 442 documents, so no link-graph consumer could see that `karma` names four different technical objects across `dharma-foundation`, `nyaya-vaisheshika`, `mimamsa-dharma` and `ayurveda-consciousness`. The 2026-08-06 audit called this its sharpest finding. `karma`, `guṇa` and `kaivalya` are now fully meshed — 34 new links across 11 documents — and school-relativity is machine-visible for the first time.

### The versioning contract changed

`bundle_version` was defined as *"the bundle revision current when that document was last edited"* — a per-document edit marker. A bundle therefore carried two or three values at once, and 93 documents carried none. **It is now an identifier: one value per bundle, on every document in it, matching the bundle root `index.md`.** `VERSIONING.md` rule 2 and the Version Axes table are amended, `PROFILE.md` §2.3 with them. The root indexes are also unified on the `bundle_version:` key; six had used `version:`.

Each of the thirteen bundles takes one patch bump for the wave: `dharma-foundation` 0.1.4, `yoga-darshana` 0.2.2, `vedanta-epistemology` 0.3.3, `bhakti-marga` 0.4.3, `dharmic-ethics` 0.5.3, `upanishadic-core` 0.6.2, `cosmology-creation` 0.7.3, `shakta-darshana` 0.8.2, `nyaya-vaisheshika` 0.9.1, `mimamsa-dharma` 0.10.1, `ayurveda-consciousness` 0.11.1, `jyotisha-kala` 0.12.1, `sankhya-darshana` 0.13.3.

### Two disclosures added, one false sentence removed

**§3.1 gains an escaping-path note.** Sixty-two body links resolve outside their bundle root — 36 cross-bundle, 26 to the repository-root `GENEALOGIES.md`. Upstream's proposed viewer fix ([`open-knowledge-format#14`](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/14), acceptance criterion 5) rejects escaping paths, so a base-conformant consumer may drop all of them. The profile accepts that and now says so; `okf_validate.py --profile` reports the count.

**§3.1's traversal note was false and has been rewritten.** It asserted that *"every relationship asserted in `related:` is also expressed as a body link."* Measured: **609 of 1,500 are, and 891 are not**, across 251 documents. Five bundles express none of their sibling relationships in bodies. The note now states the split, tells a consumer what a body-only read actually yields, and names the repair as future work rather than implying it has happened.

### The visualizers were rebuilt from a generator that no longer existed

The thirteen `viz.html` files were produced in 2026-07 by code removed with `okf/src/` in Wave 0. Regenerating them meant writing a new generator and proving it produced the *old* bytes before letting it produce new ones.

`okf/tools/okf_viz.py` and `okf/tools/viz_template.html` are that generator. `okf/tests/test_viz_generator.py` is the proof: it pins the **thirteen 2026-07 commits** that produced the original artifacts as full SHAs, and asserts per bundle that regenerating from each of those trees reproduces that commit's `viz.html` byte for byte. The SHAs are pinned rather than resolved as *"the last commit that touched this file"*, because the second form silently becomes a freshness check the moment a regeneration lands. A proof that any future regeneration erases is not a proof.

Three defects in the rebuilt generator were caught by that harness before anything was committed: YAML single-quote unescaping, a body's trailing newline, and node ordering by file path rather than by document id. The third is the reason the harness earns its keep — **`bhakti-marga` is the only bundle in the corpus where the two orders differ**, so twelve bundles would have passed a weaker test.

**Eleven of the thirteen visualizers were then regenerated.** `jyotisha-kala` and `shakta-darshana` were already current: a bundle's `viz.html` embeds document bodies, so only the bundles this wave edited held stale graphs.

### Thirteen namespaced release tags — the forward scheme is in force

`VERSIONING.md` and `PROFILE.md` §7.1 have carried the namespaced `bundle/<name>/vX.Y.Z` scheme as a forward commitment since 2026-08-06. It is now in force. Thirteen tags, one per bundle, were cut at `17fd5da` on 2026-09-07:

`bundle/dharma-foundation/v0.1.4` · `bundle/yoga-darshana/v0.2.2` · `bundle/vedanta-epistemology/v0.3.3` · `bundle/bhakti-marga/v0.4.3` · `bundle/dharmic-ethics/v0.5.3` · `bundle/upanishadic-core/v0.6.2` · `bundle/cosmology-creation/v0.7.3` · `bundle/shakta-darshana/v0.8.2` · `bundle/nyaya-vaisheshika/v0.9.1` · `bundle/mimamsa-dharma/v0.10.1` · `bundle/ayurveda-consciousness/v0.11.1` · `bundle/jyotisha-kala/v0.12.1` · `bundle/sankhya-darshana/v0.13.3`

**The corpus now carries 42 tags resolving to 19 distinct commits.** The 29 legacy tags are untouched and still resolve to their original 18. The thirteen new ones share a single commit, but they share it *by construction* rather than by accident — one wave closed across every bundle at once — and each still names exactly one bundle, which is the whole point of the scheme. `bundle/mimamsa-dharma/v0.10.1` identifies a bundle no matter what else was published at that commit; `v0.10.1` never could.

Each tag's version equals its bundle's `bundle_version`, on the bundle root `index.md` and on every document in it.

### Corrections to figures published in this log

- **The `2026-09-06` RP-002 entry above states "the corpus's 442 date-only `timestamp:` values."** The corpus holds **430**; 442 is the document count, and twelve documents in `cosmology-creation/references/` already carried ISO datetimes. The entry is left as written — this log records what was believed at each date — and the correction is recorded here.
- **The `2026-08-06` entry states that `related:` was "1,074 of 1,075 entries" in the bundle-absolute form.** The true figure was **1,499 of 1,500**. The checker's `related:` parser required an indented YAML list item; 124 of the 322 files carrying the key write it flush against the margin, so five bundles reported zero while holding 425 between them. The parser was corrected before the normalize-or-amend decision was taken, which is the only reason that decision was taken against a true number.

### Process note

The three corpus commits of this wave's second step carry malformed subject lines: the commit message was rendered in two places in the upload instructions, and the copy taken included its markdown code fence. The content is correct and verified by hash; only the labels are affected. They are not being rewritten — published history stands — and the working rule is now that any text to be pasted exists in exactly one file.

### Not in this wave

- **The 430 date-only timestamps.** Not a conformance obligation under the current base specification, no behavioural effect on this corpus, and the Level 3 trust retrofit writes `generated.at` and `verified.at` into the same frontmatter blocks. Doing both now would open every block twice.
- **The 891 `related:` entries not mirrored as body links.** Disclosed in `PROFILE.md` §3.1 and scoped to a later wave; see *Two disclosures added* above.
- **Level 3.** 0 of 13 bundles, and the corpus's next frontier.

### Amended later the same day

This entry was first written at the wave's seventh commit and now describes twenty-five. Two items it listed as *not in this wave* — the `viz.html` regeneration and the release tags — were completed within it and are documented above; the list now carries only what genuinely remains. The headline count moved with them, from twenty-two commits and 487 distinct files to twenty-five and 502.

---

## 2026-09-06 — Base specification re-pinned to its new home (docs wave · RP-002)

No concept document touched; no release tag.

**Upstream relocated OKF to a dedicated repository.** `GoogleCloudPlatform/open-knowledge-format` was created 2026-08-14. On 2026-08-21 upstream's `okf/README.md` gained a notice declaring the former location **"a frozen snapshot, no longer maintained,"** and directing readers to read the spec, file issues, and open pull requests at the new repository.

This profile was pinned to that frozen copy. **The pin moves to `GoogleCloudPlatform/open-knowledge-format@ad30107`**, recorded as §7 re-pinning decision **RP-002**.

**§7 carried a watch item for exactly this.** It recorded that upstream referenced the format as `github.com/google/okf`, a repository that did not then resolve, and pre-committed the response: *"if the base specification relocates, the citation in this document is updated as a §7 re-pinning decision."* The item is marked fired.

**What changed in the specification across the move — one thing.** `diff 3fcbb9f:okf/SPEC.md → ad30107:SPEC.md` is 19 removed / 22 added lines, and every line of it is the same change: *every timestamp-valued key is an ISO 8601 datetime with an explicit UTC offset* (upstream `62432a0`). §6's link forms, §11's conformance model, and the type system are unchanged.

**Assessed as descriptive, not normative.** The change landed with a hard rule — *"a date-only value is not conformant, and consumers MUST ignore it"* — plus a matching §11 consumer bullet. Upstream **removed both** before publication (`6a2845d`, `0b87c52`). What the canonical specification states today is the format, with no MUST and no conformance bullet.

**No behavioural effect on this corpus.** The one enforced behaviour is `is_stale()`, which now ignores a `stale_after` carrying no explicit offset. This corpus uses **no `stale_after`, no `usage_window`, and no `last_modified`** — the three keys the change re-typed. The corpus's 442 date-only `timestamp:` values are the legacy v0.1 key, and are unaffected. Aligning them is scheduled with the Level 3 trust retrofit, where `generated.at` and `verified.at` — the keys the rule unambiguously governs — are written for the first time.

**One part of the change helps this corpus directly.** `62432a0` also replaced `yaml.safe_load` with a loader that drops PyYAML's YAML 1.1 timestamp resolver. Previously a parse/serialize round-trip silently rewrote author frontmatter (`2026-06-30T14:00:00Z` → `2026-06-30 14:00:00+00:00`). Under the new loader the authored text survives.

**A provenance downgrade, recorded rather than glossed.** §6 argues that the old pin persists independently of its origin because fork-network members share a git object store. That does not transfer: `open-knowledge-format` is a fresh repository with its own root commit and no fork relationship to `knowledge-catalog`, and neither can resolve the other's objects. The new pin is held in one place. Accepted — the alternative is citing a location upstream has declared unmaintained.

**§3.1 stands.** `_extract_links` is byte-identical in the new repository: it still discards the bundle-absolute link form that §6 recommends. Upstream issue [#201](https://github.com/GoogleCloudPlatform/knowledge-catalog/issues/201) remains open and unanswered after seven weeks. The divergence is now verified against the canonical codebase rather than a frozen one, and the normalization wave proceeds unchanged.

**Citations updated:** `PROFILE.md` (header, §7 log, §7 watch item, footer), `README.md`, `INTEGRATION.md`, `CLAUDE.md`. `okf/dharma-foundation/index.md` also cites the old URL and is **deliberately left for the normalization wave**, which already revises that bundle — changing it here would force a bundle version bump and a release tag for a one-line URL edit.

**Also corrected: this file's own ordering.** The `2026-09-06` two-layer-checker entry was appended *below* an older `2026-08-06` entry, contradicting this log's stated "newest first" contract. Moved to its correct position. No text in either entry changed.

## 2026-09-06 — The two-layer checker, and Level 2 re-specified (tooling + docs wave)

No concept document touched; no release tag. Two commits: the checker (`852dd33`), then this documentation of what it measured.

### The checker

`okf/tools/okf_validate.py` gains a **profile layer**, answering §8's own commitment. It now reports **base conformance** (§1) and **profile conformance** (§5) separately, so a consumer can distinguish *"this is not OKF"* from *"this is OKF but not this profile."*

**Layer 1 — `validate()` — is behaviourally unchanged.** Verified byte-identical output across all 13 bundles before and after. That is not caution: the two layers answer different questions and conflating them would make base conformance depend on profile rules, which is precisely what profiling exists to avoid.

**Layer 2 adds three rules that no previous check carried**, each enforcing a §3 requirement that was until now unenforced:

| Rule | Enforces | Found |
|---|---|---|
| link **form** | §3.1 — relative form in bodies | **400** bundle-absolute links across 5 bundles |
| citation **integrity** | §2.5 — body links are the sole source of graph edges | **97** bracket-only `[x.md]` + **56** bare-path forms |
| `index.md` **presence** | §3.4 — progressive disclosure | **21 of 39** directories |

New flags: `--profile`, `--profile-strict`, `--require-level`, `--json`, `--corpus`. `okf/tests/test_profile_layer.py` locks every §5 figure so the table cannot drift without a test failing.

### Level 2 re-specified — the presence floor

The rule tested link **form** alone. **It therefore certified bundles that had no links to get wrong.** Two of the eight bundles previously scored conformant — `upanishadic-core` and `cosmology-creation` — contribute **no graph edges at all**: their citations are written `see [references/x.md]` or `see references/x.md`, neither of which is a markdown link. Meanwhile `dharma-foundation`, with the corpus's largest relationship graph, scored non-conformant on a mechanically fixable prefix.

**Level 2 now requires all three:** (a) relative form, (b) **every `Concept` carries ≥1 resolvable body link**, (c) zero bracket-only or bare-path citation forms.

**§5 re-scores Level 2 from 8/13 to 5/13.** Conformant: `ayurveda-consciousness`, `jyotisha-kala`, `mimamsa-dharma`, `nyaya-vaisheshika`, `shakta-darshana`.

**This is a downward revision of a published claim, made deliberately.** Three bundles lose a level they were never entitled to. An honest 5 is worth more than an unearned 8, and a conformance table that cannot drop a bundle is not measuring anything.

### §5 is now generated, not maintained

The coverage table is emitted by `--json` and pasted without edit. It had been kept by hand and had drifted — the 8/13 above is what hand-maintenance produced. **A hand-maintained conformance table is a claim; a generated one is a measurement.**

### Nothing in the corpus changed

The 400 links, 21 missing indexes and 153 malformed citation forms are all still present. This wave builds the instrument and reports the reading. Repair is the normalization wave, which the checker now exists to verify.

## 2026-08-06 — Licensing scope and repository hygiene (docs wave)

No concept document touched; no release tag.

**Licensing stated by scope, not by inheritance.** `README.md` described the Apache licence as *"inherited from the upstream GoogleCloudPlatform fork."* That was inaccurate. `okf/tools/` has no counterpart in the upstream repository, and the validator imports the upstream parser *optionally* rather than embedding it — the code is this project's own work. The README now states both licences by scope: **CC BY-SA 4.0** for the corpus and the repository prose (`LICENSE-CONTENT`), **Apache 2.0 © Dharma OKF Foundation** for `okf/tools/` and `okf/tests/` (`LICENSE.md`, scope in the new `NOTICE`).

**Added [NOTICE](NOTICE):** the copyright line and the licence-scope boundary, in the conventional place. `LICENSE.md` itself is unchanged — the Apache 2.0 text is reproduced verbatim, as it must be.

**Removed committed bytecode.** `okf/tools/__pycache__/okf_validate.cpython-310.pyc` was tracked. `okf/.gitignore` already listed `__pycache__/`, but an ignore rule does not untrack an existing file. Deleted, and the **root `.gitignore`** now mirrors the Python ignores so bytecode cannot be committed from outside `okf/`.

## 2026-08-06 — Bundle-root index reconciliation (metadata wave)

No concept document touched; no release tag. Closes the `bundle_version` half of the known gap that the versioning correction (below) had disclosed hours earlier.

**Seven bundle-root `index.md` files carried a content revision older than their bundle's newest release tag.** Each is now reconciled:

| Bundle | Was | Now |
|---|---|---|
| `dharma-foundation` | `version: "0.1.1"` | **`"0.1.3"`** |
| `yoga-darshana` | `version: "0.2.0"` | **`"0.2.1"`** |
| `vedanta-epistemology` | `version: "0.3.0"` | **`"0.3.2"`** |
| `bhakti-marga` | `version: "0.4.0"` | **`"0.4.2"`** |
| `dharmic-ethics` | `version: "0.5.0"` | **`"0.5.2"`** |
| `shakta-darshana` | `version: "0.8.0"` | **`"0.8.1"`** |
| `sankhya-darshana` | `bundle_version: 0.13.0` *(unquoted)* | **`"0.13.2"`** |

`upanishadic-core` (0.6.1) and `cosmology-creation` (0.7.2) already matched; the four newest bundles have never had a patch bump. Every target was read from `git ls-remote --tags`, per the standing rule that versions are read from the remote and never from a planning document.

**Each target was checked against post-tag history, not merely matched to the tag.** Where commits landed after a bundle's newest tag they were `viz.html` regenerations (a generated artifact) or the Wave 0 `sources:`-shape fix — corrections under `VERSIONING.md` rule 1, which owe no bump. No bundle was owed a *higher* number than its newest tag.

> **`dharma-foundation` is `0.1.3`, deliberately not `0.1.4`.** `v0.1.4` is reserved for the forthcoming Level 3 retrofit of this bundle. Bumping the index into that number now would consume a planned tag and recreate the collision this project has already hit once.

**Key names left as found.** Six bundles use `version:` and one uses `bundle_version:`. `PROFILE.md` §1.1 discloses the bundle-root frontmatter block by name and `version` appears in that published list, so renaming would falsify a disclosure to gain nothing — no tooling reads either key. Unifying the key name is deferred to the normalization pass, where §1.1 can be updated in the same wave.

**Also fixed in `okf/dharma-foundation/index.md`,** two stale links open since Wave 0:

- the OKF reference pointed at `github.com/google/open-knowledge-format`, which does not resolve. It now points at the **pinned-SHA specification URL already used by `PROFILE.md` and `README.md`**, so all three cite the base identically, at the pin and never at `main`.
- the contributor line pointed at `github.com/kdschampions/dharma-okf-toolkit`, a different repository, contradicting the root `CONTRIBUTING.md` that Wave 0 added. It now points at `CONTRIBUTING.md`, `PROFILE.md`, and `okf/tools/`, in the relative form §3.1 requires.

**Still open on this axis:** `dharma-foundation`'s 25 concept documents carry no `bundle_version` at all — the bundle predates the key. That backfill is scheduled with the normalization pass.

## 2026-08-06 — Versioning contract correction (docs wave)

No concept file touched; no release tag. Corrections to `PROFILE.md`, `VERSIONING.md` and `README.md` after an audit measured the tag namespace against the remote.

**Withdrawn: "per-bundle immutable snapshot."** `PROFILE.md` §7 described a release tag that way. It is not accurate. Tags mark repository-wide publication events, and where one commit published or enriched several bundles, several tags were applied to that commit. **29 tags resolve to 18 distinct commits; 16 of the 29 share just 5.** `v0.5.2`, `v0.4.2` and `v0.6.1` are one git object; so are `v0.6.0`, `v0.7.0` and `v0.8.0`.

**Corrected in `VERSIONING.md`:**

- The worked example for comparing releases was `git diff v0.7.0 v0.8.0 -- okf/`. Those tags are the same commit, so the command returns **nothing**. Replaced with a SHA-scoped, per-bundle diff and a warning to resolve tags with `git rev-parse` first.
- **Academic citation guidance now leads with the bundle name and commit SHA.** A tag may be cited in addition, never instead — a tag alone does not identify a bundle.
- The axes table goes from three to four, adding `okf_profile` to match `PROFILE.md` §7.
- `bundle_version` is redefined as what it has always actually been: **the bundle revision current when that document was last edited** — a per-document marker, not a bundle-wide constant. A wave touches a subset of files, so one bundle legitimately carries several values (`sankhya-darshana` spans 0.13.0–0.13.2). The bundle-wide value is the one in the bundle's root `index.md`.
- Rule 2 now carries a **known-gap notice**: the patch-bump rule has not been applied consistently. Seven bundle-root indexes trail their newest tag, and `dharma-foundation`'s 25 concept documents carry no `bundle_version` at all. Reconciliation and backfill are scheduled.

**Also corrected in `PROFILE.md` §2.3:** `related:` was described as carrying "bundle-relative paths." At this revision **1,074 of 1,075 entries use the bundle-absolute form** — the form §3.1 requires bodies not to use. Inert, because `related:` is not traversed, but disclosed rather than left misdescribed.

**Corrected in `README.md`:** three rows of the bundle table listed a release older than that bundle's newest tag — `cosmology-creation` v0.7.1 → **v0.7.2**, `shakta-darshana` v0.8.0 → **v0.8.1**, `sankhya-darshana` v0.13.1 → **v0.13.2**. Banner figures (13 bundles · 310 concepts · 132 references) were re-measured and are correct.

**Not repaired: the tags themselves.** `VERSIONING.md` rule 4 states tags never move. Rewriting sixteen published tags to fix a naming defect would break the contract's only real guarantee in order to tidy a cosmetic one. **Forward scheme from the next release:** per-bundle tags are namespaced `bundle/<name>/vX.Y.Z`; repository-wide milestones keep the bare `vX.Y.Z`. Legacy tags remain valid citations when paired with a bundle name.

## 2026-08 — Wave 0: de-fork and the `dharma-okf/1.0` profile (structural wave)

Merge [`22b9701`](https://github.com/dharma-okf-foundation/dharma-okf/commit/22b9701) (PR #2, branch `bf5a9ed`) — **449 deletions, 5 additions/edits.** No release tag; no concept content changed.

**Why.** This repository began as a fork of [GoogleCloudPlatform/knowledge-catalog](https://github.com/GoogleCloudPlatform/knowledge-catalog) and had vendored that project's code at two levels while locally editing its `okf/SPEC.md` to declare a rival "v0.2". When upstream published its own OKF v0.2 on 2026-07-24, that became a standing merge conflict on a file this project does not own — and `okf/README.md` was still advertising v0.1 directly above it.

**Removed** — the vendored upstream, retrievable from that project at any time:

- `agents/`, `toolbox/`, `samples/`, `demos/`-adjacent trees at the repository root
- `okf/bundles/` (the `ga4`, `stackoverflow` and `crypto_bitcoin` sample bundles), `okf/src/` (the reference enrichment agent), `okf/samples/`
- `okf/README.md`, `okf/SPEC.md`, `okf/LICENSE.md`, `okf/pyproject.toml`
- seven upstream test modules from `okf/tests/`

Retained: `okf/tools/okf_validate.py`, the seven Dharma-OKF regression tests, `demos/failure-vs-success.md`, and all thirteen bundles.

**Added:**

- **[PROFILE.md](PROFILE.md)** — Dharma-OKF declared as a *profile* of the Open Knowledge Format rather than a fork of it: base conformance claim, documented extensions (`not:`, `darshana:`, `reception_note:`, and others), rules stricter than the base, and explicit declinations with reasons. The base is **cited at a pinned commit, never tracked from `main`**, so upstream drift cannot silently change what these bundles claim. Replaces the locally-edited `okf/SPEC.md`; that practice is retired.
- **[CLAUDE.md](CLAUDE.md)** — operational working rules for AI agents editing this repository, derived from `PROFILE.md`.
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — rewritten. The previous file was upstream's and directed contributors to sign a *Google* Contributor License Agreement in order to contribute here.

**Fixed:** `okf/dharma-foundation/index.md` carried `sources:` as a list of plain strings, colliding with the base specification's requirement that each entry be a mapping with a `resource:`. The only such collision in 442 documents; corrected to the conformant shape.

**Corrected in the README:** the primary-source reference count was 137, which counted the five `references/index.md` files as sources. The true count of `type: Reference` documents is **132**.

**Verified:** mirror byte-clean against the remote in both directions; 442 concept documents (310 `type: Concept`, 132 `type: Reference`); validator 0 fail / 0 warn.

### Re-pinning RP-001 — 2026-08-05

Base specification re-pinned `780fe9d` → [`3fcbb9f`](https://github.com/GoogleCloudPlatform/knowledge-catalog/commit/3fcbb9f828c2f23d109c855ee403c3a4c81f3a96). Upstream removed "(Draft)" from the OKF v0.2 version line two hours after publishing it; the specification text is otherwise unchanged. Recorded as a dated decision rather than absorbed silently — which is the point of pinning. See `PROFILE.md` §7.

## 2026-07 — The Genealogy Update, Phase 1 (docs wave)

- **Added [VERSIONING.md](VERSIONING.md):** the repository's declared update contract (living vocabulary on main; immutable release tags; patch-bump enrichment semantics). Declared before any known external consumer existed.
- **Added [GENEALOGIES.md](GENEALOGIES.md):** "Where the Errors Came From": 13 documented mistranslation genealogies (10 chain-sourced, 3 labeled drift), each with named sources, dates, propagation chains, and a reverse-index of affected concept files. Admission bar: named source + date + documented propagation, or excluded.
- **Added this CHANGELOG.md.**
- No concept files were modified in this wave.

## 2026-07 — The Genealogy Update, Phase 2 (retrofit wave)

The files named in [GENEALOGIES.md](GENEALOGIES.md)'s Reverse Index received an **Error Genealogy** section — a documented summary (named source, date, propagation chain) plus a link to the canonical genealogy — back-porting v0.8 `shakta-darshana`'s genealogy-native standard to the older bundles.

**Retrofitted: 17 files across 5 bundles.**

| Bundle | Files | Genealogies |
|---|---|---|
| `dharma-foundation` (v0.1) | chakra, karma, samsara *(partial)*, yoga, dharma, moksha, maya | G1, G2, G4, G5, G6, G7, G8 |
| `bhakti-marga` (v0.4) | murti, puja *(partial)*, guru, nada-brahman *(partial)* | G9, G11, G13 |
| `cosmology-creation` (v0.7) | maya-cosmological, purusha-sukta, trimurti | G8, G10, G12 |
| `dharmic-ethics` (v0.5) | rta *(partial)*, svadharma *(partial)* | G6, G10 |
| `vedanta-epistemology` (v0.3) | mithya *(partial)* | G8 |

`shakta-darshana` (v0.8) was authored genealogy-native and needed no retrofit; its 7 genealogy-bearing files bring the corpus total carrying an Error Genealogy section to **24**.

**Note on `dharma-foundation`.** This bundle predates the per-file `bundle_version` key and none of its 25 concept documents carry one, so its Phase 2 edits are recorded here rather than by a version bump. Backfilling `bundle_version` across the bundle is scheduled with the normalization pass; until then this log is the only revision record for those files.

**Tooling in the same wave:** `okf/tools/okf_validate.py` extended with link-resolution and slug checks, and a per-bundle `pytest` suite added under `okf/tests/`.

## 2026-06 — OKF v0.2: the structured `not:` field (format wave)

The wave that gave the corpus its present shape. Recorded here because it is the dated provenance for `PROFILE.md` §2.1 and §6, and because it predates this CHANGELOG's first entry.

### PR #1 — the structured-`not:` exemplar

Merge [`dc137e5`](https://github.com/dharma-okf-foundation/dharma-okf/commit/dc137e5) (PR #1, branch `okf-0.2-audit`), **2026-06-24** — *"OKF v0.2: darshana, structured not, citations + references, validator"*.

One file, **+15 / −8**: `okf/dharma-foundation/concepts/ahankara.md`. Small, and load-bearing — it is the first appearance in this repository of the conventions the profile is now built on:

- **`not:` converted from a flat list of strings to the structured three-key form.** Before: `- Ego (Freudian)`, `- Self-identity`, `- Pride`, `- Narcissism`. After: each rejected rendering paired with a `why` explaining what the substitution imports or strips, and an `instead` giving the positive redirect. This is the `term` / `why` / `instead` structure specified in `PROFILE.md` §2.1.
- **`darshana:` introduced** — `Sāṃkhya` on this document, the first school attribution in the corpus (§2.2).
- **`## Key Sources` renamed `## Citations`**, with bare source names converted to links into `references/` — the body-link citation form that §2.5 records as the corpus's only source of graph edges.

**Why this commit matters as provenance.** `PROFILE.md` §6 dates the structured form to 2026-06-24. `dc137e5` is that date as a git-timestamped, publicly verifiable artifact, and its diff shows both the before and the after state — evidence a reader can check without trusting this repository's own account. It is also the only change in the project's history merged through a pull request rather than committed directly to `main`, which is why a PR number exists to cite.

**Scope, stated plainly:** this commit changed one document. It set the pattern; it did not roll it out.

### Corpus-wide rollout, 2026-06-25 (direct to `main`)

The pattern from PR #1 applied across the then-published bundles, in a sequence of direct commits: `70109d7` (bump concept `okf_version`), `181ab20` (13 reference documents; 12 receive `okf_version: 0.2`), [`f6f0f0c`](https://github.com/dharma-okf-foundation/dharma-okf/commit/f6f0f0c) (format ratification), `0420e0e` (index `okf_version` + bundle index at `0.1.1`). `yoga-darshana` and `vedanta-epistemology` were published in the same window, authored to the new form.

Two disclosures about this rollout, both since acted on:

- **It recorded the ratification by editing `okf/SPEC.md`** — upstream's file, vendored in this repository. That practice is what Wave 0 retired in favour of `PROFILE.md`; the edits no longer exist on `main`.
- **The citation links it introduced use the bundle-relative absolute form** (`/references/samkhya-karika.md`), following base §6.1's recommendation. Upstream's reference viewer discards that form, so those links produce no graph edges — see `PROFILE.md` §3.1 and upstream issue [#201](https://github.com/GoogleCloudPlatform/knowledge-catalog/issues/201). This wave is the origin of the 400-link Level 2 gap, and normalising it is scheduled.

### Adoption layer, 2026-06-26

- **Added [INTEGRATION.md](INTEGRATION.md)** — how to make the `not:` constraint functionally binding rather than merely present: a system-prompt template injecting the positive `instead` redirect rather than a bare prohibition, a RAG negative-filter pattern, and an output check, with stated caveats about negative-prompt leakage.
- **Added [demos/failure-vs-success.md](demos/failure-vs-success.md)** — side-by-side transcripts of downstream reasoning failures with and without the constraint applied.
- **README reframed** around the dual-action design (boundary plus scaffold) and the v0.2 format.

**Not recorded here:** the per-bundle publication history for v0.1 through v0.5. Those are the release tags' job, and duplicating them in this log would create a second record to keep in sync. See the tag list and `VERSIONING.md`.
