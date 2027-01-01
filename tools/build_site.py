#!/usr/bin/env python3
"""Copy only the static handbook into a new deployable directory."""
import argparse
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC = {".html", ".css", ".js", ".png", ".jpg", ".jpeg", ".svg", ".webp", ".ico"}


class ChapterLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.chapters = set()

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "a" and "card" in attr.get("class", "").split():
            match = re.fullmatch(r"([a-zA-Z0-9_-]+)/index\.html", attr.get("href", ""))
            if not match:
                raise ValueError(f"Invalid chapter link: {attr.get('href')}")
            self.chapters.add(match.group(1))


def build(output):
    output = output.resolve()
    if output.exists():
        raise ValueError(f"Output directory already exists: {output}; choose a new directory")
    parser = ChapterLinks()
    parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))
    if not parser.chapters:
        raise ValueError("No chapters found")
    directories = [ROOT / "assets", *(ROOT / chapter for chapter in sorted(parser.chapters))]
    sources = [ROOT / "index.html"]
    for directory in directories:
        if not directory.is_dir() or directory.is_symlink():
            raise ValueError(f"Missing or symlinked source directory: {directory}")
        for path in directory.rglob("*"):
            if path.is_file() and path.suffix.lower() in STATIC:
                if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
                    raise ValueError(f"Invalid asset: {path}")
                sources.append(path)
    output.mkdir(parents=True)
    for source in sources:
        dest = output / source.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)
    (output / ".nojekyll").touch()
    print(f"Built {len(parser.chapters)} chapters and {len(sources)} static files into {output}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, default=ROOT / "site-output")
    build(cli.parse_args().output)
