#!/usr/bin/env python3
"""doc_lint — mechanical checks of an advisory document's Markdown source, its research pack,
a trace file and the project's own rules. Stdlib only (Python 3.11+), so it runs under any agent.

Usage:
  python3 doc_lint.py DOCUMENT.md [--pack PACK.md] [--trace TRACE.md] [--project agent/PROJECT.md]
                      [--checks CHECKS.toml] [--today YYYY-MM-DD] [--stale-days 180]
                      [--strict-stale]

Output: one finding per line, `LEVEL CODE FILE:LINE — message` with LEVEL one of FAIL, WARN,
INFO (line 0 means the whole file), then a last line `doc_lint: N fail, M warn`.
Exit: 0 no FAIL · 1 at least one FAIL · 2 usage error, unreadable file, bad TOML or bad regex.

Parts of the document: the header is the first non-blank line. The body runs from the line after
the header to the first annex heading (default `^#{1,2}\\s+(Annex|Appendix)\\b`, case-insensitive,
or `annex_heading` from the checks file); everything from that heading on is the annexes.
Fenced code blocks (``` or ~~~) and HTML comments are never read as prose.

Document checks (always run):
  D1 FAIL  The first non-blank line is the header `id | title | version | status | date | owner |
           audience | classification`: at least eight pipe-separated, non-empty fields, the
           version like `v1.2` or `1.2`. A project may add fields after the eighth (a "valid
           until" date, say). If the header sits lower down, the FAIL names its line and the rest
           of the checks use it.
  D3 FAIL  A hard-wrapped paragraph: a prose line that continues the prose, list item or quote on
           the line above. One finding per paragraph, at its first continuation line. Lines
           ending in a deliberate hard break (two spaces or a backslash) are allowed. Whole file.
  D4 FAIL  An internal ID (REQ-, F-, S-, T-, DR-, ADR-, Q- with two or more digits) in the body.
           Annexes may cite them.
  D5 FAIL  A TODO, TBD, FIXME or XXX marker (upper case, whole word) anywhere in the file.
  D6 WARN  A sentence of more than 30 words in body prose (headings, tables and code skipped).
  D7 FAIL  The "valid until" date (the first date after the words "valid until" on that line;
           when "valid until" is a heading without a date, the last date on the next non-blank
           line) is before today (--today). A date is
           YYYY-MM-DD or written out in English: `28 February 2027`, `28 Feb 2027` or
           `February 28, 2027`. WARN when no "valid until" line exists or it carries no date.
  D8 WARN  No heading containing "revision history" or "change note"; or the header's version
           does not appear in that section.
  D9 INFO  The body word count; FAIL when `max_body_words` is set and exceeded.

Pack checks (--pack), on the research pack's Markdown tables:
  P1 FAIL  A facts row (`| F-NN | fact | applies to | sources | checked |`) cites no S-NN in its
           sources column, or cites an S-NN that is not in the sources table.
  P2 FAIL  In a table whose header row names "must-have" and "sources", a data row whose last
           cell cites no S-NN.
  P3 FAIL  A sources row (`| S-NN | what | publisher | product | URL | retrieved | type |`) whose
           retrieved field is not a valid YYYY-MM-DD date. WARN (FAIL with --strict-stale) when it
           is more than --stale-days (default 180) before today. INFO the oldest retrieval date.

Trace checks (--trace): a Markdown table whose header row holds the columns `section`,
`requirements` and `facts` (case-insensitive, any order, extra columns allowed).
  T0 FAIL  No such table in the trace file.
  T1 FAIL  A section cell matches no heading in the document. Both sides are compared without `#`,
           leading numbering ("3.", "3.2"), emphasis marks and case.
  T2 FAIL  (with --project) A REQ-NN in the trace that PROJECT.md does not list (`- REQ-NN: ...`);
           or a PROJECT.md requirement whose line ends in the status `active` that the trace
           never names ("requirement traced nowhere").
  T3 FAIL  (with --pack) An F-NN in the trace that is not in the pack's facts table.
  T4 WARN  A body heading of level 1 or 2 that has no row in the trace.

Project checks (--checks FILE.toml), written by the project itself:
  annex_heading = '^#\\s+Annex'      # optional regex, replaces the default annex heading
  max_body_words = 5000             # optional, turns D9 into a budget
  [[forbid]]                        # C1 FAIL for every match, with its line
  pattern = '(?i)\\bexample\\b'       # Python regex, matched line by line
  scope = "body"                    # body | annexes | all (default body)
  message = "why it is forbidden"
  [[require]]                       # C2 FAIL when the pattern matches no line in its scope
  pattern = '...'
  scope = "body"
  message = "why it is required"
Unknown keys, a wrong type or an invalid regex stop the run with exit 2.
"""
from __future__ import annotations

