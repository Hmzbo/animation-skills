"""Validate the animation-skills monorepo structure.

Checks:
- no root-level SKILL.md (monorepo, not a single skill)
- every skills/<bucket>/<name>/SKILL.md sits in a known bucket and has
  frontmatter: name, description, license, compatibility
- name matches its directory; description fits the 1024-char Agent Skills limit
- every skill dir has LICENSE or LICENSE.note; LICENSE.note carries a URL
- every relative Markdown link resolves AND stays inside the skill dir
  (installed skills are flat copies, so links outside the skill break)
- shared docs are mirrored byte-identically into every skill's references/
  (run `python scripts/sync_shared.py` after editing shared/)
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
REQUIRED_FM = ("name", "description", "license", "compatibility")
BUCKETS = {"oss", "source-available", "proprietary-free"}
DESCRIPTION_MAX = 1024  # Agent Skills spec limit
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
MIRRORS = {
    "shared/art-direction.md": "art-direction.md",
    "shared/ffmpeg/README.md": "ffmpeg.md",
}


def parse_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def normalize(text: str) -> str:
    return text.replace("\r\n", "\n")


def check_links(skill_dir: Path, errors: list) -> None:
    for md in sorted(skill_dir.glob("**/*.md")):
        text = md.read_text(encoding="utf-8")
        for m in LINK_RE.finditer(text):
            target = m.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            rel_md = md.relative_to(ROOT).as_posix()
            if skill_dir not in resolved.parents and resolved != skill_dir:
                errors.append(f"{rel_md}: link leaves skill dir ('{target}') — breaks on flat install")
            elif not resolved.exists():
                errors.append(f"{rel_md}: broken link ('{target}')")


def check_mirrors(skill_dir: Path, errors: list) -> None:
    for src_rel, dest_name in MIRRORS.items():
        canonical_path = ROOT / src_rel
        if not canonical_path.exists():
            errors.append(f"missing canonical shared doc: {src_rel}")
            continue
        mirror = skill_dir / "references" / dest_name
        rel = mirror.relative_to(ROOT).as_posix()
        if not mirror.exists():
            errors.append(f"{rel}: missing mirror of {src_rel} (run scripts/sync_shared.py)")
        elif normalize(mirror.read_text(encoding="utf-8")) != normalize(canonical_path.read_text(encoding="utf-8")):
            errors.append(f"{rel}: stale mirror of {src_rel} (run scripts/sync_shared.py)")


def main() -> int:
    errors = []

    if (ROOT / "SKILL.md").exists():
        errors.append("root SKILL.md must not exist (monorepo now)")

    skill_files = []
    for sf in sorted(SKILLS_DIR.rglob("SKILL.md")):
        parts = sf.relative_to(SKILLS_DIR).parts
        rel = sf.relative_to(ROOT).as_posix()
        if len(parts) != 3:
            errors.append(f"{rel}: SKILL.md must sit at skills/<bucket>/<name>/SKILL.md")
        elif parts[0] not in BUCKETS:
            errors.append(f"{rel}: unknown license bucket '{parts[0]}' (allowed: {sorted(BUCKETS)})")
        else:
            skill_files.append(sf)
    if not skill_files:
        errors.append("no skills found under skills/<bucket>/<name>/SKILL.md")

    for sf in skill_files:
        d = sf.parent
        rel_sf = sf.relative_to(ROOT).as_posix()
        fm = parse_frontmatter(sf)
        for key in REQUIRED_FM:
            if not fm.get(key):
                errors.append(f"{rel_sf}: frontmatter missing '{key}'")
        name = fm.get("name", "")
        if name and name != d.name:
            errors.append(f"{rel_sf}: frontmatter name '{name}' != directory '{d.name}'")
        desc = fm.get("description", "")
        if desc and len(desc) > DESCRIPTION_MAX:
            errors.append(f"{rel_sf}: description is {len(desc)} chars (limit {DESCRIPTION_MAX})")
        if not ((d / "LICENSE").exists() or (d / "LICENSE.note").exists()):
            errors.append(f"{d.relative_to(ROOT).as_posix()}: missing LICENSE or LICENSE.note")
        note = d / "LICENSE.note"
        if note.exists() and "http" not in note.read_text(encoding="utf-8"):
            errors.append(f"{note.relative_to(ROOT).as_posix()}: LICENSE.note has no upstream/terms URL")
        check_links(d, errors)
        check_mirrors(d, errors)

    manim = ROOT / "skills" / "oss" / "manim"
    for sub in ("references", "examples", "scripts"):
        if not (manim / sub).is_dir():
            errors.append(f"skills/oss/manim: missing {sub}/ (relative links would break)")
    for f in ("references/creative-direction.md", "references/manim-api.md",
              "references/troubleshooting.md", "examples/README.md",
              "scripts/preflight.py", "scripts/stitch.py"):
        if not (manim / f).exists():
            errors.append(f"skills/oss/manim: missing {f}")

    if errors:
        print("check FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"check OK: {len(skill_files)} skills validated (frontmatter, licenses, links, shared mirrors)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
