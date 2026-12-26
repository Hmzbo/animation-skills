"""Mirror shared cross-skill docs into every skill's references/ folder.

Skills are installed flat (skills/<bucket>/<name>/ -> <target>/<name>/), so
anything a skill links to must live inside its own directory. The canonical
copies live in shared/; this script mirrors them into each skill so every
skill stays self-contained both in the monorepo and after install.

Usage:
  python scripts/sync_shared.py           # copy canonical -> skills
  python scripts/sync_shared.py --check   # exit 1 if any mirror is missing/stale
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

# canonical source (relative to repo root) -> filename inside each skill's references/
MIRRORS = {
    "shared/art-direction.md": "art-direction.md",
    "shared/ffmpeg/README.md": "ffmpeg.md",
}


def normalize(text: str) -> str:
    return text.replace("\r\n", "\n")


def skill_dirs():
    return sorted(p.parent for p in SKILLS_DIR.glob("*/*/SKILL.md"))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Mirror shared docs into every skill")
    ap.add_argument("--check", action="store_true", help="report stale mirrors, write nothing")
    args = ap.parse_args(argv)

    skills = skill_dirs()
    stale = []
    written = 0
    for src_rel, dest_name in MIRRORS.items():
        src = ROOT / src_rel
        if not src.exists():
            print(f"error: missing canonical shared doc: {src_rel}", file=sys.stderr)
            return 2
        canonical = normalize(src.read_text(encoding="utf-8"))
        for skill in skills:
            dest = skill / "references" / dest_name
            current = normalize(dest.read_text(encoding="utf-8")) if dest.exists() else None
            if current == canonical:
                continue
            stale.append(dest.relative_to(ROOT).as_posix())
            if not args.check:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(canonical, encoding="utf-8")
                written += 1
            elif current is None:
                stale[-1] += " (missing)"

    if args.check:
        if stale:
            print("shared docs out of sync — run `python scripts/sync_shared.py`:")
            for item in stale:
                print(f"  {item}")
            return 1
        print(f"shared docs in sync ({len(skills)} skills x {len(MIRRORS)} mirrors)")
        return 0

    print(f"mirrored {len(MIRRORS)} shared docs -> {len(skills)} skills ({written} files written)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