import argparse
import io
import re
import sys
import tomllib
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

HEADER_FIELDS = ("id", "title", "version", "status", "date", "owner", "audience",
                 "classification")
HEADER_SEARCH_LINES = 20
VERSION_RE = re.compile(r"v?\d+\.\d+(?:\.\d+)?")
DEFAULT_ANNEX = re.compile(r"^#{1,2}\s+(Annex|Appendix)\b", re.IGNORECASE)
INTERNAL_ID_RE = re.compile(r"\b(?:REQ|F|S|T|DR|ADR|Q)-\d{2,}\b")
MARKER_RE = re.compile(r"\b(?:TODO|TBD|FIXME|XXX)\b")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
MONTHS = {name: n for n, names in enumerate(
    (("january", "jan"), ("february", "feb"), ("march", "mar"), ("april", "apr"), ("may",),
     ("june", "jun"), ("july", "jul"), ("august", "aug"), ("september", "sep", "sept"),
     ("october", "oct"), ("november", "nov"), ("december", "dec")), start=1) for name in names}
_MONTH = "|".join(sorted(MONTHS, key=len, reverse=True))
ANY_DATE_RE = re.compile(
    r"\b(?:(?P<iso>\d{4}-\d{2}-\d{2})"
    rf"|(?P<d1>\d{{1,2}})\s+(?P<m1>{_MONTH})\.?,?\s+(?P<y1>\d{{4}})"
    rf"|(?P<m2>{_MONTH})\.?\s+(?P<d2>\d{{1,2}}),?\s+(?P<y2>\d{{4}}))\b",
    re.IGNORECASE)
SOURCE_ID_RE = re.compile(r"\bS-\d+\b")
FACT_ID_RE = re.compile(r"\bF-\d+\b")
REQ_ID_RE = re.compile(r"\bREQ-\d+\b")
PROJECT_REQ_RE = re.compile(r"^\s*-\s*(REQ-\d+):(.*)$")
ACTIVE_RE = re.compile(r"\bactive\s*$", re.IGNORECASE)
REVISION_RE = re.compile(r"revision history|change note", re.IGNORECASE)
VALID_UNTIL = "valid until"
MAX_SENTENCE_WORDS = 30
DEFAULT_STALE_DAYS = 180
SENTENCE_PREVIEW_WORDS = 8

FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
LIST_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])(?:\s+|$)")
RULE_RE = re.compile(r"^\s*(?:=+|(?:[-_*]\s*){3,})\s*$")
SEPARATOR_RE = re.compile(r"^\s*\|?[\s:|-]*-[\s:|-]*$")
CELL_SPLIT_RE = re.compile(r"(?<!\\)\|")
NUMBERING_RE = re.compile(r"^\d+(?:\.\d+)*\.?\s+")
WORD_RE = re.compile(r"\w")

CONTINUABLE = frozenset({"prose", "list", "quote"})
SCOPES = frozenset({"body", "annexes", "all"})
RULE_KEYS = frozenset({"pattern", "scope", "message"})
TOP_KEYS = frozenset({"annex_heading", "max_body_words", "forbid", "require"})


class LintError(Exception):
    """A usage, file or configuration error: the run stops with exit code 2."""


@dataclass(frozen=True)
class Finding:
    """One line of output."""

    level: str
    code: str
    path: str
    line: int
    message: str

    def render(self) -> str:
        """Return the finding as one output line."""
        return f"{self.level} {self.code} {self.path}:{self.line} — {self.message}"


@dataclass(frozen=True)
class Rule:
    """A forbid or require rule from the project's checks file."""

    kind: str
    pattern: re.Pattern[str]
    scope: str
    message: str


@dataclass(frozen=True)
class Config:
    """The project's checks file, parsed and validated."""

    annex_heading: re.Pattern[str] = DEFAULT_ANNEX
    max_body_words: int | None = None
    rules: tuple[Rule, ...] = ()


