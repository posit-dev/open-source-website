#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "pytest>=8.0",
# ]
# ///

"""Tests for count-published-files.py."""

import importlib.util
import sys
from pathlib import Path

import pytest

# Import the script by file path (it uses hyphens, not a regular module name).
_spec = importlib.util.spec_from_file_location(
    "count_published_files",
    Path(__file__).parent / "count-published-files.py",
)
c = importlib.util.module_from_spec(_spec)
sys.modules["count_published_files"] = c
_spec.loader.exec_module(c)


# --- Helpers ---


def make_build(tmp_path: Path, files: dict[str, bytes]) -> Path:
    """Write files into a fake build directory and return its path."""
    build = tmp_path / "public"
    build.mkdir()
    for rel, data in files.items():
        p = build / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    return build


# --- parse_size ---


def test_parse_size_bytes():
    assert c.parse_size("1024") == 1024


def test_parse_size_mib():
    assert c.parse_size("25MiB") == 25 * 1024 * 1024


def test_parse_size_mib_lowercase():
    assert c.parse_size("10mib") == 10 * 1024 * 1024


def test_parse_size_fractional_mib():
    assert c.parse_size("0.5MiB") == 512 * 1024


# --- human_size ---


def test_human_size_bytes():
    assert c.human_size(500) == "500 B"


def test_human_size_kib():
    assert c.human_size(2048) == "2.0 KiB"


def test_human_size_mib():
    assert c.human_size(5 * 1024 * 1024) == "5.0 MiB"


# --- section_key ---


def test_section_key_root_file(tmp_path):
    build = tmp_path / "public"
    build.mkdir()
    p = build / "index.html"
    assert c.section_key(p, build) == "(root)"


def test_section_key_top_level(tmp_path):
    build = tmp_path / "public"
    build.mkdir()
    p = build / "blog" / "post" / "index.html"
    assert c.section_key(p, build) == "blog"


def test_section_key_resources_second_level(tmp_path):
    build = tmp_path / "public"
    build.mkdir()
    p = build / "resources" / "videos" / "2026-01-01_talk" / "index.html"
    assert c.section_key(p, build) == "resources/videos"


def test_section_key_resources_top_only(tmp_path):
    build = tmp_path / "public"
    build.mkdir()
    p = build / "resources" / "index.html"
    assert c.section_key(p, build) == "resources"


# --- extension_key ---


def test_extension_key_html():
    assert c.extension_key(Path("foo/bar.html")) == ".html"


def test_extension_key_no_extension():
    assert c.extension_key(Path("foo/bar")) == "(none)"


def test_extension_key_uppercase():
    assert c.extension_key(Path("foo/BAR.HTML")) == ".html"


# --- run ---


def test_run_counts_files(tmp_path):
    build = make_build(
        tmp_path,
        {
            "index.html": b"<html/>",
            "blog/post/index.html": b"<html/>",
            "blog/post/image.png": b"x" * 100,
        },
    )
    stats = c.run(build, max_file_size=25 * 1024 * 1024, max_files=None)
    assert stats["total_files"] == 3
    assert stats["total_size"] == len(b"<html/>") * 2 + 100


def test_run_section_counts(tmp_path):
    build = make_build(
        tmp_path,
        {
            "index.html": b"root",
            "blog/a/index.html": b"a",
            "blog/b/index.html": b"b",
            "software/quarto/index.html": b"q",
        },
    )
    stats = c.run(build, max_file_size=25 * 1024 * 1024, max_files=None)
    assert stats["section_counts"]["blog"] == 2
    assert stats["section_counts"]["software"] == 1
    assert stats["section_counts"]["(root)"] == 1


def test_run_resources_second_level(tmp_path):
    build = make_build(
        tmp_path,
        {
            "resources/videos/2026-01-01_a/index.html": b"v",
            "resources/books/book1/index.html": b"b",
            "resources/index.html": b"r",
        },
    )
    stats = c.run(build, max_file_size=25 * 1024 * 1024, max_files=None)
    assert stats["section_counts"]["resources/videos"] == 1
    assert stats["section_counts"]["resources/books"] == 1
    assert stats["section_counts"]["resources"] == 1


def test_run_image_variants(tmp_path):
    build = make_build(
        tmp_path,
        {
            "images/photo_hu_abc123_640.webp": b"img",
            "images/photo_hu_abc123_1280.webp": b"img",
            "images/logo.png": b"logo",
        },
    )
    stats = c.run(build, max_file_size=25 * 1024 * 1024, max_files=None)
    assert stats["image_variants"] == 2


def test_run_oversized(tmp_path):
    limit = 10 * 1024  # 10 KiB for the test
    build = make_build(
        tmp_path,
        {
            "big.bin": b"x" * (limit + 1),
            "small.bin": b"y" * 100,
        },
    )
    stats = c.run(build, max_file_size=limit, max_files=None)
    assert len(stats["oversized"]) == 1
    assert stats["oversized"][0][0].name == "big.bin"


def test_run_largest_files(tmp_path):
    files = {f"f{i:02d}.bin": b"x" * (i * 100) for i in range(1, 15)}
    build = make_build(tmp_path, files)
    stats = c.run(build, max_file_size=25 * 1024 * 1024, max_files=None)
    assert len(stats["largest"]) == 10
    sizes = [p.stat().st_size for p in stats["largest"]]
    assert sizes == sorted(sizes, reverse=True)


def test_run_ext_counts(tmp_path):
    build = make_build(
        tmp_path,
        {
            "a.html": b"",
            "b.html": b"",
            "c.css": b"",
            "d": b"",
        },
    )
    stats = c.run(build, max_file_size=25 * 1024 * 1024, max_files=None)
    assert stats["ext_counts"][".html"] == 2
    assert stats["ext_counts"][".css"] == 1
    assert stats["ext_counts"]["(none)"] == 1


# --- main ---


def test_main_exit_0(tmp_path):
    build = make_build(tmp_path, {"index.html": b"<html/>"})
    code = c.main([str(build)])
    assert code == 0


def test_main_exit_1_oversized(tmp_path):
    build = make_build(tmp_path, {"huge.bin": b"x" * 100})
    code = c.main([str(build), "--max-file-size", "50"])
    assert code == 1


def test_main_exit_1_too_many_files(tmp_path):
    build = make_build(tmp_path, {"a.html": b"", "b.html": b"", "c.html": b""})
    code = c.main([str(build), "--max-files", "2"])
    assert code == 1


def test_main_exit_0_within_budget(tmp_path):
    build = make_build(tmp_path, {"a.html": b"", "b.html": b""})
    code = c.main([str(build), "--max-files", "5"])
    assert code == 0


def test_main_summary_appended(tmp_path):
    build = make_build(tmp_path, {"index.html": b"hello"})
    summary = tmp_path / "summary.md"
    c.main([str(build), "--summary", str(summary)])
    text = summary.read_text()
    assert "## Published file count" in text
    assert "Total files" in text
    # Calling twice appends a second report.
    c.main([str(build), "--summary", str(summary)])
    assert text.count("## Published file count") == 1  # first run only
    assert summary.read_text().count("## Published file count") == 2


def test_main_missing_dir(tmp_path):
    code = c.main([str(tmp_path / "nonexistent")])
    assert code == 1


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-p", "no:cacheprovider", *sys.argv[1:]]))
