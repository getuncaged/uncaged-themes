#!/usr/bin/env python3
"""Regenerates index.json from the theme files.

The app fetches this one file to populate its theme gallery. Each entry carries the theme's full
definition inline rather than just a summary, so browsing and installing an image-less theme both
work from a single request — the only thing that ever needs a second fetch is a background image.

Run from the repo root:

    python3 scripts/build_index.py

CI runs this on every push to main and fails if the committed index is stale, so the file in the
repo is always in step with the themes beside it.
"""

from __future__ import annotations

import json
import pathlib
import sys

try:
    import yaml
except ImportError:  # pragma: no cover - only hit outside CI
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEMES = ROOT / "themes"
INDEX = ROOT / "index.json"

# Files starting with an underscore are scaffolding (e.g. _template.yaml), not themes.
SKIP_PREFIX = "_"

IMAGE_SUFFIXES = (".png", ".jpg", ".jpeg", ".webp")


def theme_entries() -> list[dict]:
    entries: list[dict] = []

    for group_dir in sorted(p for p in THEMES.iterdir() if p.is_dir()):
        group = group_dir.name  # "system" or "community"

        for path in sorted(group_dir.glob("*.yaml")):
            if path.name.startswith(SKIP_PREFIX):
                continue

            with path.open() as handle:
                definition = yaml.safe_load(handle)

            if not isinstance(definition, dict) or "name" not in definition:
                sys.exit(f"{path.relative_to(ROOT)}: not a theme (no 'name')")

            slug = path.stem
            entry = {
                "id": f"{group}/{slug}",
                "slug": slug,
                "name": definition["name"],
                "group": group,
                "path": str(path.relative_to(ROOT)),
                "definition": definition,
            }

            # A theme's image sits beside its yaml and is referenced relatively from it.
            image = definition.get("background_image")
            if isinstance(image, dict) and isinstance(image.get("path"), str):
                referenced = pathlib.PurePosixPath(image["path"]).name
                candidate = group_dir / referenced
                if candidate.exists():
                    entry["image"] = str(candidate.relative_to(ROOT))
                else:
                    sys.exit(
                        f"{path.relative_to(ROOT)}: references {referenced}, which is missing"
                    )

            entries.append(entry)

    return entries


def build() -> dict:
    return {
        # Bumped only for a breaking shape change, so an older client can refuse politely rather
        # than misparse.
        "version": 1,
        "themes": theme_entries(),
    }


def main() -> None:
    index = build()
    rendered = json.dumps(index, indent=2, sort_keys=False) + "\n"

    if "--check" in sys.argv:
        current = INDEX.read_text() if INDEX.exists() else ""
        if current != rendered:
            sys.exit(
                "index.json is out of date — run `python3 scripts/build_index.py` and commit it"
            )
        print(f"index.json is up to date ({len(index['themes'])} themes)")
        return

    INDEX.write_text(rendered)
    print(f"wrote {INDEX.relative_to(ROOT)} with {len(index['themes'])} themes")


if __name__ == "__main__":
    main()