@dataclass
class Document:
    """A Markdown document split into lines, line kinds, header, body and annexes."""

    path: str
    lines: list[str]
    kinds: list[str]
    header_idx: int | None = None
    header: list[str] = field(default_factory=list)
    body: range = range(0)
    annexes: range = range(0)

    def headings(self, within: Iterable[int] | None = None) -> list[tuple[int, int, str]]:
        """Return (index, level, text) for each heading, optionally only within some lines."""
        indexes = range(len(self.lines)) if within is None else within
        out = []
        for i in indexes:
            if self.kinds[i] == "heading":
                match = HEADING_RE.match(self.lines[i])
                if match:
                    out.append((i, len(match.group(1)), match.group(2)))
        return out


@dataclass
class Report:
    """Collects findings for one run."""

    findings: list[Finding] = field(default_factory=list)

    def add(self, level: str, code: str, path: str, line: int, message: str) -> None:
        """Record one finding; line is 1-based, 0 for the whole file."""
        self.findings.append(Finding(level, code, path, line, message))


# ---- reading ------------------------------------------------------------------------------------
def read_text(path: Path) -> str:
    """Read a UTF-8 text file, turning any failure into a LintError."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise LintError(f"cannot read {path}: {exc}") from exc


def classify_line(stripped: str) -> str:
    """Return the block kind of a line that is outside code and comments."""
    if not stripped:
        return "blank"
    if HEADING_RE.match(stripped):
        return "heading"
    if stripped.startswith("|"):
        return "table"
    if RULE_RE.match(stripped):
        return "rule"
    if LIST_RE.match(stripped):
        return "list"
    if stripped.startswith(">"):
        return "quote"
    return "prose"


def classify(lines: Sequence[str]) -> list[str]:
    """Return one kind per line: blank, fence, code, comment, heading, table, rule, list,
    quote or prose."""
    kinds: list[str] = []
    fence: str | None = None
    in_comment = False
    for line in lines:
        stripped = line.strip()
        fence_match = FENCE_RE.match(line)
        if fence is not None:
            kinds.append("fence" if fence_match and fence_match.group(1) == fence else "code")
            if fence_match and fence_match.group(1) == fence:
                fence = None
        elif in_comment or stripped.startswith("<!--"):
            kinds.append("comment")
            in_comment = "-->" not in stripped.split("<!--", 1)[-1]
        elif fence_match:
            kinds.append("fence")
            fence = fence_match.group(1)
        else:
            kinds.append(classify_line(stripped))
    return kinds


def header_fields(line: str) -> list[str] | None:
    """Split a header candidate into its fields, or return None if it has no pipes."""
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|"):
        text = text[:-1]
    if "|" not in text:
        return None
    return [cell.strip() for cell in CELL_SPLIT_RE.split(text)]


def find_header(lines: Sequence[str], kinds: Sequence[str]) -> int | None:
    """Return the index of the first header line (eight or more fields) near the top, if any."""
    for i, line in enumerate(lines[:HEADER_SEARCH_LINES]):
        if kinds[i] in ("code", "fence", "comment"):
            continue
        table_start = i + 1 < len(lines) and SEPARATOR_RE.match(lines[i + 1])
        if kinds[i] == "table" and (table_start or (i and kinds[i - 1] == "table")):
            continue
        if kinds[i] == "heading" and i and lines[i].lstrip().startswith("##"):
            return None
        fields = header_fields(line)
        if fields is not None and len(fields) >= len(HEADER_FIELDS):
            return i
    return None


def load_document(path: Path, config: Config, report: Report) -> Document:
    """Read the document, locate header, body and annexes, and run the D1 check."""
    lines = read_text(path).splitlines()
    doc = Document(str(path), lines, classify(lines))
    first = next((i for i, line in enumerate(lines) if line.strip()), None)
    idx = find_header(lines, doc.kinds)
    check_header(doc, first, idx, report)
    if idx is not None:
        doc.header_idx = idx
        doc.header = header_fields(lines[idx]) or []
        doc.kinds[idx] = "header"
    start = 0 if idx is None else idx + 1
    annex = next((i for i in range(start, len(lines))
                  if doc.kinds[i] == "heading" and config.annex_heading.search(lines[i])),
                 len(lines))
    doc.body = range(start, annex)
    doc.annexes = range(annex, len(lines))
    return doc


# ---- document checks ----------------------------------------------------------------------------
def check_header(doc: Document, first: int | None, idx: int | None, report: Report) -> None:
    """D1: the first non-blank line is the header (eight or more fields) with a version number."""
    expected = " | ".join(HEADER_FIELDS)
    if idx is None:
        report.add("FAIL", "D1", doc.path, (first or 0) + 1 if first is not None else 0,
                   f"no header line `{expected}` found; it must be the first non-blank line")
        return
    if idx != first:
        report.add("FAIL", "D1", doc.path, idx + 1,
                   f"header found here, but it must be the first non-blank line (line "
                   f"{(first or 0) + 1})")
    fields = header_fields(doc.lines[idx]) or []
    names = list(HEADER_FIELDS) + [f"field {n}" for n in range(len(HEADER_FIELDS) + 1,
                                                                 len(fields) + 1)]
    for name, value in zip(names, fields, strict=True):
        if not value:
            report.add("FAIL", "D1", doc.path, idx + 1, f"header field `{name}` is empty")
    version = fields[HEADER_FIELDS.index("version")]
    if version and not VERSION_RE.fullmatch(version):
        report.add("FAIL", "D1", doc.path, idx + 1,
                   f"header version `{version}` does not look like v1.2 or 1.2")


def hard_break(line: str) -> bool:
    """True when a line ends in a deliberate Markdown hard line break."""
    return line.endswith("  ") or line.rstrip().endswith("\\")


def check_wrapped(doc: Document, report: Report) -> None:
    """D3: no paragraph is hard-wrapped across source lines."""
    kinds, lines = doc.kinds, doc.lines
    i = 1
    while i < len(lines):
        if kinds[i] == "prose" and kinds[i - 1] in CONTINUABLE and not hard_break(lines[i - 1]):
            end = i
            while end + 1 < len(lines) and kinds[end + 1] == "prose" and not hard_break(lines[end]):
                end += 1
            report.add("FAIL", "D3", doc.path, i + 1,
                       f"paragraph hard-wrapped: lines {i}–{end + 1} are one paragraph; "
                       "join them into one line")
            i = end + 1
        else:
            i += 1


def check_internal_ids(doc: Document, report: Report) -> None:
    """D4: no internal IDs in the body."""
    for i in doc.body:
        if doc.kinds[i] == "comment":
            continue
        for match in INTERNAL_ID_RE.finditer(doc.lines[i]):
            report.add("FAIL", "D4", doc.path, i + 1,
                       f"internal ID `{match.group(0)}` in the body; say it in words or move it "
                       "to an annex")


def check_markers(doc: Document, report: Report) -> None:
    """D5: no TODO, TBD, FIXME or XXX markers anywhere."""
    for i, line in enumerate(doc.lines):
        for match in MARKER_RE.finditer(line):
            report.add("FAIL", "D5", doc.path, i + 1, f"marker `{match.group(0)}` left in the text")


def prose_units(doc: Document) -> list[tuple[int, str]]:
    """Return (index, text) for each body paragraph, list item or quote, markers stripped."""
    units: list[tuple[int, str]] = []
    previous = "blank"
    for i in doc.body:
        kind, text = doc.kinds[i], doc.lines[i].strip()
        if kind not in CONTINUABLE:
            previous = kind
            continue
        text = LIST_RE.sub("", text, count=1) if kind == "list" else text.lstrip("> ")
        starts_new = kind == "list" or previous not in CONTINUABLE or (
            kind == "quote" and previous != "quote")
        if starts_new or not units:
            units.append((i, text))
        else:
            units[-1] = (units[-1][0], f"{units[-1][1]} {text}")
        previous = kind
    return units


def check_sentences(doc: Document, report: Report) -> None:
    """D6: no sentence in body prose over the word limit."""
    for i, text in prose_units(doc):
        for sentence in re.split(r"(?<=[.!?])\s+", text):
            words = [w for w in sentence.split() if WORD_RE.search(w)]
            if len(words) > MAX_SENTENCE_WORDS:
                preview = " ".join(words[:SENTENCE_PREVIEW_WORDS])
                report.add("WARN", "D6", doc.path, i + 1,
                           f"sentence of {len(words)} words (over {MAX_SENTENCE_WORDS}): "
                           f"\"{preview} ...\"")


def parse_date(match: re.Match[str]) -> date:
    """Turn an ANY_DATE_RE match into a date; ValueError when no such day exists."""
    if match.group("iso"):
        return date.fromisoformat(match.group("iso"))
    if match.group("m1"):
        day, month, year = match.group("d1"), match.group("m1"), match.group("y1")
    else:
        day, month, year = match.group("d2"), match.group("m2"), match.group("y2")
    return date(int(year), MONTHS[month.lower().rstrip(".")], int(day))


def check_valid_until(doc: Document, today: date, report: Report) -> None:
    """D7: the "valid until" date exists and is not in the past."""
    seen = False
    for i, line in enumerate(doc.lines):
        position = line.lower().find(VALID_UNTIL)
        if position < 0 or doc.kinds[i] in ("code", "comment"):
            continue
        seen = True
        after = line[position + len(VALID_UNTIL):]
        dates = list(ANY_DATE_RE.finditer(after))
        # "Valid until <date>, for a comparison made on <date>": the first date is the end date.
        match = dates[0] if dates else None
        if match is None and doc.kinds[i] == "heading":
            # "### Valid until" as a heading: the date sits on the next non-blank line, and in
            # "Valid as of <date>, to <date>" the last date is the end date.
            following = next((s for s in doc.lines[i + 1:] if s.strip()), "")
            dates = list(ANY_DATE_RE.finditer(following))
            match = dates[-1] if dates else None
        if match is None:
            report.add("WARN", "D7", doc.path, i + 1, "\"valid until\" line carries no date")
            continue
        try:
            until = parse_date(match)
        except ValueError:
            report.add("FAIL", "D7", doc.path, i + 1, f"invalid date `{match.group(0)}`")
            continue
        if until < today:
            report.add("FAIL", "D7", doc.path, i + 1,
                       f"document expired: valid until {until}, today is {today}")
    if not seen:
        report.add("WARN", "D7", doc.path, 0, "no \"valid until\" line with a date")


def check_revision_history(doc: Document, report: Report) -> None:
    """D8: a revision history exists and names the header's version."""
    headings = doc.headings()
    found = [(n, (i, level)) for n, (i, level, text) in enumerate(headings)
             if REVISION_RE.search(text)]
    if not found:
        report.add("WARN", "D8", doc.path, 0, "no \"revision history\" or \"change note\" heading")
        return
    if not doc.header:
        return
    n, (start, level) = found[0]
    end = next((i for i, lvl, _ in headings[n + 1:] if lvl <= level), len(doc.lines))
    version = doc.header[HEADER_FIELDS.index("version")]
    bare = version.lstrip("vV")
    pattern = re.compile(rf"\bv?{re.escape(bare)}(?!\.?\d)", re.IGNORECASE)
    if bare and not any(pattern.search(line) for line in doc.lines[start + 1:end]):
        report.add("WARN", "D8", doc.path, start + 1,
                   f"header version `{version}` does not appear under this heading")


