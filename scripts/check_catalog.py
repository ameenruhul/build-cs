"""Validate challenge catalog links and required files; standard library only."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
folders = sorted(p for p in (root / "challenges").iterdir() if p.is_dir())
linked = set(re.findall(r"\]\(challenges/([^/]+)/\)", readme))
actual = {p.name for p in folders}
assert actual == linked, f"Catalog mismatch: {actual ^ linked}"
required = ("README.md", "DESIGN.md", "LEARNING_LOG.md", "VALIDATION.md", "src/.gitkeep", "tests/.gitkeep")
for folder in folders:
    for name in required:
        assert (folder / name).is_file(), f"Missing {folder.name}/{name}"
    brief = (folder / "README.md").read_text(encoding="utf-8")
    for heading in ("## Scope", "## Learning objectives", "## Milestones", "## Resources", "## Definition of done"):
        assert heading in brief, f"Missing {heading} in {folder.name}"
print(f"OK: {len(folders)} challenges, catalog links and required files")
