"""Tests for the advisory persona's doc_lint script (ord-adv-review/scripts/doc_lint.py).

All content is fictional. The script is loaded from its path, as it ships inside a skill folder.
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "personas/advisory/skills/ord-adv-review/scripts/doc_lint.py"

_spec = importlib.util.spec_from_file_location("doc_lint", SCRIPT)
assert _spec is not None and _spec.loader is not None
lint_mod = importlib.util.module_from_spec(_spec)
sys.modules["doc_lint"] = lint_mod  # dataclasses resolve annotations through sys.modules
_spec.loader.exec_module(lint_mod)

TODAY = date(2026, 12, 23)

LONG_CELL = " ".join(["word"] * 35)  # tables are skipped by the sentence check

CLEAN_DOC = """\
001 | Choosing a ticket relay | v1.1 | draft | 2026-12-01 | platform team | board | Internal

## 1. Summary

Pick Aurex Relay. It is cheaper than Kestrel Hub and fits the existing sign-in.

Valid until 2027-06-30.

## 2. Requirements

- Runs on Linux.
- Signs in with SAML.

| option | verdict |
|---|---|
| Aurex Relay | {long_cell} |

```
install the relay
and then configure it
```

<!-- reviewer note
spanning two lines -->

## Revision history

- v1.1: first issued version.

# Annex A — Sources

The pack lists S-01 and REQ-01, which an annex may cite.
""".replace("{long_cell}", LONG_CELL)

CLEAN_PACK = """\
version: 1.0
date: 2026-12-10

## Facts table

| ID | fact | applies to | sources | checked |
|---|---|---|---|---|
| F-01 | Aurex Relay supports SAML 2.0 | Aurex Relay 3 | S-01 | primary |
| F-02 | Kestrel Hub costs $9 per user per month | Kestrel Hub | S-01, S-02 | second source |

## Must-have check

| option | must-have | pass/fail | sources |
|---|---|---|---|
| Aurex Relay | SAML 2.0 | pass | S-01 |

## Sources