def count_words(lines: Iterable[str]) -> int:
    """Count the tokens that hold a letter or digit."""
    return sum(1 for line in lines for token in line.split() if WORD_RE.search(token))


def check_word_count(doc: Document, config: Config, report: Report) -> None:
    """D9: report the body word count and enforce the budget if one is set."""
    words = count_words(doc.lines[i] for i in doc.body if doc.kinds[i] != "comment")
    report.add("INFO", "D9", doc.path, 0, f"body word count {words}")
    if config.max_body_words is not None and words > config.max_body_words:
        report.add("FAIL", "D9", doc.path, 0,
                   f"body has {words} words, over the budget of {config.max_body_words}")


# ---- tables -------------------------------------------------------------------------------------
def split_cells(line: str) -> list[str]:
    """Split a Markdown table row into stripped cells."""
    text = line.strip()
    text = text[1:] if text.startswith("|") else text
    text = text[:-1] if text.endswith("|") and not text.endswith("\\|") else text
    return [cell.strip() for cell in CELL_SPLIT_RE.split(text)]


def row_id(cells: Sequence[str]) -> str:
    """Return the first cell without emphasis or code marks."""
    return cells[0].strip("*_` ") if cells else ""


def table_rows(lines: Sequence[str]) -> list[tuple[int, list[str]]]:
    """Return (index, cells) for every table row outside code blocks."""
    kinds = classify(lines)
    return [(i, split_cells(line)) for i, line in enumerate(lines) if kinds[i] == "table"]


