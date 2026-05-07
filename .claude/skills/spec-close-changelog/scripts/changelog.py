#!/usr/bin/env python3
"""Update CHANGELOG.md from current branch commits.

Reads commits between <base> and HEAD, categorises them by conventional
commit type, and inserts entries under the '## [Sin publicar]' section
of CHANGELOG.md following MetodoVAI conventions.

Usage:
    python3 changelog.py [--spec ID] [--base BRANCH]

Options:
    --spec ID      Spec ID to prefix entries with (e.g. 001)
    --base BRANCH  Branch to compare against (default: main)
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path


# --- Configuration -----------------------------------------------------------

SECTION_MAP: dict[str, str] = {
    "feat":     "Añadido",
    "fix":      "Corregido",
    "refactor": "Cambiado",
    "docs":     "Cambiado",
    # test, chore: intentionally omitted — internal changes
}

SECTION_ORDER = ["Añadido", "Cambiado", "Corregido"]

CHANGELOG_TEMPLATE = """\
# Changelog

## [Sin publicar]

### Añadido
-

### Cambiado
-

### Corregido
-

---

<!-- Al cerrar una release, renombrar [Sin publicar] por la versión y fecha, y abrir una nueva sección [Sin publicar] encima. -->
"""

SINPUBLICAR_BLOCK = """\

## [Sin publicar]

### Añadido
-

### Cambiado
-

### Corregido
-

---

"""

# Matches conventional commit subjects: tipo(ámbito): descripción
COMMIT_RE = re.compile(r"^(\w+)(?:\(([^)]+)\))?[!]?\s*:\s*(.+)$")


# --- Git helpers -------------------------------------------------------------

def run_git(args: list[str]) -> str:
    result = subprocess.run(
        ["git"] + args,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"git error: {result.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    return result.stdout.strip()


def get_commits(base: str) -> list[tuple[str, str, str]]:
    """Return parsed commits on HEAD not in base as (type, scope, description)."""
    raw = run_git(["log", f"{base}..HEAD", "--format=%s"])
    if not raw:
        return []

    commits = []
    for line in raw.splitlines():
        m = COMMIT_RE.match(line.strip())
        if m:
            typ = m.group(1).lower()
            scope = m.group(2) or ""
            desc = m.group(3).strip()
            commits.append((typ, scope, desc))
    return commits


# --- Entry formatting --------------------------------------------------------

def format_entry(typ: str, scope: str, desc: str, spec_id: str | None) -> str:
    parts = []
    if spec_id:
        parts.append(f"[{spec_id}]")
    if scope:
        parts.append(f"({scope})")
    parts.append(desc)
    return " ".join(parts)


def categorise(
    commits: list[tuple[str, str, str]],
    spec_id: str | None,
) -> dict[str, list[str]]:
    """Map commits to their changelog sections."""
    result: dict[str, list[str]] = {s: [] for s in SECTION_ORDER}
    for typ, scope, desc in commits:
        section = SECTION_MAP.get(typ)
        if section is None:
            continue
        result[section].append(format_entry(typ, scope, desc, spec_id))
    return result


# --- CHANGELOG.md manipulation -----------------------------------------------

def ensure_file(path: Path) -> None:
    """Create CHANGELOG.md from template if it does not exist."""
    if not path.exists():
        path.write_text(CHANGELOG_TEMPLATE, encoding="utf-8")
        print("Created CHANGELOG.md from template.")


def ensure_sinpublicar(content: str) -> str:
    """Insert a [Sin publicar] block if one is not present."""
    if "## [Sin publicar]" in content:
        return content
    # Insert after the title line (# Changelog), or at the top.
    lines = content.splitlines(keepends=True)
    insert_at = 1 if lines and lines[0].startswith("# ") else 0
    lines.insert(insert_at, SINPUBLICAR_BLOCK)
    print("Added missing '## [Sin publicar]' section.")
    return "".join(lines)


def find_subsection_bounds(content: str, section_name: str) -> tuple[int, int] | None:
    """Return (body_start, body_end) for ### section_name within [Sin publicar].

    body_start is the index of the first character after the header newline.
    body_end is the index of the character that starts the next subsection/heading/separator.
    Returns None if the section header is not found.
    """
    header = f"### {section_name}"
    idx = content.find(header)
    if idx == -1:
        return None

    body_start = content.index("\n", idx) + 1

    # Find the end: next ###, next ##, or ---
    search_from = body_start
    end_markers = []
    for marker in (f"\n### ", "\n## ", "\n---"):
        pos = content.find(marker, search_from)
        if pos != -1:
            end_markers.append(pos)

    body_end = min(end_markers) if end_markers else len(content)
    return body_start, body_end


def insert_entries(content: str, sections: dict[str, list[str]]) -> str:
    """Insert new entries into each subsection of [Sin publicar]."""
    for section_name in SECTION_ORDER:
        new_entries = sections.get(section_name, [])
        if not new_entries:
            continue

        bounds = find_subsection_bounds(content, section_name)
        if bounds is None:
            continue

        body_start, body_end = bounds
        body = content[body_start:body_end]

        # Collect existing entries, excluding the empty placeholder '-'
        existing = [
            line
            for line in body.splitlines()
            if line.strip() and line.strip() != "-"
        ]

        # New entries prepended, existing entries follow
        new_lines = [f"- {e}" for e in new_entries]
        all_lines = new_lines + existing

        new_body = "\n".join(all_lines) + "\n\n"
        content = content[:body_start] + new_body + content[body_end:]

    return content


# --- Main --------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Update CHANGELOG.md from current branch commits."
    )
    parser.add_argument("--spec", metavar="ID", help="Spec ID (e.g. 001)")
    parser.add_argument(
        "--base",
        default="main",
        metavar="BRANCH",
        help="Branch to compare against (default: main)",
    )
    args = parser.parse_args()

    # 1. Read and categorise commits
    raw_commits = get_commits(args.base)
    if not raw_commits:
        print(f"No commits found between {args.base} and HEAD — nothing to record.")
        sys.exit(0)

    sections = categorise(raw_commits, args.spec)
    total = sum(len(v) for v in sections.values())

    if total == 0:
        skipped = len(raw_commits)
        print(
            f"Found {skipped} commit(s) but none are recordable types "
            f"(feat/fix/refactor/docs) — skipping."
        )
        sys.exit(0)

    # 2. Ensure file and [Sin publicar] section exist
    changelog = Path("CHANGELOG.md")
    ensure_file(changelog)
    content = changelog.read_text(encoding="utf-8")
    content = ensure_sinpublicar(content)

    # 3. Insert entries
    content = insert_entries(content, sections)
    changelog.write_text(content, encoding="utf-8")

    # 4. Report
    spec_label = f" para spec {args.spec}" if args.spec else ""
    print(f"CHANGELOG.md actualizado{spec_label}:")
    for section in SECTION_ORDER:
        if sections[section]:
            for entry in sections[section]:
                print(f"  [{section}] {entry}")
    print(f"\nTotal: {total} entrada(s). Revisa el texto antes de hacer commit.")


if __name__ == "__main__":
    main()
