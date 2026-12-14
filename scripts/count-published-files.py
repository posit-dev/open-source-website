#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

"""Count files in a Hugo build directory and report totals, sections, extensions,
image variants, and the largest files. Optionally fail if any file exceeds a size
limit or if the total exceeds a file-count budget.

Usage:
  scripts/count-published-files.py public/
  scripts/count-published-files.py public/ --max-file-size 25MiB
  scripts/count-published-files.py public/ --max-file-size 10485760
  scripts/count-published-files.py public/ --max-files 20000
  scripts/count-published-files.py public/ --summary "$GITHUB_STEP_SUMMARY"
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path


MIB = 1024 * 1024
DEFAULT_MAX_FILE_SIZE = 25 * MIB


def parse_size(value: str) -> int:
    """Parse a size string: an integer (bytes) or a number with a MiB suffix."""
    value = value.strip()
    if value.upper().endswith("MIB"):
        return int(float(value[:-3]) * MIB)
    return int(value)


def human_size(n: int) -> str:
    """Format a byte count as a human-readable string."""
    if n >= MIB:
        return f"{n / MIB:.1f} MiB"
    if n >= 1024:
        return f"{n / 1024:.1f} KiB"
    return f"{n} B"


def collect(build_dir: Path) -> list[Path]:
    """Return all files under build_dir, recursively."""
    return [p for p in build_dir.rglob("*") if p.is_file()]


def section_key(path: Path, build_dir: Path) -> str:
    """Return the display name for the top-level section (second level for resources/)."""
    rel = path.relative_to(build_dir)
    parts = rel.parts
    if len(parts) == 1:
        return "(root)"
    top = parts[0]
    if top == "resources" and len(parts) >= 3:
        return f"resources/{parts[1]}"
    return top


def extension_key(path: Path) -> str:
    """Return the file extension, or '(none)' if there is none."""
    suffix = path.suffix.lower()
    return suffix if suffix else "(none)"


def run(build_dir: Path, max_file_size: int, max_files: int | None) -> dict:
    """Collect stats. Returns a dict with all the data for reporting."""
    files = collect(build_dir)
    total_files = len(files)
    total_size = sum(p.stat().st_size for p in files)

    section_counts: dict[str, int] = defaultdict(int)
    section_sizes: dict[str, int] = defaultdict(int)
    ext_counts: dict[str, int] = defaultdict(int)
    image_variants = 0
    oversized: list[tuple[Path, int]] = []

    for p in files:
        size = p.stat().st_size
        sk = section_key(p, build_dir)
        section_counts[sk] += 1
        section_sizes[sk] += size
        ext_counts[extension_key(p)] += 1
        if "_hu_" in p.name:
            image_variants += 1
        if size > max_file_size:
            oversized.append((p, size))

    largest = sorted(files, key=lambda p: p.stat().st_size, reverse=True)[:10]

    return {
        "total_files": total_files,
        "total_size": total_size,
        "section_counts": dict(sorted(section_counts.items(), key=lambda x: -x[1])),
        "section_sizes": dict(sorted(section_sizes.items(), key=lambda x: -x[1])),
        "ext_counts": dict(sorted(ext_counts.items(), key=lambda x: -x[1])),
        "image_variants": image_variants,
        "oversized": sorted(oversized, key=lambda x: -x[1]),
        "largest": largest,
        "max_file_size": max_file_size,
        "max_files": max_files,
    }


def print_report(stats: dict, build_dir: Path) -> None:
    """Print a human-readable report to stdout."""
    print(f"Build directory: {build_dir}")
    print(f"Total files:     {stats['total_files']:,}")
    print(f"Total size:      {human_size(stats['total_size'])}")
    print(f"Hugo image variants (_hu_): {stats['image_variants']:,}")
    print()

    print("Files by section:")
    for section, count in stats["section_counts"].items():
        size = stats["section_sizes"][section]
        print(f"  {section:<40}  {count:>7,}  {human_size(size):>10}")
    print()

    print("Files by extension (top 20):")
    for ext, count in list(stats["ext_counts"].items())[:20]:
        print(f"  {ext:<20}  {count:>7,}")
    print()

    print("10 largest files:")
    for p in stats["largest"]:
        size = p.stat().st_size
        rel = p.relative_to(build_dir)
        print(f"  {human_size(size):>10}  {rel}")
    print()

    if stats["oversized"]:
        limit = stats["max_file_size"]
        print(f"Files over {human_size(limit)} (LIMIT EXCEEDED):")
        for p, size in stats["oversized"]:
            rel = p.relative_to(build_dir)
            print(f"  {human_size(size):>10}  {rel}")
        print()


def build_markdown(stats: dict, build_dir: Path) -> str:
    """Build a Markdown summary suitable for $GITHUB_STEP_SUMMARY."""
    lines = []
    lines.append("## Published file count")
    lines.append("")
    lines.append(f"| | |")
    lines.append(f"|---|---|")
    lines.append(f"| **Build directory** | `{build_dir}` |")
    lines.append(f"| **Total files** | {stats['total_files']:,} |")
    lines.append(f"| **Total size** | {human_size(stats['total_size'])} |")
    lines.append(f"| **Hugo image variants** | {stats['image_variants']:,} |")
    lines.append("")

    if stats["max_files"] is not None:
        status = "OVER BUDGET" if stats["total_files"] > stats["max_files"] else "within budget"
        lines.append(f"File-count budget: {stats['max_files']:,} — {status}")
        lines.append("")

    if stats["oversized"]:
        limit = stats["max_file_size"]
        lines.append(f"**Files over {human_size(limit)}:**")
        lines.append("")
        lines.append("| Size | File |")
        lines.append("|---|---|")
        for p, size in stats["oversized"]:
            rel = p.relative_to(build_dir)
            lines.append(f"| {human_size(size)} | `{rel}` |")
        lines.append("")

    lines.append("### Files by section")
    lines.append("")
    lines.append("| Section | Files | Size |")
    lines.append("|---|---|---|")
    for section, count in stats["section_counts"].items():
        size = stats["section_sizes"][section]
        lines.append(f"| `{section}` | {count:,} | {human_size(size)} |")
    lines.append("")

    lines.append("### Files by extension (top 20)")
    lines.append("")
    lines.append("| Extension | Files |")
    lines.append("|---|---|")
    for ext, count in list(stats["ext_counts"].items())[:20]:
        lines.append(f"| `{ext}` | {count:,} |")
    lines.append("")

    lines.append("### 10 largest files")
    lines.append("")
    lines.append("| Size | File |")
    lines.append("|---|---|")
    for p in stats["largest"]:
        size = p.stat().st_size
        rel = p.relative_to(build_dir)
        lines.append(f"| {human_size(size)} | `{rel}` |")
    lines.append("")

    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Count files in a Hugo build directory and check limits.",
    )
    parser.add_argument("build_dir", type=Path, help="Path to the Hugo build output.")
    parser.add_argument(
        "--max-file-size",
        default=str(DEFAULT_MAX_FILE_SIZE),
        help="Fail if any file exceeds this size (bytes or MiB suffix, e.g. 25MiB). Default: 25MiB.",
    )
    parser.add_argument(
        "--max-files",
        type=int,
        default=None,
        help="Fail if the total number of files exceeds this budget.",
    )
    parser.add_argument(
        "--summary",
        metavar="FILE",
        type=Path,
        default=None,
        help="Append a Markdown report to this file (for $GITHUB_STEP_SUMMARY).",
    )
    args = parser.parse_args(argv)

    build_dir = args.build_dir.resolve()
    if not build_dir.is_dir():
        print(f"Error: {build_dir} is not a directory.", file=sys.stderr)
        return 1

    max_file_size = parse_size(args.max_file_size)
    stats = run(build_dir, max_file_size, args.max_files)

    print_report(stats, build_dir)

    if args.summary:
        md = build_markdown(stats, build_dir)
        with args.summary.open("a", encoding="utf-8") as f:
            f.write(md)
            f.write("\n")

    exit_code = 0
    if stats["oversized"]:
        print(
            f"FAIL: {len(stats['oversized'])} file(s) exceed the {human_size(max_file_size)} limit.",
            file=sys.stderr,
        )
        exit_code = 1
    if args.max_files is not None and stats["total_files"] > args.max_files:
        print(
            f"FAIL: {stats['total_files']:,} files exceed the budget of {args.max_files:,}.",
            file=sys.stderr,
        )
        exit_code = 1

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