def tables(lines: Sequence[str]) -> list[tuple[list[str], list[tuple[int, list[str]]]]]:
    """Return (header cells, data rows) for each table that has a separator row."""
    kinds = classify(lines)
    out = []
    i = 0
    while i < len(lines):
        if kinds[i] != "table":
            i += 1
            continue
        end = i
        while end + 1 < len(lines) and kinds[end + 1] == "table":
            end += 1
        if end > i and SEPARATOR_RE.match(lines[i + 1]):
            rows = [(j, split_cells(lines[j])) for j in range(i + 2, end + 1)]
            out.append(([c.lower() for c in split_cells(lines[i])], rows))
        i = end + 1
    return out


# ---- pack checks --------------------------------------------------------------------------------
@dataclass
class Pack:
    """The facts and sources of a research pack, by ID."""

    path: str
    lines: list[str]
    facts: dict[str, int] = field(default_factory=dict)
    sources: dict[str, int] = field(default_factory=dict)


def load_pack(path: Path) -> Pack:
    """Read a research pack and index its facts and sources rows."""
    lines = read_text(path).splitlines()
    pack = Pack(str(path), lines)
    for i, cells in table_rows(lines):
        ident = row_id(cells)
        if re.fullmatch(r"F-\d+", ident):
            pack.facts.setdefault(ident, i)
        elif re.fullmatch(r"S-\d+", ident):
            pack.sources.setdefault(ident, i)
    return pack


