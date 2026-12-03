#!/usr/bin/env python3
"""Build the generated files from the Markdown checklist, and check links.

The Markdown under checklist/ is the source of truth. This script writes:

    checklist.json                 every area and check, for programs and agents
    templates/findings-report.md   report template with one row per check
    README.md                      the impact-area table between the areas markers

Usage:
    python scripts/build.py           regenerate the files
    python scripts/build.py --check   fail if a file is stale, a relative link is broken,
                                      or a cited URL is missing from checklist/sources.md

Needs Python 3.9 or later and nothing else.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKLIST_DIR = ROOT / "checklist"
COMPANY_DIR = CHECKLIST_DIR / "company"
PERSONAL_PAGE = CHECKLIST_DIR / "personal.md"
NOT_IMPACTED_PAGE = CHECKLIST_DIR / "not-impacted.md"
SOURCES_PAGE = CHECKLIST_DIR / "sources.md"
README = ROOT / "README.md"
CHANGELOG = ROOT / "CHANGELOG.md"
JSON_OUT = ROOT / "checklist.json"
REPORT_OUT = ROOT / "templates" / "findings-report.md"

SCHEMA_VERSION = 1
TITLE = "Post-Quantum Exposure Checklist: RSA and Elliptic Curves"
AUTHOR = "Adam Shamos"
AUTHOR_URL = "https://x.com/adamshamos"
REPOSITORY = "https://github.com/adamshamos/post-quantum-rsa-checklist"
SUMMARY = (
    "Find where systems depend on RSA and elliptic-curve cryptography, and what to "
    "migrate first, after the U.S. government's December 2, 2026 push toward "
    "post-quantum cryptography."
)
RESULTS = {
    "impacted": "The check's Impacted if condition is met.",
    "clear": "The condition is not met, or a Clear if condition is met.",
    "not-applicable": "The check does not apply.",
    "unknown": "Could not be determined. Say what would settle it.",
}
ACTION_LEVELS = {
    "Now": "A fix or a concrete step is available today.",
    "Prepare": "No full fix exists yet, so build the inventory and get ready to switch.",
    "Track": "Someone else has to move first.",
}
PRIORITY_QUESTIONS = [
    "How long must this data or signature stay trustworthy?",
    "Can the system be reached from the internet?",
    "How long will the fix take?",
]
# Severity follows the verdict wording on each check.
SEVERITY_LEVELS = {
    "high": "Impacted heavily if: the fix may need new hardware or cannot be shipped as an update.",
    "elevated": "Impacted more if: the condition makes the exposure or the fix harder.",
    "normal": "Impacted if, or Clear if: the standard case.",
    "info": "A method check, or a dependency someone else has to fix.",
}
RULE_SEVERITY = {
    "Impacted heavily if": "high",
    "Impacted more if": "elevated",
    "Impacted if": "normal",
    "Clear if": "normal",
    "Impacted, but not yours to fix": "info",
    None: "info",
}
FRAMEWORK_ID_RE = {
    "nist_csf_2": re.compile(r"^(GV|ID|PR|DE|RS|RC)\.[A-Z]{2}-\d{2}$"),
    "iso_27001_2022": re.compile(r"^A\.[5-8]\.\d{1,2}$"),
}

AREA_TITLE_RE = re.compile(r"^# (?P<id>\d+)\. (?P<title>.+)$")
META_RE = re.compile(
    r"^- \*\*(?P<key>What is at risk|Who moves first|Action|NIST CSF 2\.0|ISO/IEC 27001:2022):\*\* (?P<value>.+)$"
)
CHECK_RE = re.compile(r"^- \[ \] \*\*(?P<id>\d+\.\d+|P\d+)\*\* (?P<text>.+)$")
RULE_RE = re.compile(r"^\*\*(?P<rule>[^*]+?)\*\*")
LINK_RE = re.compile(r"\[(?P<text>[^\]]*)\]\((?P<target>[^)\s]+)\)")
URL_RE = re.compile(r"\]\((https?://[^)\s]+)\)")
VERSION_RE = re.compile(r"^## (\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE)
LAST_REVIEWED_RE = re.compile(r"(\*\*Last reviewed:\*\* )\d{4}-\d{2}-\d{2}")
AREAS_BLOCK_RE = re.compile(r"(<!-- areas:start -->\n).*?(<!-- areas:end -->)", re.DOTALL)
FENCE_RE = re.compile(r"^(```|~~~).*?^\1", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")

META_KEYS = {
    "What is at risk": "at_risk",
    "Who moves first": "who_moves_first",
    "Action": "action",
    "NIST CSF 2.0": "nist_csf_2",
    "ISO/IEC 27001:2022": "iso_27001_2022",
}


class BuildError(Exception):
    pass


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def urls_in(text: str) -> list[str]:
    seen: list[str] = []
    for url in URL_RE.findall(text):
        if url not in seen:
            seen.append(url)
    return seen


def parse_checks(lines: list[str], path: Path) -> list[dict]:
    """Parse '- [ ] **ID** text' items and their indented guidance paragraphs."""
    checks: list[dict] = []
    current: dict | None = None
    paragraphs: list[str] = []

    def finish() -> None:
        if current is None:
            return
        guidance = "\n\n".join(p.strip() for p in paragraphs if p.strip())
        match = RULE_RE.match(guidance)
        current["rule"] = match.group("rule").rstrip(".") if match else None
        if current["rule"] not in RULE_SEVERITY:
            raise BuildError(f"{rel(path)}: check {current['id']} starts with an unknown verdict: {current['rule']}")
        current["severity"] = RULE_SEVERITY[current["rule"]]
        current["guidance"] = guidance
        current["links"] = urls_in(current["check"] + "\n" + guidance)
        checks.append(current)

    for line in lines:
        if line.startswith("#") or line.strip() == "---":
            break
        match = CHECK_RE.match(line)
        if match:
            finish()
            current = {"id": match.group("id"), "check": match.group("text").strip(), "page": rel(path)}
            paragraphs = []
            continue
        if current is None:
            continue
        if line.startswith("  ") and line.strip():
            if paragraphs and paragraphs[-1] != "":
                paragraphs[-1] += " " + line.strip()
            else:
                paragraphs.append(line.strip())
        elif not line.strip():
            paragraphs.append("")
        else:
            raise BuildError(f"{rel(path)}: unexpected line inside check {current['id']}: {line!r}")
    finish()
    return checks


def section_lines(text: str, heading: str, path: Path) -> list[str]:
    lines = text.splitlines()
    try:
        start = lines.index(heading)
    except ValueError:
        raise BuildError(f"{rel(path)}: missing '{heading}' heading") from None
    return lines[start + 1 :]


def parse_area(path: Path) -> dict:
    text = read(path)
    lines = text.splitlines()
    title = AREA_TITLE_RE.match(lines[0]) if lines else None
    if not title:
        raise BuildError(f"{rel(path)}: first line must be '# <n>. <title>'")
    area = {"id": title.group("id"), "title": title.group("title").strip(), "page": rel(path)}
    expected = path.name.split("-", 1)[0]
    if int(area["id"]) != int(expected):
        raise BuildError(f"{rel(path)}: area number {area['id']} does not match file name")

    for line in lines[1:]:
        if line.startswith("## "):
            break
        match = META_RE.match(line)
        if match:
            area[META_KEYS[match.group("key")]] = match.group("value").strip()
    missing = [k for k in META_KEYS.values() if k not in area]
    if missing:
        raise BuildError(f"{rel(path)}: missing {', '.join(missing)}")
    if area["action"] not in ACTION_LEVELS:
        raise BuildError(f"{rel(path)}: action must be one of {', '.join(ACTION_LEVELS)}")
    if "](" in area["at_risk"] + area["who_moves_first"]:
        raise BuildError(f"{rel(path)}: keep links out of the area summary lines")
    area["frameworks"] = {}
    for key, pattern in FRAMEWORK_ID_RE.items():
        ids = [i.strip() for i in area.pop(key).split(",")]
        bad = [i for i in ids if not pattern.match(i)]
        if bad:
            raise BuildError(f"{rel(path)}: malformed {key} IDs: {', '.join(bad)}")
        area["frameworks"][key] = ids

    area["checks"] = parse_checks(section_lines(text, "## Checks", path), path)
    if not area["checks"]:
        raise BuildError(f"{rel(path)}: no checks found")
    for n, check in enumerate(area["checks"], start=1):
        if check["id"] != f"{area['id']}.{n}":
            raise BuildError(f"{rel(path)}: expected check {area['id']}.{n}, found {check['id']}")
        check["area"] = area["id"]
    return area


def parse_personal() -> dict:
    text = read(PERSONAL_PAGE)
    intro = text.split("\n## Checks", 1)[0].split("\n", 1)[1].strip()
    checks = parse_checks(section_lines(text, "## Checks", PERSONAL_PAGE), PERSONAL_PAGE)
    for n, check in enumerate(checks, start=1):
        if check["id"] != f"P{n}":
            raise BuildError(f"{rel(PERSONAL_PAGE)}: expected check P{n}, found {check['id']}")
    return {"page": rel(PERSONAL_PAGE), "intro": intro, "checks": checks}


def parse_not_impacted() -> dict:
    text = read(NOT_IMPACTED_PAGE)
    items = [line[2:].strip() for line in text.splitlines() if line.startswith("- ")]
    return {"page": rel(NOT_IMPACTED_PAGE), "items": items}


def parse_sources() -> list[dict]:
    sources = []
    for line in read(SOURCES_PAGE).splitlines():
        if line.startswith("- "):
            for match in LINK_RE.finditer(line):
                sources.append({"title": match.group("text"), "url": match.group("target")})
    return sources


def changelog_version() -> str:
    match = VERSION_RE.search(read(CHANGELOG))
    if not match:
        raise BuildError("CHANGELOG.md: no '## YYYY-MM-DD' entry found")
    return match.group(1)


def build_data() -> dict:
    pages = sorted(COMPANY_DIR.glob("[0-9][0-9]-*.md"))
    areas = [parse_area(p) for p in pages]
    for n, area in enumerate(areas):
        if int(area["id"]) != n:
            raise BuildError(f"areas must be numbered from 0 without gaps; found {area['id']} at position {n}")
    version = changelog_version()
    return {
        "$schema": f"{REPOSITORY.replace('github.com', 'raw.githubusercontent.com')}/main/checklist.schema.json",
        "schema_version": SCHEMA_VERSION,
        "title": TITLE,
        "author": AUTHOR,
        "author_url": AUTHOR_URL,
        "repository": REPOSITORY,
        "summary": SUMMARY,
        "version": version,
        "last_reviewed": version,
        "disclaimer": (
            "Impacted means there is something to migrate, not that a system was breached. "
            "This is a self-check based on public information as of the last_reviewed date. "
            "It is not a security assessment or legal advice."
        ),
        "results": RESULTS,
        "action_levels": ACTION_LEVELS,
        "severity_levels": SEVERITY_LEVELS,
        "priority_questions": PRIORITY_QUESTIONS,
        "frameworks": {
            "nist_csf_2": "NIST Cybersecurity Framework 2.0 subcategories",
            "iso_27001_2022": "ISO/IEC 27001:2022 Annex A controls",
            "note": "Indicative mapping per area, to help file the work under existing controls. Not a certification mapping.",
        },
        "areas": areas,
        "personal": parse_personal(),
        "not_impacted": parse_not_impacted(),
        "sources": parse_sources(),
    }


def render_json(data: dict) -> str:
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def render_areas_table(data: dict) -> str:
    rows = [
        "| Area | What is at risk | Who moves first | Action |",
        "| --- | --- | --- | --- |",
    ]
    for area in data["areas"]:
        rows.append(
            f"| [{area['id']}. {area['title']}]({area['page']}) | {area['at_risk']} "
            f"| {area['who_moves_first']} | {area['action']} |"
        )
    return "\n".join(rows) + "\n"


def render_readme(data: dict, current: str) -> str:
    if not AREAS_BLOCK_RE.search(current):
        raise BuildError("README.md: missing <!-- areas:start --> and <!-- areas:end --> markers")
    table = render_areas_table(data)
    updated = AREAS_BLOCK_RE.sub(lambda m: m.group(1) + table + m.group(2), current)
    if not LAST_REVIEWED_RE.search(updated):
        raise BuildError("README.md: missing '**Last reviewed:** YYYY-MM-DD' line")
    return LAST_REVIEWED_RE.sub(lambda m: m.group(1) + data["last_reviewed"], updated)


def source_errors(data: dict) -> list[str]:
    """sources.md must list exactly the URLs cited in the checklist pages and the README."""
    listed = {s["url"] for s in data["sources"]}
    pages = sorted(p for p in CHECKLIST_DIR.rglob("*.md") if p != SOURCES_PAGE) + [README]
    cited = {page: urls_in(read(page)) for page in pages}
    all_cited = {url for urls in cited.values() for url in urls}
    errors = [
        f"{rel(page)}: {url} is not listed in {rel(SOURCES_PAGE)}"
        for page, urls in cited.items()
        for url in urls
        if url not in listed and REPOSITORY not in url and url != AUTHOR_URL
    ]
    errors += [f"{rel(SOURCES_PAGE)}: {url} is not cited anywhere" for url in sorted(listed - all_cited)]
    return errors


def cell(text: str) -> str:
    return text.replace("|", "\\|")


def render_report(data: dict) -> str:
    out = [
        "# Post-quantum exposure findings",
        "",
        "<!-- Generated by scripts/build.py. Copy this file to record your results. "
        "Do not commit filled-in copies to the public repository. -->",
        "",
        "- **Organization or system:**",
        f"- **Checklist version:** {data['version']}",
        "- **Completed by:**",
        "- **Date:**",
        "- **Scope:**",
        "",
        "Results: " + ", ".join(f"`{r}`" for r in data["results"]) + ". "
        "Evidence is a file and line, a command and its output, or who said so. "
        "Never paste keys, tokens or other secrets into this report.",
        "",
        "## Areas",
        "",
        "| Area | Action | Owner | Status | Priority | Notes |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for area in data["areas"]:
        out.append(f"| {area['id']}. {cell(area['title'])} | {area['action']} | | Not checked | | |")
    out += [
        "",
        "## Checks",
        "",
        "| ID | Check | Severity | Result | Evidence | Next step |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for area in data["areas"]:
        for check in area["checks"]:
            out.append(f"| {check['id']} | {cell(check['check'])} | {check['severity']} | | | |")
    out += [
        "",
        "## Priority",
        "",
        "Rank each impacted result with three questions. Long, yes and slow go first.",
        "",
    ]
    out += [f"{n}. {q}" for n, q in enumerate(data["priority_questions"], start=1)]
    out += [
        "",
        "## Open questions",
        "",
        "Questions only a person can answer, such as vendor dates, contracts and hardware.",
        "",
        "-",
    ]
    return "\n".join(out) + "\n"


def github_slug(heading: str) -> str:
    slug = heading.strip().lower()
    slug = re.sub(r"[^\w\- ]", "", slug)
    return slug.replace(" ", "-")


def anchors(path: Path) -> set[str]:
    found: set[str] = set()
    counts: dict[str, int] = {}
    text = FENCE_RE.sub("", read(path))
    for line in text.splitlines():
        match = re.match(r"^#{1,6} (.+)$", line)
        if match:
            base = github_slug(INLINE_CODE_RE.sub(lambda m: m.group(0).strip("`"), match.group(1)))
            n = counts.get(base, 0)
            counts[base] = n + 1
            found.add(base if n == 0 else f"{base}-{n}")
    return found


def check_links() -> list[str]:
    errors = []
    for path in sorted(ROOT.rglob("*.md")):
        if any(part.startswith(".") or part in {"node_modules", "reports"} for part in path.relative_to(ROOT).parts):
            continue
        text = INLINE_CODE_RE.sub("", FENCE_RE.sub("", read(path)))
        for match in LINK_RE.finditer(text):
            target = match.group("target")
            if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                continue
            file_part, _, fragment = target.partition("#")
            dest = (path.parent / file_part).resolve() if file_part else path
            if not dest.exists():
                errors.append(f"{rel(path)}: broken link {target}")
            elif fragment and dest.suffix == ".md" and fragment not in anchors(dest):
                errors.append(f"{rel(path)}: missing anchor {target}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--check", action="store_true", help="fail instead of writing if anything is stale")
    args = parser.parse_args()

    try:
        data = build_data()
        outputs = {
            JSON_OUT: render_json(data),
            REPORT_OUT: render_report(data),
            README: render_readme(data, read(README)),
        }
    except BuildError as err:
        print(f"error: {err}", file=sys.stderr)
        return 1

    stale = []
    for path, content in outputs.items():
        current = read(path) if path.exists() else None
        if current == content:
            continue
        if args.check:
            stale.append(rel(path))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
            print(f"wrote {rel(path)}")

    errors = [f"{p} is out of date. Run: python scripts/build.py" for p in stale]
    errors += check_links()
    errors += source_errors(data)
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    if errors:
        return 1

    count = sum(len(a["checks"]) for a in data["areas"])
    print(f"ok: {len(data['areas'])} areas, {count} company checks, {len(data['personal']['checks'])} personal checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
