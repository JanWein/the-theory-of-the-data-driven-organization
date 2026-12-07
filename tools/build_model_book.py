from __future__ import annotations

import json
import re
from pathlib import Path

from build_book import MANUSCRIPT, OUTPUT, ROOT, SLUG, assemble, build


EDITION = MANUSCRIPT / "model-book.json"
WORK = ROOT / "tmp" / "model-book"
MODEL_SLUG = f"{SLUG}-model"
MODEL_PDF = OUTPUT / f"{MODEL_SLUG}.pdf"
MODEL_MANUSCRIPT = "Model_Manuscript.md"
SOURCE_FILES = ("references.json",)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def references_for(book: dict) -> list:
    cite_keys = set(re.findall(r"@([a-z][a-z0-9]+)", assemble(book, latex_parts=False)))
    references = {}
    for filename in SOURCE_FILES:
        for entry in load_json(MANUSCRIPT / filename):
            key = entry["id"]
            if key in references:
                raise ValueError(f"Duplicated source key {key}")
            references[key] = entry
    missing = cite_keys - references.keys()
    if missing:
        raise ValueError(f"Unresolved citations: {sorted(missing)}")
    return [references[key] for key in sorted(cite_keys)]


def main() -> None:
    book = load_json(EDITION)
    WORK.mkdir(parents=True, exist_ok=True)
    bibliography = WORK / "references.json"
    bibliography.write_text(
        json.dumps(references_for(book), indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    build(book, bibliography=bibliography, slug=MODEL_SLUG, manuscript_name=MODEL_MANUSCRIPT, work=WORK)


if __name__ == "__main__":
    main()