def check_facts(pack: Pack, report: Report) -> None:
    """P1: every fact cites a source, and every cited source exists."""
    for i, cells in table_rows(pack.lines):
        ident = row_id(cells)
        if not re.fullmatch(r"F-\d+", ident):
            continue
        cited = SOURCE_ID_RE.findall(cells[3]) if len(cells) > 3 else []
        if not cited:
            report.add("FAIL", "P1", pack.path, i + 1, f"{ident} cites no source (S-NN)")
        for source in cited:
            if source not in pack.sources:
                report.add("FAIL", "P1", pack.path, i + 1,
                           f"{ident} cites {source}, which is not in the sources table")


def check_must_haves(pack: Pack, report: Report) -> None:
    """P2: every row of a must-have table cites a source in its last cell."""
    for header, rows in tables(pack.lines):
        if not (any("must-have" in c for c in header) and any("sources" in c for c in header)):
            continue
        for i, cells in rows:
            if not SOURCE_ID_RE.search(cells[-1]):
                report.add("FAIL", "P2", pack.path, i + 1,
                           f"must-have row `{' | '.join(cells[:2])}` cites no source (S-NN)")


def check_sources(pack: Pack, today: date, stale_days: int, strict: bool,
                  report: Report) -> None:
    """P3: every source has a valid retrieval date that is not stale."""
    oldest: tuple[date, str] | None = None
    for i, cells in table_rows(pack.lines):
        ident = row_id(cells)
        if not re.fullmatch(r"S-\d+", ident):
            continue
        cell = cells[5] if len(cells) > 5 else ""
        match = DATE_RE.search(cell)
        try:
            retrieved = date.fromisoformat(match.group(0)) if match else None
        except ValueError:
            retrieved = None
        if retrieved is None:
            report.add("FAIL", "P3", pack.path, i + 1,
                       f"{ident} retrieved field `{cell}` is not a YYYY-MM-DD date")
            continue
        if oldest is None or retrieved < oldest[0]:
            oldest = (retrieved, ident)
        age = (today - retrieved).days
        if age > stale_days:
            report.add("FAIL" if strict else "WARN", "P3", pack.path, i + 1,
                       f"{ident} retrieved {retrieved}, {age} days ago (over {stale_days})")
    if oldest is not None:
        report.add("INFO", "P3", pack.path, 0, f"oldest retrieval {oldest[0]} ({oldest[1]})")


# ---- trace checks -------------------------------------------------------------------------------
def normalise_heading(text: str) -> str:
    """Strip #, numbering, emphasis and case from a heading or section name."""
    text = re.sub(r"^\s*#+\s*", "", text)
    text = re.sub(r"[*_`]", "", text).strip()
    text = NUMBERING_RE.sub("", text)
    return " ".join(text.split()).lower()


@dataclass
class TraceRow:
    """One row of the trace table."""

    line: int
    section: str
    requirements: list[str]
    facts: list[str]


def cell_at(cells: Sequence[str], n: int) -> str:
    """Return cell n of a row, or an empty string when the row is short."""
    return cells[n] if n < len(cells) else ""


def load_trace(path: Path) -> list[TraceRow] | None:
    """Return the rows of the trace table, or None if the file has none."""
    for header, rows in tables(read_text(path).splitlines()):
        if not {"section", "requirements", "facts"} <= set(header):
            continue
        sec, req, fac = (header.index(name) for name in ("section", "requirements", "facts"))
        return [TraceRow(i + 1, cell_at(cells, sec), REQ_ID_RE.findall(cell_at(cells, req)),
                         FACT_ID_RE.findall(cell_at(cells, fac))) for i, cells in rows]
    return None


