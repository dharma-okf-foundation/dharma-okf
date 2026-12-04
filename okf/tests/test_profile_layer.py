"""Regression tests for LAYER 2 — profile conformance (PROFILE.md §5).

These lock the numbers measured against the corpus at commit 6015e11 so the
§5 coverage table can never silently drift again. The morning of 2026-08-06 was
spent correcting a hand-maintained table; this module is the mechanism that
stops the next one.

Two properties matter and are tested separately:

  1. LAYER 1 IS UNCHANGED. validate() must behave exactly as it did before the
     profile layer existed — the other seven modules depend on it, and folding
     profile rules into it would make all 13 bundles fail --strict.
  2. LAYER 2 REPRODUCES THE MEASUREMENTS. Every number here came from a script
     over a fresh clone, not from a planning document.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

OKF = Path(__file__).resolve().parents[1]          # okf/
TOOL = OKF / "tools" / "okf_validate.py"

BUNDLES = sorted(
    d.name for d in OKF.iterdir()
    if d.is_dir() and d.name not in {"tests", "tools", "__pycache__"}
    and (d / "index.md").exists()
)

# --- measured after the normalization wave's link step ----------------------
# Before it (at 6015e11): absolute 400, relative 913, pseudo 97, bare 56,
# concepts_without_links 50, Level 2 5/13. Those five gaps are now zero and
# the 553 links they represent moved into the relative count: 913 + 400 + 97
# + 56 + 1 hand-written = 1467. The +1 is sankhya-darshana/sesvara-samkhya.md,
# the only concept in the corpus with no citation to convert.
# 2026-11-26: 1501 -> 1507. Six citations were linked to six new Reference
# documents so the last four Concepts could carry `sources:` (akshara 1,
# chakra 2, loka 2 in dharma-foundation; sesvara-samkhya 1).
EXPECTED_TOTALS = {
    "absolute_links": 0,
    "relative_links": 1507,
    "pseudo_links": 0,
    "bare_path": 0,
    "concepts_without_links": 0,
    "dirs_missing_index": 0,
    "dirs_with_concepts": 26,
    "related_absolute": 0,
    "related_relative": 1500,
    "escaping_links": 62,
}
EXPECTED_LEVELS = {"0": 13, "1": 13, "2": 13, "2b": 13, "3": 11}

# Bundles whose documents carry `verified:`. §3.3 forbids tooling from writing
# that key, so a bundle enters this set only in the commit that releases the
# human verifier's review of it, and never in a mechanical wave. Any `verified:`
# found elsewhere fails the corpus test below: this set is the gate that
# `has_verified == 0` was until the first verification landed.
#   dharmic-ethics — 21 of 21 documents, reviewed 2026-11-25 at 7c78a6a,
#                    released as bundle/dharmic-ethics/v0.5.4.
#   mimamsa-dharma — 32 of 32 documents, reviewed 2026-11-26 at f5f2f53
#                    (4 decisions made at a69da37, on blobs the
#                    f5f2f53 correction left unchanged),
#                    released as bundle/mimamsa-dharma/v0.10.2.
#   bhakti-marga   — 24 of 24 documents, reviewed 2026-11-26 at 6da6b27,
#                    released as bundle/bhakti-marga/v0.4.4.
#   sankhya-darshana — 28 of 28 documents, reviewed 2026-11-26 at 76188f3,
#                    released as bundle/sankhya-darshana/v0.13.5.
#   yoga-darshana  — 32 of 32 documents, reviewed 2026-11-27/28 at c2d8744
#                    (samprajnata-samadhi re-reviewed at 29ef0bb, after the
#                    Devanagari heading correction it requested),
#                    released as bundle/yoga-darshana/v0.2.3.
#   ayurveda-consciousness — 34 of 34 documents, reviewed 2026-11-28 at
#                    0e26ef0 (after a pre-read text fix),
#                    released as bundle/ayurveda-consciousness/v0.11.2.
#   jyotisha-kala — 34 of 34 documents, reviewed 2026-11-28 at
#                    cdc37b3 / 65502ac (yoga-panchanga re-confirmed
#                    after the "fourth referent" text fix),
#                    released as bundle/jyotisha-kala/v0.12.2.
#   nyaya-vaisheshika — 37 of 37 documents, reviewed 2026-11-30 at
#                    e6a7204 (after a pre-read text fix),
#                    released as bundle/nyaya-vaisheshika/v0.9.2.
#   cosmology-creation — 38 of 38 documents, reviewed 2026-11-30 at
#                    34c6a30 (after a pre-read text fix),
#                    released as bundle/cosmology-creation/v0.7.4.
#   shakta-darshana — 38 of 38 documents, reviewed 2026-11-30 to
#                    2026-12-01 at e68cf81 (after a pre-read text fix),
#                    released as bundle/shakta-darshana/v0.8.3.
#   dharma-foundation — 42 of 42 documents, reviewed 2026-12-04 at
#                    37b0cf6 (after a pre-read text fix),
#                    released as bundle/dharma-foundation/v0.1.6.
VERIFIED_BUNDLES = {"dharmic-ethics", "mimamsa-dharma", "bhakti-marga",
                    "sankhya-darshana", "yoga-darshana",
                    "ayurveda-consciousness", "jyotisha-kala",
                    "nyaya-vaisheshika", "cosmology-creation",
                    "shakta-darshana", "dharma-foundation"}
HUMAN_VERIFIER = "human:sanjay@dharmaokf.foundation"     # PROFILE.md §5
# 2026-11-26: references 132 -> 138, documents 442 -> 448 (six new Reference
# documents: five in dharma-foundation, one in sankhya-darshana).
EXPECTED_CORPUS = {"bundles": 13, "concepts": 310, "references": 138, "documents": 448}

# The §3.1 gap, closed. Kept as a record of what the wave converted, and as
# the shape any regression would take: dharma-foundation 136,
# vedanta-epistemology 89, yoga-darshana 84, bhakti-marga 46,
# dharmic-ethics 45 — 400 across the five bundles that predate the
# convention change at upanishadic-core.
FORMERLY_ABSOLUTE = {
    "dharma-foundation", "vedanta-epistemology", "yoga-darshana",
    "bhakti-marga", "dharmic-ethics",
}
EXPECTED_LEVEL_2_PASS = set(BUNDLES)          # all thirteen, from this wave on


@pytest.fixture(scope="module")
def report(tmp_path_factory) -> dict:
    out = tmp_path_factory.mktemp("profile") / "report.json"
    r = subprocess.run(
        [sys.executable, str(TOOL), str(OKF), "--corpus", "--json", str(out), "--quiet"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, f"checker failed: {r.stderr}"
    return json.loads(out.read_text(encoding="utf-8"))


# --- property 1: Layer 1 is untouched ---------------------------------------

def test_thirteen_bundles_discovered():
    assert len(BUNDLES) == 13, BUNDLES


@pytest.mark.parametrize("bundle", BUNDLES)
def test_layer1_still_exits_zero_without_profile_flags(bundle):
    """Base conformance must be unaffected by the profile layer's existence."""
    r = subprocess.run([sys.executable, str(TOOL), str(OKF / bundle)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
    assert "0 fail" in r.stdout


@pytest.mark.parametrize("bundle", BUNDLES)
def test_layer1_strict_still_passes(bundle):
    r = subprocess.run([sys.executable, str(TOOL), str(OKF / bundle), "--strict"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


# --- property 2: Layer 2 reproduces the measurements ------------------------

def test_profile_section_5_matches_the_checker(report):
    """§5 says it is generated, not maintained. This is what enforces it.

    Until 2026-09-07 nothing did. The table was pasted from the checker by
    hand and a later edit could drift from it silently — which is exactly the
    failure §5 was re-specified to prevent on 2026-09-06, one layer up. The
    parse is deliberately literal: the level rows of the §5 table, read out of
    PROFILE.md, compared to a live run.
    """
    doc = (OKF.parent / "PROFILE.md").read_text(encoding="utf-8")
    rows = {
        "0":  r"\*\*0 — Base\*\*.*?\*\*(\d+) / 13\*\*",
        "1":  r"\*\*1 — Profile core\*\*.*?\*\*(\d+) / 13\*\*",
        "2":  r"\*\*2 — Graph interoperable\*\*.*?\*\*(\d+) / 13\*\*",
        "2b": r"\*\*2b — Progressive disclosure\*\*.*?\*\*(\d+) / 13\*\*",
        "3":  r"\*\*3 — Trust and provenance\*\*.*?\*\*(\d+) / 13\*\*",
    }
    documented = {}
    for level, pat in rows.items():
        m = re.search(pat, doc, re.S)
        assert m, f"§5 has no readable row for level {level}"
        documented[level] = int(m.group(1))
    assert documented == report["levels"], (
        f"PROFILE.md §5 says {documented}, the checker says {report['levels']}")


def test_corpus_shape(report):
    assert report["corpus"] == EXPECTED_CORPUS


def test_level_coverage(report):
    assert report["levels"] == EXPECTED_LEVELS


def test_totals(report):
    assert report["totals"] == pytest.approx(EXPECTED_TOTALS) or \
        {k: report["totals"][k] for k in EXPECTED_TOTALS} == EXPECTED_TOTALS


@pytest.mark.parametrize("bundle", sorted(FORMERLY_ABSOLUTE))
def test_converted_bundles_carry_no_absolute_links(report, bundle):
    """§3.1 requires the relative form in bodies. These five held all 400."""
    got = next(b for b in report["bundles"] if b["bundle"] == bundle)
    assert got["links"]["absolute"] == 0


def test_no_bundle_anywhere_carries_an_absolute_body_link(report):
    with_abs = {b["bundle"]: b["links"]["absolute"]
                for b in report["bundles"] if b["links"]["absolute"]}
    assert with_abs == {}


def test_no_bracket_only_pseudo_links_remain(report):
    """`see [references/x.md]` renders as literal text and builds no edge.

    97 of them, all in upanishadic-core, which is why that bundle had a
    relationship graph of exactly zero edges while passing Layer 1.
    """
    offenders = {b["bundle"]: b["links"]["pseudo"]
                 for b in report["bundles"] if b["links"]["pseudo"]}
    assert offenders == {}


def test_no_bare_path_citations_remain(report):
    """`see references/x.md` — same defect, different spelling. 55 + 1."""
    offenders = {b["bundle"]: b["links"]["bare_path"]
                 for b in report["bundles"] if b["links"]["bare_path"]}
    assert offenders == {}


def test_every_concept_now_carries_a_resolvable_body_link(report):
    """The Level 2 presence floor, satisfied corpus-wide.

    The three bundles that failed it — upanishadic-core 26, cosmology-creation
    23, sankhya-darshana 1 — are the assertion. Their 49 came free with the
    citation-form fix; sankhya's one had no citation to convert and was
    written by hand.
    """
    offenders = {b["bundle"]: b["links"]["concepts_without_links"]
                 for b in report["bundles"] if b["links"]["concepts_without_links"]}
    assert offenders == {}
    for name in ("upanishadic-core", "cosmology-creation", "sankhya-darshana"):
        b = next(x for x in report["bundles"] if x["bundle"] == name)
        assert b["level_2"], b["level_2_failures"]


def test_all_thirteen_bundles_reach_level_2(report):
    passing = {b["bundle"] for b in report["bundles"] if b["level_2"]}
    assert passing == EXPECTED_LEVEL_2_PASS
    assert all(not b["level_2_failures"] for b in report["bundles"])


def test_every_directory_holding_concepts_carries_an_index(report):
    """PROFILE.md §3.4 — progressive disclosure, satisfied corpus-wide.

    21 directories lacked one: every `concepts/` directory in all thirteen
    bundles, plus `references/` in the eight bundles from upanishadic-core
    onward. A 442-document corpus meant for context-window-bounded reading
    could be navigated only from the bundle root, one hop, with nothing in
    between.
    """
    offenders = {b["bundle"]: b["indexes"]["dirs_missing_index"]
                 for b in report["bundles"] if b["indexes"]["dirs_missing_index"]}
    assert offenders == {}
    assert all(b["level_2b"] for b in report["bundles"])


def _count_trust_keys_on_disk() -> dict:
    """Count Concept/Reference documents carrying each trust key, from the files.

    Exists so the corpus test can compare a measurement against a measurement
    instead of against a number somebody typed. A hand-typed expectation is the
    thing this whole section of the suite was written to stop.
    """
    counts = {"generated": 0, "verified": 0, "sources": 0, "okf_profile": 0}
    for path, fm in _trust_documents():
        for key in counts:
            if re.search(rf"^{key}:", fm, re.M):
                counts[key] += 1
    return counts


def _verified_on_disk() -> dict:
    """{bundle: [(path, by-actors)]} for every document carrying `verified:`.

    Reads the block that follows the key, in either form base §5.2 allows: the
    bare mapping this profile writes, or a list of `{ by, at }` events.
    """
    out = {}
    for path, fm in _trust_documents():
        m = re.search(r"^verified:[^\n]*\n((?:[ \t]+[^\n]*\n?)*)", fm, re.M)
        if not m:
            continue
        actors = re.findall(r"^[ \t]+(?:-[ \t]+)?by:[ \t]*[\"']?([^\"'\s]+)", m.group(1), re.M)
        bundle = path.relative_to(OKF).parts[0]
        out.setdefault(bundle, []).append((path, actors))
    return out


def _trust_documents():
    """(path, frontmatter) for every Concept/Reference document in the corpus."""
    for path in sorted(OKF.rglob("*.md")):
        if path.name == "index.md":
            continue
        text = path.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            continue
        fm = m.group(1)
        if not re.search(r"^type:\s*(Concept|Reference)\s*$", fm, re.M):
            continue
        yield path, fm


def test_level_3_is_measured_against_the_corpus(report):
    """Level 3 is 0/13 because it was MEASURED as 0/13, not because it is a literal.

    Until 2026-09-10 `okf_validate.py` returned the constant `"level_3": False`
    and this test asserted that constant against itself. It could not fail, and
    it could not detect progress. Proved in a scratch clone: 21 dharmic-ethics
    documents were given all four trust families and the table still read
    L3 0/13 with the whole suite green.

    This replacement asserts the MEASUREMENT rather than a literal.
    `test_level_3_can_be_reached` below is the other half, and is what makes
    this one falsifiable.

    **Rewritten 2026-09-22.** The first version froze the corpus at all-zeros.
    That was true on 2026-09-10 and stopped being true the moment the
    dharmic-ethics pilot landed 21 documents carrying three of the four
    families — this test went red on a commit that was entirely correct. A test
    that must be hand-edited every time the work it measures makes progress is a
    snapshot, not an invariant, and it will eventually be "fixed" by deleting
    the assertion. What is asserted now is the thing that stays true while
    Level 3 is open, plus a count re-derived from disk for the families that
    legitimately move.

    **Rewritten 2026-11-25**, when the first human verification landed. The
    gate was `has_verified == 0`; it is now `VERIFIED_BUNDLES`, a declared set
    edited only in a commit that releases a verifier's review. Everything else
    is still measured: a `verified:` outside that set fails, a non-`human:`
    actor fails, a verified bundle with an unverified document fails, and the
    level is re-derived rather than typed.
    """
    tr = report["trust"]
    assert tr["documents"] == EXPECTED_CORPUS["documents"], tr

    # §3.3 gate: `verified` appears only in bundles a release declared, on every
    # document of each such bundle, and every actor is the profile's human one.
    verified = _verified_on_disk()
    assert set(verified) == VERIFIED_BUNDLES, (
        f"`verified:` found in {sorted(verified)}; declared {sorted(VERIFIED_BUNDLES)}")
    for bundle, docs in verified.items():
        for path, actors in docs:
            assert actors and all(a == HUMAN_VERIFIER for a in actors), (path, actors)
    per = {b["bundle"]: b for b in report["bundles"]}
    for bundle in VERIFIED_BUNDLES:
        assert len(verified[bundle]) == per[bundle]["trust"]["documents"], bundle
        assert per[bundle]["trust"]["has_verified"] == per[bundle]["trust"]["documents"], bundle

    # The checker agrees with the files, family by family, verified included.
    on_disk = _count_trust_keys_on_disk()
    for fam in ("generated", "verified", "sources", "okf_profile"):
        assert tr[f"has_{fam}"] == on_disk[fam], (fam, tr[f"has_{fam}"], on_disk[fam])
    assert on_disk["verified"] == sum(len(d) for d in verified.values())

    # A bundle is at Level 3 exactly when it names no failure, and any bundle
    # whose documents are not all verified names `verified` as a reason.
    for b in report["bundles"]:
        reasons = " ".join(b["level_3_failures"])
        assert b["trust"]["documents"] > 0, b["bundle"]
        assert b["level_3"] == (not b["level_3_failures"]), (b["bundle"], reasons)
        if b["trust"]["has_verified"] < b["trust"]["documents"]:
            assert "verified" in reasons, f"{b['bundle']} does not name verified: {reasons}"
    assert sum(b["level_3"] for b in report["bundles"]) == report["levels"]["3"]
    assert tr["complete"] == sum(b["trust"]["complete"] for b in report["bundles"])


def test_related_parser_reads_unindented_lists(report):
    """The 2026-09-06 checker defect, locked so it cannot come back.

    `_related_entries` required an INDENTED list item. 124 of the 322 files
    carrying `related:` write it flush against the margin, and five bundles
    therefore reported zero entries while holding 425 between them. Those five
    are the assertion: if the parser regresses, they go back to zero.

    The entries have since been normalized to the relative form, so the count
    that proves the parser sees them is now `related_relative`. Both list
    styles survive the normalization — the rewrite preserved each file's own
    indentation rather than imposing one.
    """
    per = {b["bundle"]: b["links"]["related_relative"] for b in report["bundles"]}
    formerly_invisible = {
        "ayurveda-consciousness": 97, "jyotisha-kala": 91, "mimamsa-dharma": 79,
        "nyaya-vaisheshika": 110, "sankhya-darshana": 48,
    }
    assert {k: per[k] for k in formerly_invisible} == formerly_invisible
    assert sum(per.values()) == 1500


def test_no_absolute_related_entries_remain(report):
    """Finding C, closed by ruling: normalize rather than amend.

    1,499 of 1,500 entries were bundle-absolute. Nothing traverses `related:`,
    so this changes no graph — it removes the corpus's second link convention,
    leaving one form in bodies and the same form in frontmatter.
    """
    offenders = {b["bundle"]: b["links"]["related_absolute"]
                 for b in report["bundles"] if b["links"]["related_absolute"]}
    assert offenders == {}
    assert sum(b["links"]["related_relative"] for b in report["bundles"]) == 1500


def test_escaping_links_are_reported_but_never_scored(report):
    """§3.1 discloses that some body links leave the bundle root.

    26 point at the repository-root GENEALOGIES.md; 36 are cross-bundle links
    expressing school-relativity, added by the 2026-09 wave. A base-conformant
    resolver may drop all of them (open-knowledge-format#14, acceptance
    criterion 5), which is why PROFILE.md §3.1 discloses them by count. The
    profile permits them; this number is what keeps the disclosure true. It
    must never affect a level.
    """
    per = {b["bundle"]: b["links"]["escaping"]
           for b in report["bundles"] if b["links"]["escaping"]}
    assert per == {
        "ayurveda-consciousness": 7, "bhakti-marga": 4, "cosmology-creation": 7,
        "dharma-foundation": 11, "dharmic-ethics": 2, "mimamsa-dharma": 3,
        "nyaya-vaisheshika": 7, "sankhya-darshana": 5, "shakta-darshana": 9,
        "vedanta-epistemology": 2, "yoga-darshana": 5,
    }
    assert sum(per.values()) == 62
    # scoring is untouched: five bundles still pass Level 2, and two of the
    # bundles carrying escaping links are among them.
    passing = {b["bundle"] for b in report["bundles"] if b["level_2"]}
    assert passing == EXPECTED_LEVEL_2_PASS


def test_no_unresolved_body_links(report):
    """Distinct from form: every real markdown link must still resolve."""
    assert sum(b["links"]["unresolved"] for b in report["bundles"]) == 0


def test_subdirectory_indexes_carry_no_frontmatter(report):
    """PROFILE.md §3.4 asserts this; §1.1 exempts bundle roots only."""
    assert all(not b["indexes"]["subindex_with_frontmatter"] for b in report["bundles"])


# --- the versioning contract, amended 2026-09-07 -----------------------------
# VERSIONING.md rule 2: a wave bumps a bundle's version ONCE and writes it to
# every document in the bundle and to its root index.md. Before the amendment a
# bundle carried two or three values at once and 93 documents carried none.
EXPECTED_BUNDLE_VERSION = {
    "dharma-foundation": "0.1.6", "yoga-darshana": "0.2.3",
    "vedanta-epistemology": "0.3.3", "bhakti-marga": "0.4.4",
    "dharmic-ethics": "0.5.4", "upanishadic-core": "0.6.2",
    "cosmology-creation": "0.7.4", "shakta-darshana": "0.8.3",
    "nyaya-vaisheshika": "0.9.2", "mimamsa-dharma": "0.10.2",
    "ayurveda-consciousness": "0.11.2", "jyotisha-kala": "0.12.2",
    "sankhya-darshana": "0.13.5",
}


def _doc_versions(bundle: str):
    """{bundle_version value: count} across the bundle's Concept/Reference docs."""
    import okf_validate as v
    out = {}
    for p in sorted((OKF / bundle).rglob("*.md")):
        if p.name in v.RESERVED:
            continue
        fm, _ = v._split_doc(p.read_text(encoding="utf-8"))
        m = re.search(r"^type:\s*(.+)$", fm, re.M)
        if (m.group(1).strip().strip("\"'") if m else "") not in ("Concept", "Reference"):
            continue
        mv = re.search(r"^bundle_version:\s*(.+)$", fm, re.M)
        key = mv.group(1).strip().strip("\"'") if mv else "(absent)"
        out[key] = out.get(key, 0) + 1
    return out


@pytest.mark.parametrize("bundle,expected", sorted(EXPECTED_BUNDLE_VERSION.items()))
def test_bundle_version_is_uniform_across_the_bundle(bundle, expected):
    got = _doc_versions(bundle)
    assert got == {expected: sum(got.values())}, (
        f"{bundle}: expected every document at {expected}, found {got}")


@pytest.mark.parametrize("bundle,expected", sorted(EXPECTED_BUNDLE_VERSION.items()))
def test_root_index_uses_bundle_version_and_matches(bundle, expected):
    """One key name across all thirteen roots, and it agrees with the documents."""
    import okf_validate as v
    fm, _ = v._split_doc((OKF / bundle / "index.md").read_text(encoding="utf-8"))
    assert not re.search(r"^version:", fm, re.M), (
        f"{bundle}/index.md frontmatter still uses the legacy `version:` key")
    m = re.search(r'^bundle_version:\s*"?([^"\n]+)"?\s*$', fm, re.M)
    assert m and m.group(1).strip() == expected, (
        f"{bundle}/index.md: expected bundle_version {expected}")


def test_no_document_anywhere_lacks_a_bundle_version():
    """93 documents carried none before this wave; dharma-foundation had zero."""
    missing = {b: _doc_versions(b).get("(absent)", 0) for b in BUNDLES}
    assert {k: v for k, v in missing.items() if v} == {}


def test_profile_strict_now_passes_at_level_two(report):
    """The wave's headline: --require-level 2 goes green for the first time."""
    r = subprocess.run(
        [sys.executable, str(TOOL), str(OKF), "--corpus",
         "--profile-strict", "--require-level", "2", "--quiet"],
        capture_output=True, text=True)
    assert r.returncode == 0, "all 13 bundles are Level 2 after the link step"


def test_profile_strict_now_passes_at_level_2b(report):
    """All thirteen bundles clear the progressive-disclosure floor."""
    r = subprocess.run(
        [sys.executable, str(TOOL), str(OKF), "--corpus",
         "--profile-strict", "--require-level", "2b", "--quiet"],
        capture_output=True, text=True)
    assert r.returncode == 0, "all 13 bundles are Level 2b after the index step"


def test_profile_strict_fails_at_level_3_and_says_why(report):
    """--require-level 3 exits 1, and the run names the missing families.

    The exit code alone was the old assertion. An exit code is what a constant
    produces too; the reason is what a measurement produces.
    """
    r = subprocess.run(
        [sys.executable, str(TOOL), str(OKF), "--corpus",
         "--profile-strict", "--require-level", "3", "--quiet"],
        capture_output=True, text=True)
    assert r.returncode == 1, "not every bundle reaches Level 3 yet"

    loud = subprocess.run(
        [sys.executable, str(TOOL), str(OKF), "--corpus", "--profile"],
        capture_output=True, text=True)
    assert "trust:" in loud.stdout, "the trust line is not printed"
    # The printed `verified` figure must equal the count re-derived from disk.
    # (Was the literal `verified(human:) 0/442` until 2026-11-25, and
    # `generated 0/442` before 2026-09-22; each went stale on the first bundle
    # to carry the key.)
    n = _count_trust_keys_on_disk()["verified"]
    assert f"verified(human:) {n}/{EXPECTED_CORPUS['documents']}" in loud.stdout, loud.stdout[-400:]
    assert "— Level 3:" in loud.stdout, "no per-bundle Level 3 reason printed"


def test_profile_strict_passes_at_level_one(report):
    r = subprocess.run(
        [sys.executable, str(TOOL), str(OKF), "--corpus",
         "--profile-strict", "--require-level", "1", "--quiet"],
        capture_output=True, text=True)
    assert r.returncode == 0, "all 13 bundles are Level 1"


# ---------------------------------------------------------------------------
# Level 3 in the other direction.
#
# A check that has only ever returned False is indistinguishable from a
# constant. These four build synthetic bundles and assert the gate opens, the
# §3.3 human requirement holds, and the reported-not-scored split is real.
# ---------------------------------------------------------------------------

import importlib.util as _ilu
import tempfile

_spec = _ilu.spec_from_file_location("okf_validate", TOOL)
_ov = _ilu.module_from_spec(_spec)
# Register before exec: @dataclass resolves string annotations through
# sys.modules[cls.__module__], and a module executed without being registered
# raises AttributeError at import time. Caught by running the new tests against
# the OLD checker, where collection aborted instead of failing cleanly.
sys.modules["okf_validate"] = _ov
_spec.loader.exec_module(_ov)

_TRUST_BLOCK = """generated: {{ by: "dharma-okf-curation/1.0", at: "2026-09-10T00:00:00Z" }}
verified: {{ by: "{verifier}", at: "2026-09-10T00:00:00Z" }}
okf_profile: "dharma-okf/1.0"
sources:
  - id: sk-64
    resource: references/samkhya-karika.md
    title: "Sāṃkhya Kārikā"
"""


def _synthetic_bundle(root, *, verifier="human:sanjay@dharmaokf.foundation",
                      trust=True, body_extra=""):
    """A minimal two-document bundle, optionally carrying the trust families."""
    bundle = Path(root) / "synthetic"
    (bundle / "concepts").mkdir(parents=True)
    (bundle / "references").mkdir(parents=True)
    block = _TRUST_BLOCK.format(verifier=verifier) if trust else ""
    (bundle / "concepts" / "kaivalya.md").write_text(
        f'---\ntype: Concept\ntitle: "Kaivalya"\n{block}---\n\n'
        f'# Kaivalya\n\nSee [the text](../references/samkhya-karika.md).{body_extra}\n',
        encoding="utf-8")
    (bundle / "references" / "samkhya-karika.md").write_text(
        f'---\ntype: Reference\ntitle: "Sāṃkhya Kārikā"\n{block}---\n\n'
        f'# Sāṃkhya Kārikā\n\nPrimary text.\n', encoding="utf-8")
    return bundle


def test_level_3_can_be_reached():
    """All four families present on every document opens the gate.

    This is the test the old pair could not contain. Without it, `level_3`
    could be reinstated as a constant tomorrow and nothing would notice.
    """
    with tempfile.TemporaryDirectory() as d:
        r = _ov.profile_check(_synthetic_bundle(d))
        assert r["trust"]["documents"] == 2
        assert r["trust"]["complete"] == 2
        assert r["level_3"] is True, r["level_3_failures"]
        assert r["level_3_failures"] == []


def test_level_3_requires_a_human_verifier():
    """§3.3: machine-only verification does not satisfy this profile."""
    with tempfile.TemporaryDirectory() as d:
        r = _ov.profile_check(_synthetic_bundle(d, verifier="process:nightly"))
        assert r["level_3"] is False
        assert any("verified" in f for f in r["level_3_failures"]), r["level_3_failures"]
        assert r["trust"]["has_generated"] == 2, "the other three families still count"
        assert r["trust"]["has_verified"] == 0


def test_level_3_absent_families_are_named_individually():
    """A bundle carrying none of the four names all four, not a single verdict."""
    with tempfile.TemporaryDirectory() as d:
        r = _ov.profile_check(_synthetic_bundle(d, trust=False))
        assert r["level_3"] is False
        reasons = " ".join(r["level_3_failures"])
        for fam in ("generated", "verified", "sources", "okf_profile"):
            assert fam in reasons, reasons


def test_trust_findings_are_reported_not_scored():
    """An orphan footnote is a finding, not a Level 3 failure (§2.5 is conditional).

    §2.5 attributes a claim "where a body claim rests on a specific source".
    A document with no such claim is conformant without a footnote, so gating
    on footnotes would invent a rule §5 does not state. A footnote whose label
    matches no `sources[].id` is still silent misattribution, and is reported.
    """
    with tempfile.TemporaryDirectory() as d:
        bundle = _synthetic_bundle(
            d, body_extra="\n\nA claim.[^no-such-id]\n\n[^no-such-id]: Dangling\n")
        r = _ov.profile_check(bundle)
        assert r["level_3"] is True, "an orphan footnote must not close the gate"
        assert r["trust"]["findings"] >= 1
        assert any("no-such-id" in f for f in r["detail"]["trust_findings"])


# ---------------------------------------------------------------------------
# §5 amended 2026-09-22: the Level 3 required set is type-dependent.
#   Concept    generated · verified(human:) · sources · okf_profile
#   Reference  generated · verified(human:) · okf_profile
#
# These four tests were run against the PREVIOUS checker before being committed:
# THREE of the four fail there — `test_reference_without_sources_reaches_level_3`,
# `test_concept_without_sources_still_fails_level_3` (the old checker does not
# emit the "Concept document(s)" scope) and `test_sources_denominator_is_concepts_only`.
# Only `test_reference_missing_a_shared_family_still_fails` passes both, which is
# correct: it guards behaviour the amendment deliberately leaves alone. They
# therefore measure the change rather than accompany it — the same standard the
# 2026-09-10 Level 3 tests were held to. (Drafted as "two of four"; corrected to
# three after actually running it, per the standing rule against publishing an
# unmeasured count.)
# ---------------------------------------------------------------------------

def _typed_bundle(root, *, concept_sources=True, reference_sources=False):
    """Two documents carrying every family except the one under test."""
    bundle = Path(root) / "typed"
    (bundle / "concepts").mkdir(parents=True)
    (bundle / "references").mkdir(parents=True)

    def block(with_sources):
        s = (
            "generated:\n"
            "  by: guru/2026-06\n"
            "  at: 2026-06-25T00:00:00Z\n"
            "verified:\n"
            "  by: human:sanjay@dharmaokf.foundation\n"
            "  at: 2026-09-22T00:00:00Z\n"
            'okf_profile: "dharma-okf/1.0"\n'
        )
        if with_sources:
            s += ("sources:\n"
                  "  - id: samkhya-karika\n"
                  "    resource: references/samkhya-karika.md\n"
                  '    title: "Sāṃkhya Kārikā"\n')
        return s

    (bundle / "concepts" / "kaivalya.md").write_text(
        f'---\ntype: Concept\ntitle: "Kaivalya"\n{block(concept_sources)}---\n\n'
        f'# Kaivalya\n\nSee [the text](../references/samkhya-karika.md).\n',
        encoding="utf-8")
    (bundle / "references" / "samkhya-karika.md").write_text(
        f'---\ntype: Reference\ntitle: "Sāṃkhya Kārikā"\n{block(reference_sources)}---\n\n'
        f'# Sāṃkhya Kārikā\n\nPrimary text.\n', encoding="utf-8")
    return bundle


def test_reference_without_sources_reaches_level_3():
    """A Reference is the leaf of the citation graph; it has no parent to name.

    Base §5.1 records what "a CONCEPT derives from" and distinguishes leaf
    sources, which "carry only their intrinsic signals". Requiring `sources`
    on a Reference can only be satisfied by naming an edition nobody recorded.
    """
    with tempfile.TemporaryDirectory() as d:
        r = _ov.profile_check(_typed_bundle(d, reference_sources=False))
        assert r["level_3"] is True, r["level_3_failures"]
        assert r["trust"]["complete"] == 2
        assert r["trust"]["has_sources"] == 1          # the Concept only
        assert r["trust"]["documents_by_type"] == {"Concept": 1, "Reference": 1}


def test_concept_without_sources_still_fails_level_3():
    """Narrowing the gate must not weaken it where it applies."""
    with tempfile.TemporaryDirectory() as d:
        r = _ov.profile_check(_typed_bundle(d, concept_sources=False))
        assert r["level_3"] is False
        reasons = " ".join(r["level_3_failures"])
        assert "sources" in reasons, reasons
        assert "Concept document(s)" in reasons, reasons


def test_sources_denominator_is_concepts_only():
    """A missing `sources` is reported against Concepts, never all documents.

    The old checker said "absent on 1 of 2 document(s)" for this bundle, which
    invited the reader to think a Reference was owed one.
    """
    with tempfile.TemporaryDirectory() as d:
        r = _ov.profile_check(_typed_bundle(d, concept_sources=False))
        line = [f for f in r["level_3_failures"] if f.startswith("sources")]
        assert line == ["sources: absent on 1 of 1 Concept document(s)"], line


def test_reference_missing_a_shared_family_still_fails():
    """The three families References DO carry are still gated on References."""
    with tempfile.TemporaryDirectory() as d:
        b = _typed_bundle(d)
        ref = b / "references" / "samkhya-karika.md"
        ref.write_text(ref.read_text(encoding="utf-8")
                       .replace('okf_profile: "dharma-okf/1.0"\n', ""), encoding="utf-8")
        r = _ov.profile_check(b)
        assert r["level_3"] is False
        assert any("okf_profile" in f for f in r["level_3_failures"]), r["level_3_failures"]
