#!/usr/bin/env python3
"""Copy comics, case studies and PDFs into drive/ with serial names.

Usage:
  python3 tools/organize_drive.py <source_dir> [--manifest order.csv] [--dry-run]

Result:
  drive/Comics/Comic 1.<ext>, Comic 2 ...
  drive/Case Studies/Case Study 1.<ext> ...
  drive/PDFs/PDF 1.pdf ...
  drive/INDEX.md: serial name → original file (season / episode)

Order: by an optional manifest CSV (columns: type,file  where type = comic|case_study|pdf),
otherwise "natural" order of the path (Season 1 Episode 2 < Season 1 Episode 10 < Season 2 ...).
Type is guessed from the path when there is no manifest: "case" + "stud" → case study,
"comic" → comic, any other .pdf → PDF. Files that match nothing are listed, not copied.
"""
import argparse, csv, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "drive"
KINDS = {"comic": ("Comics", "Comic"), "case_study": ("Case Studies", "Case Study"), "pdf": ("PDFs", "PDF")}


def natural(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", str(p))]


def guess(p: Path):
    s = str(p).lower()
    if "case" in s and "stud" in s:
        return "case_study"
    if "comic" in s:
        return "comic"
    if p.suffix.lower() == ".pdf":
        return "pdf"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--manifest")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    src = Path(a.source)
    groups = {k: [] for k in KINDS}
    skipped = []
    if a.manifest:
        for row in csv.DictReader(open(a.manifest)):
            groups[row["type"].strip()].append(src / row["file"].strip())
    else:
        for p in sorted((q for q in src.rglob("*") if q.is_file()), key=natural):
            k = guess(p.relative_to(src))
            (groups[k] if k else skipped).append(p)
    lines = ["# Drive index", "", "| Serial name | Original file |", "|---|---|"]
    for k, files in groups.items():
        folder, label = KINDS[k]
        (ROOT / folder).mkdir(parents=True, exist_ok=True)
        for i, f in enumerate(files, 1):
            dest = ROOT / folder / f"{label} {i}{f.suffix.lower()}"
            lines.append(f"| {folder}/{dest.name} | {f.relative_to(src) if f.is_relative_to(src) else f} |")
            if not a.dry_run:
                shutil.copy2(f, dest)
    if skipped:
        lines += ["", "## Not sorted (type unclear)"] + [f"- {s.relative_to(src)}" for s in skipped]
    out = "\n".join(lines) + "\n"
    print(out)
    if not a.dry_run:
        (ROOT / "INDEX.md").write_text(out)


if __name__ == "__main__":
    main()