| ID | what | publisher | product and version | URL | retrieved | type |
|---|---|---|---|---|---|---|
| S-01 | Aurex datasheet | Aurex Ltd | Aurex Relay 3 | aurex.example/ds | 2026-11-30 | primary |
| S-02 | Kestrel price page | Kestrel Inc | Kestrel Hub | kestrel.example/p | 2026-10-01 | primary |
"""

CLEAN_TRACE = """\
| Section | Requirements | Facts | notes |
|---|---|---|---|
| 1. Summary | REQ-01 | F-01 | |
| Requirements | REQ-01, REQ-02 | F-02 | |
| Revision history | — | — | |
"""

CLEAN_PROJECT = """\
## Requirements
- REQ-01: Must sign in with SAML — owner, 2026-11-01 — active
- REQ-02: Under $10 per user — owner, 2026-11-01 — active
- REQ-03: An old wish — owner, 2026-10-01 — dropped
"""


def write(tmp_path: Path, name: str, text: str) -> Path:
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def run(tmp_path: Path, doc: str = CLEAN_DOC, *, pack: str | None = None,
        trace: str | None = None, project: str | None = None, checks: str | None = None,
        today: date = TODAY, stale_days: int = 180, strict: bool = False) -> list:
    opts = lint_mod.Options(
        document=write(tmp_path, "doc.md", doc),
        pack=write(tmp_path, "pack.md", pack) if pack is not None else None,
        trace=write(tmp_path, "trace.md", trace) if trace is not None else None,
        project=write(tmp_path, "PROJECT.md", project) if project is not None else None,
        checks=write(tmp_path, "checks.toml", checks) if checks is not None else None,
        today=today, stale_days=stale_days, strict_stale=strict)
    return lint_mod.lint(opts)


def codes(findings: list, level: str = "FAIL") -> list[str]:
    return [f.code for f in findings if f.level == level]


def lines_of(findings: list, code: str) -> list[int]:
    return [f.line for f in findings if f.code == code and f.level != "INFO"]


def with_body(extra: str) -> str:
    """The clean document with extra text appended to the summary section."""
    return CLEAN_DOC.replace("## 2. Requirements", f"{extra}\n\n## 2. Requirements")


# ---- the clean baseline --------------------------------------------------------------------------
def test_clean_document_pack_and_trace_have_no_findings(tmp_path):
    found = run(tmp_path, pack=CLEAN_PACK, trace=CLEAN_TRACE, project=CLEAN_PROJECT)
    assert [f.render() for f in found if f.level != "INFO"] == []


def test_clean_run_exits_zero_and_prints_summary_last(tmp_path, capsys):
    doc = write(tmp_path, "doc.md", CLEAN_DOC)
    assert lint_mod.main([str(doc), "--today", "2026-12-23"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert out[-1] == "doc_lint: 0 fail, 0 warn"
    assert out[0].startswith(f"INFO D9 {doc}:0 — body word count ")


# ---- D1 header -----------------------------------------------------------------------------------
@pytest.mark.parametrize("header", [
    "001 | A title | v1.1 | draft | 2026-12-01 | team | board | Internal",
    "| 001 | A title | 2.0 | draft | 2026-12-01 | team | board | Internal |",
    # a project may add fields after the eighth, such as a valid-until date
    "001 | A title | v1.1 | draft | 1 December 2026 | team | board | Internal | 30 June 2027",
])
def test_header_with_eight_fields_and_version_passes(tmp_path, header):
    doc = CLEAN_DOC.replace(CLEAN_DOC.splitlines()[0], header)
    assert "D1" not in codes(run(tmp_path, doc))


@pytest.mark.parametrize("header", [
    "001 | A title | v1.1 | draft | 2026-12-01 | team | board",           # seven fields
    "001 | A title | draft | draft | 2026-12-01 | team | board | Internal",  # no version
    "001 | A title | v1.1 | draft | | team | board | Internal",             # empty field
    "001 | A title | v1.1 | draft | 2026-12-01 | team | board | Internal | | x",  # empty extra
    "Choosing a ticket relay",                                              # no header at all
])
def test_bad_header_fails(tmp_path, header):
    doc = CLEAN_DOC.replace(CLEAN_DOC.splitlines()[0], header)
    assert "D1" in codes(run(tmp_path, doc))


def test_header_below_a_title_fails_but_is_still_used(tmp_path):
    found = run(tmp_path, "# Choosing a ticket relay\n\n" + CLEAN_DOC)
    assert lines_of(found, "D1") == [3]
    assert "D8" not in codes(found, "WARN")  # the version was still read from the header


# ---- D3 hard-wrapped paragraphs ------------------------------------------------------------------
def test_hard_wrapped_paragraph_fails_once_at_first_continuation(tmp_path):
    found = run(tmp_path, with_body("This paragraph was\nwrapped by an editor\nat a fixed width."))
    assert codes(found).count("D3") == 1
    first = CLEAN_DOC.splitlines().index("## 2. Requirements") + 1  # 1-based line of the extra
    assert lines_of(found, "D3") == [first + 1]


def test_hard_wrapped_list_item_fails(tmp_path):
    found = run(tmp_path, with_body("- A list item that\n  carries on below."))
    assert "D3" in codes(found)


@pytest.mark.parametrize("text", [
    "Line one ends in a hard break  \nline two.",
    "Line one ends in a backslash\\\nline two.",
    "- item one\n- item two\n1. numbered",
    "> quoted line\n> quoted line",
    "Setext heading\n---",
])
def test_deliberate_line_structure_is_not_a_wrap(tmp_path, text):
    assert "D3" not in codes(run(tmp_path, with_body(text)))


def test_wrap_in_an_annex_also_fails(tmp_path):
    assert "D3" in codes(run(tmp_path, CLEAN_DOC + "\nWrapped annex\ntext here.\n"))


# ---- D4 internal IDs -----------------------------------------------------------------------------
@pytest.mark.parametrize("ident", ["REQ-01", "F-12", "S-03", "T-10", "DR-004", "ADR-01", "Q-07"])
def test_internal_id_in_body_fails(tmp_path, ident):
    found = run(tmp_path, with_body(f"As {ident} says, Aurex fits."))
    assert "D4" in codes(found)


def test_ids_in_annexes_and_short_numbers_pass(tmp_path):
    found = run(tmp_path, with_body("Model F-1 and the S-3 port are product names."))
    assert "D4" not in codes(found)  # the annex in CLEAN_DOC cites S-01 and REQ-01


# ---- D5 markers ----------------------------------------------------------------------------------
@pytest.mark.parametrize("marker", ["TODO", "TBD", "FIXME", "XXX"])
def test_marker_anywhere_fails(tmp_path, marker):
    assert "D5" in codes(run(tmp_path, CLEAN_DOC + f"\nPrice {marker}.\n"))


def test_lower_case_and_embedded_words_are_not_markers(tmp_path):
    assert "D5" not in codes(run(tmp_path, with_body("The todo list and TODOs are fine.")))


# ---- D6 long sentences ---------------------------------------------------------------------------
def test_sentence_over_thirty_words_warns(tmp_path):
    long = " ".join(["word"] * 31) + "."
    found = run(tmp_path, with_body(long))
    assert codes(found, "WARN") == ["D6"]


def test_sentence_of_thirty_words_passes(tmp_path):
    ok = " ".join(["word"] * 30) + ". " + " ".join(["more"] * 30) + "."
    assert "D6" not in codes(run(tmp_path, with_body(ok)), "WARN")


def test_long_sentence_in_annex_is_not_warned(tmp_path):
    long = " ".join(["word"] * 40) + "."
    assert "D6" not in codes(run(tmp_path, CLEAN_DOC + f"\n{long}\n"), "WARN")


# ---- D7 valid until ------------------------------------------------------------------------------
def test_expired_valid_until_fails(tmp_path):
    found = run(tmp_path, CLEAN_DOC.replace("2027-06-30", "2026-12-01"))
    assert "D7" in codes(found)


def test_today_override_decides_expiry(tmp_path):
    doc = CLEAN_DOC.replace("2027-06-30", "2026-12-01")
    assert "D7" not in codes(run(tmp_path, doc, today=date(2026, 11, 30)))


def test_missing_valid_until_warns(tmp_path):
    found = run(tmp_path, CLEAN_DOC.replace("Valid until 2027-06-30.", "Good for a while."))
    assert codes(found, "WARN") == ["D7"]


def test_valid_until_without_date_warns(tmp_path):
    found = run(tmp_path, CLEAN_DOC.replace("Valid until 2027-06-30.", "Valid until spring."))
    assert codes(found, "WARN") == ["D7"]


def test_valid_until_heading_reads_the_end_date_below(tmp_path):
    heading = "### Valid until\n\nValid as of 2026-01-04, to 2027-06-30."
    doc = CLEAN_DOC.replace("Valid until 2027-06-30.", heading)
    assert "D7" not in codes(run(tmp_path, doc, today=date(2026, 12, 23)))
    assert "D7" in codes(run(tmp_path, doc, today=date(2027, 7, 1)))


def test_long_header_is_not_read_as_a_sentence(tmp_path):
    header = ("001 | A title with quite a few words in it to make the line long | v1.1 | draft | "
              "1 December 2026 | the platform engineering team | the board and the leads | "
              "Internal, contains client names | 30 June 2027 (comparison as of 1 December)")
    found = run(tmp_path, CLEAN_DOC.replace(CLEAN_DOC.splitlines()[0], header))
    assert "D1" not in codes(found)
    assert "D6" not in codes(found, "WARN")


@pytest.mark.parametrize("written", [
    "30 June 2027", "30 Jun 2027", "June 30, 2027", "30 june 2027", "Sept 30, 2027",
])
def test_valid_until_accepts_written_dates(tmp_path, written):
    doc = CLEAN_DOC.replace("Valid until 2027-06-30.", f"**Valid until** {written}.")
    assert "D7" not in codes(run(tmp_path, doc, today=date(2026, 12, 23)))
    assert "D7" in codes(run(tmp_path, doc, today=date(2027, 12, 1)), "FAIL")


def test_valid_until_takes_the_first_date_after_the_words(tmp_path):
    line = "**Valid until** 28 February 2027, for a comparison made on 26 November 2026."
    doc = CLEAN_DOC.replace("Valid until 2027-06-30.", line)
    assert "D7" not in codes(run(tmp_path, doc, today=date(2026, 12, 23)))
    assert "D7" in codes(run(tmp_path, doc, today=date(2027, 3, 1)), "FAIL")


def test_valid_until_ignores_a_date_before_the_words(tmp_path):
    line = "Compared on 2026-01-04; valid until 2027-06-30."
    doc = CLEAN_DOC.replace("Valid until 2027-06-30.", line)
    assert "D7" not in codes(run(tmp_path, doc, today=date(2026, 12, 23)))


def test_valid_until_impossible_written_date_fails(tmp_path):
    doc = CLEAN_DOC.replace("Valid until 2027-06-30.", "Valid until 31 February 2027.")
    found = run(tmp_path, doc)
    assert any("invalid date" in f.message for f in found if f.code == "D7")


# ---- D8 revision history -------------------------------------------------------------------------
def test_missing_revision_history_warns(tmp_path):
    doc = CLEAN_DOC.replace("## Revision history\n\n- v1.1: first issued version.\n", "")
    assert codes(run(tmp_path, doc), "WARN") == ["D8"]


def test_revision_history_without_current_version_warns(tmp_path):
    doc = CLEAN_DOC.replace("- v1.1: first issued version.", "- v1.0: first draft.")
    assert codes(run(tmp_path, doc), "WARN") == ["D8"]


def test_change_note_heading_counts(tmp_path):
    doc = CLEAN_DOC.replace("## Revision history", "## Change note")
    assert "D8" not in codes(run(tmp_path, doc), "WARN")


# ---- D9 word count -------------------------------------------------------------------------------
def test_word_count_is_reported(tmp_path):
    info = [f for f in run(tmp_path) if f.code == "D9"]
    assert len(info) == 1 and info[0].level == "INFO"


def test_word_budget_exceeded_fails(tmp_path):
    assert "D9" in codes(run(tmp_path, checks="max_body_words = 20\n"))


def test_word_budget_kept_passes(tmp_path):
    assert "D9" not in codes(run(tmp_path, checks="max_body_words = 5000\n"))


def test_annex_heading_override_moves_the_body_boundary(tmp_path):
    doc = CLEAN_DOC.replace("# Annex A — Sources", "## Bijlage A")
    assert "D4" in codes(run(tmp_path, doc))
    assert "D4" not in codes(run(tmp_path, doc, checks="annex_heading = '^##\\s+Bijlage'\n"))


# ---- P1 facts cite sources -----------------------------------------------------------------------
def test_fact_without_source_fails(tmp_path):
    pack = CLEAN_PACK.replace("| Aurex Relay 3 | S-01 | primary |", "| Aurex Relay 3 | | primary |")
    assert codes(run(tmp_path, pack=pack)) == ["P1"]


def test_fact_citing_unknown_source_fails(tmp_path):
    pack = CLEAN_PACK.replace("S-01, S-02", "S-01, S-09")
    found = run(tmp_path, pack=pack)
    assert codes(found) == ["P1"]
    assert "S-09" in next(f.message for f in found if f.code == "P1")


# ---- P2 must-have rows cite sources --------------------------------------------------------------
def test_must_have_row_without_source_fails(tmp_path):
    pack = CLEAN_PACK.replace("| SAML 2.0 | pass | S-01 |", "| SAML 2.0 | pass | datasheet |")
    assert codes(run(tmp_path, pack=pack)) == ["P2"]


# ---- P3 sources retrieved ------------------------------------------------------------------------
@pytest.mark.parametrize("value", ["last week", "2026-13-01", ""])
def test_source_without_valid_retrieval_date_fails(tmp_path, value):
    pack = CLEAN_PACK.replace("| 2026-11-30 |", f"| {value} |")
    assert codes(run(tmp_path, pack=pack)) == ["P3"]


def test_stale_source_warns_and_oldest_is_reported(tmp_path):
    found = run(tmp_path, pack=CLEAN_PACK, stale_days=60)
    assert codes(found, "WARN") == ["P3"] and codes(found) == []
    assert any(f.level == "INFO" and "2026-10-01 (S-02)" in f.message for f in found)


def test_strict_stale_turns_the_warning_into_a_failure(tmp_path):
    found = run(tmp_path, pack=CLEAN_PACK, stale_days=60, strict=True)
    assert codes(found) == ["P3"] and codes(found, "WARN") == []


# ---- trace checks --------------------------------------------------------------------------------
def test_trace_without_table_fails(tmp_path):
    assert codes(run(tmp_path, trace="| a | b |\n|---|---|\n| x | y |\n")) == ["T0"]


def test_trace_section_matching_no_heading_fails(tmp_path):
    trace = CLEAN_TRACE + "| 9. Pricing | | |\n"
    assert codes(run(tmp_path, trace=trace)) == ["T1"]


def test_trace_matches_headings_without_numbering(tmp_path):
    trace = CLEAN_TRACE.replace("| Requirements | REQ", "| 2. REQUIREMENTS | REQ")
    assert codes(run(tmp_path, trace=trace)) == []


def test_traced_requirement_missing_from_project_fails(tmp_path):
    trace = CLEAN_TRACE.replace("REQ-01, REQ-02", "REQ-01, REQ-02, REQ-07")
    assert codes(run(tmp_path, trace=trace, project=CLEAN_PROJECT)) == ["T2"]


def test_active_requirement_traced_nowhere_fails(tmp_path):
    trace = CLEAN_TRACE.replace("REQ-01, REQ-02", "REQ-01")
    found = run(tmp_path, trace=trace, project=CLEAN_PROJECT)
    assert codes(found) == ["T2"]
    assert "REQ-02" in next(f.message for f in found if f.code == "T2")


def test_dropped_requirement_need_not_be_traced(tmp_path):
    assert "T2" not in codes(run(tmp_path, trace=CLEAN_TRACE, project=CLEAN_PROJECT))


def test_traced_fact_missing_from_pack_fails(tmp_path):
    trace = CLEAN_TRACE.replace("| F-02 |", "| F-02, F-05 |")
    assert codes(run(tmp_path, pack=CLEAN_PACK, trace=trace)) == ["T3"]


def test_untraced_body_heading_warns(tmp_path):
    trace = CLEAN_TRACE.replace("| Revision history | — | — | |\n", "")
    found = run(tmp_path, trace=trace)
    assert codes(found, "WARN") == ["T4"]


# ---- project checks ------------------------------------------------------------------------------
def test_forbidden_pattern_fails_per_hit_with_line(tmp_path):
    checks = "[[forbid]]\npattern = '(?i)\\bcheaper\\b'\nmessage = 'show the numbers'\n"
    found = run(tmp_path, checks=checks)
    hit = CLEAN_DOC.splitlines().index(next(x for x in CLEAN_DOC.splitlines() if "cheaper" in x))
    assert lines_of(found, "C1") == [hit + 1]


def test_forbid_respects_scope(tmp_path):
    body_only = "[[forbid]]\npattern = 'annex may cite'\n"
    annexes = "[[forbid]]\npattern = 'annex may cite'\nscope = 'annexes'\n"
    assert "C1" not in codes(run(tmp_path, checks=body_only))
    assert "C1" in codes(run(tmp_path, checks=annexes))


def test_required_pattern_missing_fails_and_present_passes(tmp_path):
    missing = "[[require]]\npattern = 'Kestrel Hub is out'\nscope = 'all'\n"
    present = "[[require]]\npattern = 'Pick Aurex'\n"
    assert codes(run(tmp_path, checks=missing)) == ["C2"]
    assert codes(run(tmp_path, checks=present)) == []


@pytest.mark.parametrize("checks", [
    "max_body_words = \n",                              # invalid TOML
    "[[forbid]]\npattern = '(unclosed'\n",              # invalid regex
    "annex_heading = '[bad'\n",                         # invalid regex
    "max_words = 10\n",                                 # unknown key
    "[[forbid]]\npattern = 'x'\nscope = 'everywhere'\n",  # bad scope
    "max_body_words = 'many'\n",                        # wrong type
])
def test_bad_checks_file_exits_two(tmp_path, capsys, checks):
    doc = write(tmp_path, "doc.md", CLEAN_DOC)
    toml = write(tmp_path, "checks.toml", checks)
    assert lint_mod.main([str(doc), "--checks", str(toml)]) == 2
    assert "doc_lint: error:" in capsys.readouterr().err


# ---- exit codes and the command line -------------------------------------------------------------
def test_any_failure_exits_one(tmp_path, capsys):
    doc = write(tmp_path, "doc.md", with_body("Wrapped\nparagraph."))
    assert lint_mod.main([str(doc), "--today", "2026-12-23"]) == 1
    out = capsys.readouterr().out.splitlines()
    assert out[-1] == "doc_lint: 1 fail, 0 warn"
    assert any(line.startswith(f"FAIL D3 {doc}:") for line in out)


def test_missing_file_exits_two(tmp_path, capsys):
    assert lint_mod.main([str(tmp_path / "nope.md")]) == 2
    assert "cannot read" in capsys.readouterr().err


@pytest.mark.parametrize("args", [["--today", "23-12-2026"], ["--stale-days", "-1"], []])
def test_usage_errors_exit_two(tmp_path, args):
    argv = [str(write(tmp_path, "doc.md", CLEAN_DOC)), *args] if args else []
    with pytest.raises(SystemExit) as exc:
        lint_mod.main(argv)
    assert exc.value.code == 2


def test_script_runs_as_a_program(tmp_path):
    doc = write(tmp_path, "doc.md", with_body("Wrapped\nparagraph with TODO."))
    proc = subprocess.run([sys.executable, str(SCRIPT), str(doc), "--today", "2026-12-23"],
                          capture_output=True, text=True, encoding="utf-8", timeout=30,
                          check=False)
    assert proc.returncode == 1
    lines = proc.stdout.splitlines()
    assert lines[-1] == "doc_lint: 2 fail, 0 warn"
    assert {line.split()[1] for line in lines if line.startswith("FAIL")} == {"D3", "D5"}