def check_trace(doc: Document, trace_path: Path, rows: list[TraceRow], report: Report) -> None:
    """T1 and T4: trace sections match headings, and body headings are traced."""
    path = str(trace_path)
    headings = {normalise_heading(text) for _, _, text in doc.headings()}
    traced = {normalise_heading(row.section) for row in rows}
    for row in rows:
        if normalise_heading(row.section) not in headings:
            report.add("FAIL", "T1", path, row.line,
                       f"section `{row.section}` matches no heading in {doc.path}")
    for i, level, text in doc.headings(doc.body):
        if level <= 2 and normalise_heading(text) not in traced:
            report.add("WARN", "T4", doc.path, i + 1, f"heading `{text}` has no row in {path}")


def check_trace_requirements(trace_path: Path, rows: list[TraceRow], project_path: Path,
                             report: Report) -> None:
    """T2: traced requirements exist, and every active requirement is traced."""
    known: dict[str, tuple[int, bool]] = {}
    for i, line in enumerate(read_text(project_path).splitlines()):
        match = PROJECT_REQ_RE.match(line)
        if match:
            known.setdefault(match.group(1), (i + 1, bool(ACTIVE_RE.search(match.group(2)))))
    traced = {req for row in rows for req in row.requirements}
    for row in rows:
        for req in row.requirements:
            if req not in known:
                report.add("FAIL", "T2", str(trace_path), row.line,
                           f"{req} is not listed in {project_path}")
    for req, (where, active) in sorted(known.items()):
        if active and req not in traced:
            report.add("FAIL", "T2", str(project_path), where,
                       f"{req} is active but traced nowhere in {trace_path}")


def check_trace_facts(trace_path: Path, rows: list[TraceRow], pack: Pack,
                      report: Report) -> None:
    """T3: every traced fact exists in the pack's facts table."""
    for row in rows:
        for fact in row.facts:
            if fact not in pack.facts:
                report.add("FAIL", "T3", str(trace_path), row.line,
                           f"{fact} is not in the facts table of {pack.path}")


# ---- project checks -----------------------------------------------------------------------------
def compile_pattern(pattern: object, where: str, flags: int = 0) -> re.Pattern[str]:
    """Compile a regex from the checks file, or raise a LintError naming where it came from."""
    if not isinstance(pattern, str):
        raise LintError(f"{where}: pattern must be a string")
    try:
        return re.compile(pattern, flags)
    except re.error as exc:
        raise LintError(f"{where}: invalid regex {pattern!r}: {exc}") from exc


def parse_rule(kind: str, n: int, entry: object, path: Path) -> Rule:
    """Validate one [[forbid]] or [[require]] table."""
    where = f"{path}: [[{kind}]] #{n + 1}"
    if not isinstance(entry, dict):
        raise LintError(f"{where}: must be a table")
    unknown = set(entry) - RULE_KEYS
    if unknown:
        raise LintError(f"{where}: unknown key(s) {', '.join(sorted(unknown))}")
    scope = entry.get("scope", "body")
    if scope not in SCOPES:
        raise LintError(f"{where}: scope must be one of {', '.join(sorted(SCOPES))}")
    message = entry.get("message", "")
    if not isinstance(message, str):
        raise LintError(f"{where}: message must be a string")
    if "pattern" not in entry:
        raise LintError(f"{where}: pattern is required")
    return Rule(kind, compile_pattern(entry["pattern"], where), scope, message)


def load_config(path: Path) -> Config:
    """Read and validate the project's checks file."""
    try:
        with path.open("rb") as handle:
            data = tomllib.load(handle)
    except OSError as exc:
        raise LintError(f"cannot read {path}: {exc}") from exc
    except tomllib.TOMLDecodeError as exc:
        raise LintError(f"{path}: invalid TOML: {exc}") from exc
    unknown = set(data) - TOP_KEYS
    if unknown:
        raise LintError(f"{path}: unknown key(s) {', '.join(sorted(unknown))}")
    annex = DEFAULT_ANNEX
    if "annex_heading" in data:
        annex = compile_pattern(data["annex_heading"], f"{path}: annex_heading")
    limit = data.get("max_body_words")
    if limit is not None and (not isinstance(limit, int) or isinstance(limit, bool) or limit < 1):
        raise LintError(f"{path}: max_body_words must be a positive integer")
    rules: list[Rule] = []
    for kind in ("forbid", "require"):
        entries = data.get(kind, [])
        if not isinstance(entries, list):
            raise LintError(f"{path}: use [[{kind}]] tables")
        rules.extend(parse_rule(kind, n, entry, path) for n, entry in enumerate(entries))
    return Config(annex, limit, tuple(rules))


