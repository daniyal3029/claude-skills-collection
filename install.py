#!/usr/bin/env python3
"""Install skills from this collection into Claude Code (works on Windows, macOS, Linux).

Examples
  python3 install.py --list                                   # categories, presets, packs
  python3 install.py --category FRONTEND --preset core        # recommended: no overlapping skills
  python3 install.py --all --preset core                      # core preset of every category
  python3 install.py --category FRONTEND --pack nextjs--next.js--vercel
  python3 install.py --skill explain-backend                  # one skill, any category
  python3 install.py --category FRONTEND --preset core --project            # into ./.claude/skills
  python3 install.py --category FRONTEND --preset core --project ../my-app  # into ../my-app/.claude/skills
  python3 install.py --category FRONTEND --preset core --dry-run
  python3 install.py --all --preset core --project --lean    # only key skills load automatically

Skills go to ~/.claude/skills by default (all projects). Existing skills are never
overwritten unless you pass --force. Packs whose license does not allow re-hosting
contain an upstream.json instead of files; those are downloaded from the original
repository, pinned to the reviewed commit, at install time (needs git).
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def categories() -> list[Path]:
    return sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name.isupper())


def packs(cat: Path) -> list[Path]:
    return sorted(p for p in cat.iterdir() if p.is_dir() and (p / "SOURCE.md").exists())


def read_preset(cat: Path, name: str) -> list[str]:
    f = cat / "presets" / f"{name}.txt"
    if not f.exists():
        sys.exit(f"error: no preset '{name}' in {cat.name} (expected {f})")
    return [ln.split("#", 1)[0].strip() for ln in f.read_text(encoding="utf-8").splitlines()
            if ln.split("#", 1)[0].strip()]


def set_skill_name(skill_dir: Path, name: str) -> None:
    """Make the frontmatter name match the installed folder (some skills are renamed here to avoid clashes)."""
    f = skill_dir / "SKILL.md"
    text = f.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return
    end = text.find("\n---", 3)
    if end == -1:
        return
    head, rest = text[:end], text[end:]
    lines = head.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("name:"):
            if ln.split(":", 1)[1].strip().strip("'\"") != name:
                lines[i] = f"name: {name}"
                f.write_text("\n".join(lines) + rest, encoding="utf-8")
            return


def set_manual(skill_dir: Path) -> None:
    """Add disable-model-invocation: true, so the skill's description stays out of Claude's context
    and the skill only runs when the user types /name."""
    f = skill_dir / "SKILL.md"
    text = f.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return
    end = text.find("\n---", 3)
    if end == -1:
        return
    lines = text[:end].split("\n")
    lines = [ln for ln in lines if not ln.startswith("disable-model-invocation:")]
    at = next((i + 1 for i, ln in enumerate(lines) if ln.startswith("name:")), 1)
    lines.insert(at, "disable-model-invocation: true")
    f.write_text("\n".join(lines) + text[end:], encoding="utf-8")


def auto_skills() -> set[str]:
    """Skills that stay automatic in --lean mode (presets/auto.txt of every category)."""
    out: set[str] = set()
    for c in categories():
        if (c / "presets" / "auto.txt").exists():
            out |= set(read_preset(c, "auto"))
    return out


def fetch_upstream(pack: Path, tmp: Path) -> dict[str, Path]:
    """Download a non-redistributable pack from its original source. Returns {skill_name: folder}."""
    spec = json.loads((pack / "upstream.json").read_text(encoding="utf-8"))
    out: dict[str, Path] = {}
    dest = tmp / pack.name
    dest.mkdir(parents=True, exist_ok=True)
    if spec["type"] == "git":
        if not shutil.which("git"):
            print(f"  [warn] git not found; cannot fetch {pack.name}")
            return out
        run = lambda *a: subprocess.run(["git", "-C", str(dest), *a], check=True,
                                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        run("init", "-q")
        run("remote", "add", "origin", spec["repo"])
        run("sparse-checkout", "set", "--no-cone", *[f"/{p}/" for p in spec["skills"].values()])
        run("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", spec["commit"])
        run("checkout", "-q", "FETCH_HEAD")
        for name, rel in spec["skills"].items():
            if (dest / rel / "SKILL.md").exists():
                out[name] = dest / rel
    elif spec["type"] == "http":
        for name, files in spec["skills"].items():
            for relfile, url in files.items():
                target = dest / name / relfile
                target.parent.mkdir(parents=True, exist_ok=True)
                req = urllib.request.Request(url, headers={"User-Agent": "skills-collection-installer/1.0"})
                with urllib.request.urlopen(req, timeout=30) as r:  # noqa: S310 (URLs are reviewed, in repo)
                    target.write_bytes(r.read())
            out[name] = dest / name
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--category", action="append", default=[], help="category folder, e.g. FRONTEND (repeatable)")
    ap.add_argument("--all", action="store_true", help="all categories")
    ap.add_argument("--preset", action="append", default=[], help="preset name, e.g. core (repeatable)")
    ap.add_argument("--pack", action="append", default=[], help="pack folder name (repeatable)")
    ap.add_argument("--skill", action="append", default=[], help="skill name (repeatable)")
    ap.add_argument("--target", help="skills folder (default: ~/.claude/skills)")
    ap.add_argument("--project", nargs="?", const=".", metavar="DIR",
                    help="install into DIR/.claude/skills (DIR defaults to the current folder)")
    ap.add_argument("--force", action="store_true", help="replace skills that are already installed")
    ap.add_argument("--dry-run", action="store_true", help="show what would happen")
    ap.add_argument("--list", action="store_true", help="list categories, presets and packs")
    ap.add_argument("--lean", action="store_true",
                    help="only the key skills in presets/auto.txt load automatically; the rest become "
                         "manual (type /name), so their descriptions cost no context")
    ap.add_argument("--manual", action="store_true", help="every installed skill becomes manual (type /name)")
    a = ap.parse_args()

    cats = categories()
    if a.list:
        for c in cats:
            presets = sorted(p.stem for p in (c / "presets").glob("*.txt")) if (c / "presets").exists() else []
            print(f"{c.name}  presets: {', '.join(presets) or '-'}")
            for p in packs(c):
                local = {s.parent.name for s in (p / "skills").glob("*/SKILL.md")} if (p / "skills").exists() else set()
                up = set(json.loads((p / "upstream.json").read_text(encoding="utf-8"))["skills"]) \
                    if (p / "upstream.json").exists() else set()
                kind = "plugin" if (p / "plugin").exists() else "link" if (p / "link.txt").exists() and not local \
                    else "upstream" if up and not local else "skills+upstream" if up - local else "skills"
                n = len(local | up)
                print(f"    {p.name}  [{kind}{', ' + str(n) + ' skills' if n else ''}]")
        return 0

    chosen = cats if a.all or (a.skill and not a.category) else [ROOT / c for c in a.category]
    if not chosen:
        ap.error("give --category NAME, --all, --skill NAME, or --list")
    for c in chosen:
        if not c.is_dir():
            sys.exit(f"error: no category folder {c.name}")

    target = Path(a.project).expanduser() / ".claude" / "skills" if a.project else \
        Path(a.target).expanduser() if a.target else Path.home() / ".claude" / "skills"
    if not a.dry_run:
        target.mkdir(parents=True, exist_ok=True)

    auto = auto_skills() if a.lean else set()
    installed = skipped = manual = 0
    wanted_all: set[str] = set()
    found: set[str] = set()
    with tempfile.TemporaryDirectory() as tmpd:
        tmp = Path(tmpd)
        for c in chosen:
            wanted = set(a.skill)
            for pr in a.preset:
                if (c / "presets" / f"{pr}.txt").exists() or len(chosen) == 1:
                    wanted |= set(read_preset(c, pr))
            wanted_all |= wanted
            filtering = bool(wanted)
            for p in packs(c):
                if a.pack and p.name not in a.pack:
                    continue
                if (p / "link.txt").exists() and not (p / "skills").exists():
                    if not filtering:
                        print(f"[link]   {c.name}/{p.name}: " + (p / "link.txt").read_text(encoding="utf-8").strip())
                    continue
                if (p / "plugin").exists() and not (p / "skills").exists():
                    if not filtering:
                        print(f"[plugin] {c.name}/{p.name}: install it inside Claude Code; see its SOURCE.md")
                    continue
                # names this pack provides
                # local copies first; upstream.json lists skills fetched from the source at install time
                available: dict[str, Path | None] = {}
                if (p / "skills").exists():
                    available = {s.name: s for s in (p / "skills").iterdir() if (s / "SKILL.md").exists()}
                if (p / "upstream.json").exists():
                    for n in json.loads((p / "upstream.json").read_text(encoding="utf-8"))["skills"]:
                        available.setdefault(n, None)
                if not available:
                    continue
                todo = [n for n in available if not filtering or n in wanted]
                if not todo:
                    continue
                if any(available.get(n) is None for n in todo) and not a.dry_run:
                    try:
                        for n, path in fetch_upstream(p, tmp).items():
                            if available.get(n) is None:
                                available[n] = path
                    except Exception as e:  # network or git failure
                        print(f"  [warn] could not fetch {p.name} from upstream: {e}")
                for name in todo:
                    found.add(name)
                    dest = target / name
                    src = available.get(name)
                    if dest.exists() and not a.force:
                        print(f"[skip]   {name} already installed (use --force to replace)")
                        skipped += 1
                        continue
                    if a.dry_run:
                        print(f"[would]  {name}  <- {c.name}/{p.name}")
                        continue
                    if src is None:
                        print(f"[warn]   {name}: upstream fetch failed, not installed")
                        continue
                    if dest.exists():
                        shutil.rmtree(dest)
                    shutil.copytree(src, dest, ignore=shutil.ignore_patterns(".git", ".github", "evals", "node_modules"))
                    set_skill_name(dest, name)
                    if a.manual or (a.lean and name not in auto):
                        set_manual(dest)
                        manual += 1
                    print(f"[ok]     {name}  <- {c.name}/{p.name}")
                    installed += 1
    missing = sorted(wanted_all - found)
    if missing and not a.pack:
        print(f"[warn] not found: {', '.join(missing)}")
    print(f"\nInstalled {installed}, skipped {skipped} -> {target}")
    if a.lean or a.manual:
        print(f"{installed - manual} load automatically, {manual} are manual: type /<name> to use one.")
    if skipped and (a.lean or a.manual):
        print("Skipped skills were left as they were; add --force to reinstall them in this mode.")
    print("Start a new Claude Code session to load new skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
