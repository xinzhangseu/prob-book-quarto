#!/usr/bin/env python3
"""Merge HTML section pages into continuous PDF chapter sources.

The chapter/section relationship is inferred from book.chapters in _quarto-html.yml:
a chapter/*.qmd page followed by chapter/<folder>/*.qmd owns that folder. Each
folder is merged to pdf-merged/<folder>.qmd, and _quarto-pdf.yml is regenerated
so the PDF build reads only the merged chapter files.
"""

import os
import re
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "_quarto-html.yml"
PROFILE = ROOT / "_quarto-pdf.yml"
OUTPUT_DIR = ROOT / "pdf-merged"


def read_book_chapters() -> list[str]:
    lines = CONFIG.read_text(encoding="utf-8").splitlines()
    try:
        start = lines.index("  chapters:") + 1
    except ValueError as error:
        raise ValueError("_quarto-html.yml has no book.chapters list") from error

    chapters: list[str] = []
    for line in lines[start:]:
        if line.startswith("    - "):
            value = line[6:].strip().strip('"').strip("'")
            if value.endswith(".qmd"):
                chapters.append(value)
        elif line.startswith("  ") and not line.startswith("    "):
            break
    return chapters


def shift_headings(text: str, offset: int) -> str:
    """Shift structural headings, leaving code and fenced-div titles alone."""
    result = []
    code_fence = None
    divs = []
    for line in text.splitlines(keepends=True):
        code = re.match(r"^\s*(`{3,}|~{3,})", line)
        if code:
            marker = code.group(1)
            if code_fence is None:
                code_fence = marker
            elif marker[0] == code_fence[0] and len(marker) >= len(code_fence):
                code_fence = None
        elif code_fence is None:
            div = re.match(r"^(:{3,})(.*)$", line.strip())
            if div:
                if div.group(2).strip():
                    divs.append(len(div.group(1)))
                elif divs and len(div.group(1)) >= divs[-1]:
                    divs.pop()
            elif not divs:
                heading = re.match(r"^(#{1,6})(\s+.*)$", line)
                if heading:
                    level = len(heading.group(1)) + offset
                    if not 1 <= level <= 6:
                        raise ValueError(f"Invalid heading level {level}: {line.strip()}")
                    line = "#" * level + heading.group(2) + ("\n" if line.endswith("\n") else "")
        result.append(line)
    return "".join(result)


def rebase_links(text: str, source_dir: Path, target_dir: Path) -> str:
    """Keep relative Markdown resources valid after moving sources for PDF."""
    def replace(match):
        target = match.group(1)
        if re.match(r"(?:[a-zA-Z][\w+.-]*:|/|#)", target):
            return match.group(0)
        path, *anchor = target.split("#", 1)
        relative = Path(os.path.relpath(source_dir / path, target_dir)).as_posix()
        return "](" + relative + ("#" + anchor[0] if anchor else "") + ")"

    return re.sub(r"\]\(([^\s)]+)\)", replace, text)


def page_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        _, _, text = text.split("---\n", 2)
    return text.lstrip("\n")


def section_for_pdf(path: Path) -> str:
    lines = page_text(path).splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError(f"{path}: first line must be a level-one heading")

    title = lines[0][2:].strip()
    body = "\n".join(lines[1:]).strip()
    if ".book-review" in title:
        # Its wrapper is only for HTML navigation; the original two headings remain.
        return rebase_links(body, path.parent, OUTPUT_DIR) + "\n"
    if ".book-section" in title:
        title = title.replace(" .book-section", "").replace(" .unnumbered", "")
        body = shift_headings(body, 1)
    suffix = " {.unnumbered}"
    if title.endswith(suffix):
        title = title[: -len(suffix)].rstrip()

    # Remove legacy hand-written numbers during migration, if present.
    first_word, separator, remainder = title.partition(" ")
    if separator and first_word.count(".") == 1:
        left, right = first_word.split(".")
        if left.isdigit() and right.isdigit():
            title = remainder

    body = rebase_links(body, path.parent, OUTPUT_DIR)
    return f"## {title}\n\n{body}\n"


def discover_groups(chapters: list[str]) -> tuple[dict[str, dict], dict[str, str]]:
    groups: dict[str, dict] = {}
    parent_to_folder: dict[str, str] = {}
    current_parent: str | None = None

    for entry in chapters:
        parts = PurePosixPath(entry).parts
        if len(parts) == 3 and parts[0] == "chapter":
            if current_parent is None:
                raise ValueError(f"{entry}: no preceding chapter page")
            folder = parts[1]
            group = groups.setdefault(folder, {"parent": current_parent, "sections": []})
            if group["parent"] != current_parent:
                raise ValueError(f"sections/{folder} is assigned to multiple chapters")
            parent_to_folder[current_parent] = folder
            group["sections"].append(entry)
        else:
            current_parent = entry

    return groups, parent_to_folder


def merge_group(folder: str, parent: str, entries: list[str]) -> str:
    section_dir = ROOT / "chapter" / folder
    sections = [ROOT / entry for entry in entries]
    if not sections:
        raise ValueError(f"{section_dir}: no .qmd section files found")

    parent_path = ROOT / parent
    parent_text = page_text(parent_path).rstrip()
    # HTML-only overview links would duplicate the PDF's own table of contents.
    parent_text = parent_text.split("<!-- section-pages -->", 1)[0].rstrip()
    parent_text = rebase_links(parent_text, parent_path.parent, OUTPUT_DIR)
    combined = [parent_text]
    combined.extend(section_for_pdf(path).rstrip() for path in sections)

    output = OUTPUT_DIR / f"{folder}.qmd"
    output.write_text("\n\n".join(combined) + "\n", encoding="utf-8")
    return output.relative_to(ROOT).as_posix()


def write_pdf_profile(pdf_chapters: list[str]) -> None:
    chapter_lines = "\n".join(f"    - {path}" for path in pdf_chapters)
    profile = f"""# Generated by scripts/build_pdf_sources.py; do not edit manually.
project:
  output-dir: _book-pdf

book:
  chapters:
{chapter_lines}

format:
  elegantbook-pdf:
    resource-path:
      - .
"""
    PROFILE.write_text(profile, encoding="utf-8")


def main() -> None:
    chapters = read_book_chapters()
    groups, parent_to_folder = discover_groups(chapters)

    OUTPUT_DIR.mkdir(exist_ok=True)
    for stale in OUTPUT_DIR.glob("*.qmd"):
        stale.unlink()

    merged_paths = {
        parent: merge_group(folder, parent, groups[folder]["sections"])
        for parent, folder in parent_to_folder.items()
    }

    pdf_chapters: list[str] = []
    emitted_parents: set[str] = set()
    for entry in chapters:
        parts = PurePosixPath(entry).parts
        if len(parts) == 3 and parts[0] == "chapter":
            continue
        if entry in merged_paths:
            if entry not in emitted_parents:
                pdf_chapters.append(merged_paths[entry])
                emitted_parents.add(entry)
        else:
            pdf_chapters.append(entry)

    write_pdf_profile(pdf_chapters)
    for folder in groups:
        print(f"chapter/{folder} -> pdf-merged/{folder}.qmd")


if __name__ == "__main__":
    active_profiles = {
        profile.strip()
        for profile in os.environ.get("QUARTO_PROFILE", "").split(",")
        if profile.strip()
    }
    if not active_profiles or "pdf" in active_profiles:
        main()