def scope_lines(doc: Document, scope: str) -> Iterable[int]:
    """Return the line indexes a rule applies to."""
    return {"body": doc.body, "annexes": doc.annexes}.get(scope, range(len(doc.lines)))


def check_rules(doc: Document, config: Config, report: Report) -> None:
    """C1 and C2: the project's forbid and require rules."""
    for rule in config.rules:
        why = f": {rule.message}" if rule.message else ""
        hits = [(i, m) for i in scope_lines(doc, rule.scope)
                for m in rule.pattern.finditer(doc.lines[i])]
        if rule.kind == "forbid":
            for i, match in hits:
                report.add("FAIL", "C1", doc.path, i + 1,
                           f"forbidden `{match.group(0)}` in {rule.scope}{why}")
        elif not hits:
            report.add("FAIL", "C2", doc.path, 0,
                       f"required pattern `{rule.pattern.pattern}` not found in {rule.scope}{why}")


# ---- entry point --------------------------------------------------------------------------------
@dataclass(frozen=True)
class Options:
    """Parsed command-line options."""

    document: Path
    pack: Path | None = None
    trace: Path | None = None
    project: Path | None = None
    checks: Path | None = None
    today: date = field(default_factory=date.today)
    stale_days: int = DEFAULT_STALE_DAYS
    strict_stale: bool = False


def lint(opts: Options) -> list[Finding]:
    """Run every check the options ask for and return the findings.

    Raises:
        LintError: a file cannot be read or the checks file is invalid.
    """
    config = load_config(opts.checks) if opts.checks else Config()
    report = Report()
    doc = load_document(opts.document, config, report)
    check_wrapped(doc, report)
    check_internal_ids(doc, report)
    check_markers(doc, report)
    check_sentences(doc, report)
    check_valid_until(doc, opts.today, report)
    check_revision_history(doc, report)
    check_word_count(doc, config, report)
    pack = load_pack(opts.pack) if opts.pack else None
    if pack is not None:
        check_facts(pack, report)
        check_must_haves(pack, report)
        check_sources(pack, opts.today, opts.stale_days, opts.strict_stale, report)
    if opts.trace:
        rows = load_trace(opts.trace)
        if rows is None:
            report.add("FAIL", "T0", str(opts.trace), 0,
                       "no table with the columns section | requirements | facts")
        else:
            check_trace(doc, opts.trace, rows, report)
            if opts.project:
                check_trace_requirements(opts.trace, rows, opts.project, report)
            if pack is not None:
                check_trace_facts(opts.trace, rows, pack, report)
    check_rules(doc, config, report)
    return report.findings


def iso_date(value: str) -> date:
    """argparse type for YYYY-MM-DD."""
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"not a YYYY-MM-DD date: {value!r}") from exc


def non_negative(value: str) -> int:
    """argparse type for a non-negative integer."""
    if not value.isdigit():
        raise argparse.ArgumentTypeError(f"not a non-negative integer: {value!r}")
    return int(value)


def parse_args(argv: Sequence[str] | None) -> Options:
    """Parse the command line; argparse exits with code 2 on a usage error."""
    parser = argparse.ArgumentParser(prog="doc_lint", description=__doc__.splitlines()[0],
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("document", type=Path)
    parser.add_argument("--pack", type=Path)
    parser.add_argument("--trace", type=Path)
    parser.add_argument("--project", type=Path)
    parser.add_argument("--checks", type=Path)
    parser.add_argument("--today", type=iso_date, default=date.today())
    parser.add_argument("--stale-days", type=non_negative, default=DEFAULT_STALE_DAYS)
    parser.add_argument("--strict-stale", action="store_true")
    a = parser.parse_args(argv)
    return Options(a.document, a.pack, a.trace, a.project, a.checks, a.today, a.stale_days,
                   a.strict_stale)


def main(argv: Sequence[str] | None = None) -> int:
    """Run doc_lint and return the exit code: 0 clean, 1 a FAIL, 2 an error."""
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    opts = parse_args(argv)
    try:
        findings = lint(opts)
    except LintError as exc:
        print(f"doc_lint: error: {exc}", file=sys.stderr)
        return 2
    for finding in findings:
        print(finding.render())
    fails = sum(f.level == "FAIL" for f in findings)
    warns = sum(f.level == "WARN" for f in findings)
    print(f"doc_lint: {fails} fail, {warns} warn")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
