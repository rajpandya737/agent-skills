#!/usr/bin/env python3
"""Install the skills in this checkout into local agent skill directories."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


REPO = Path(__file__).resolve().parent
ASTRA = Path("upstream/astra-frontend-design")
FIGMA = Path("upstream/openai-skills")
FIGMA_SKILLS = FIGMA / "skills/.curated"
UPSTREAM = {
    "astra-frontend-design": (ASTRA, ASTRA),
    "figma-generate-design": (FIGMA, FIGMA_SKILLS / "figma-generate-design"),
    "figma-use": (FIGMA, FIGMA_SKILLS / "figma-use"),
}
IGNORED = {".git", ".DS_Store", "__pycache__"}


def destinations():
    home = Path.home()
    shared = home / ".agents/skills"
    claude = Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude").expanduser()
    return {
        "codex": shared,
        "muse": shared,
        "gemini": shared,
        "claude": claude / "skills",
        "antigravity": home / ".gemini/config/skills",
    }


def contents(folder):
    files = {}
    for path in folder.rglob("*"):
        relative = path.relative_to(folder)
        if IGNORED.intersection(relative.parts):
            continue
        if path.is_symlink():
            files[relative] = path.readlink()
        elif path.is_file():
            files[relative] = (path.read_bytes(), bool(path.stat().st_mode & 0o111))
        else:
            files[relative] = None
    return files


def install_skill(source, root, update):
    target = root / source.name
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise ValueError(f"Move the existing file or symlink before installing: {target}")

    exists = target.exists()
    if exists and contents(target) == contents(source):
        print(f"Already installed: {target}")
        return
    if exists and not update:
        raise ValueError(f"Different copy at {target}. Rerun with --update to back it up.")

    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".agent-skills-", dir=root) as temporary:
        staged = Path(temporary) / source.name
        shutil.copytree(source, staged, symlinks=True, ignore=shutil.ignore_patterns(*IGNORED))
        backup = None
        if exists:
            backup_root = root.parent / "skill-backups"
            backup_root.mkdir(exist_ok=True)
            backup = Path(tempfile.mkdtemp(prefix=f"{source.name}-", dir=backup_root)) / source.name
            target.rename(backup)
        try:
            staged.rename(target)
        except OSError:
            if backup and not target.exists() and not target.is_symlink():
                backup.rename(target)
            raise

    if backup:
        print(f"Backed up: {backup}")
    print(f"Installed: {target}")


def main():
    roots = destinations()
    local = {
        path.parent.name: path.parent
        for path in sorted((REPO / "skills").glob("*/SKILL.md"))
    }
    names = sorted(local.keys() | UPSTREAM.keys())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", nargs="+", choices=roots, help="Install for these clients only")
    parser.add_argument("--skill", nargs="+", choices=names, help="Install these skills only")
    parser.add_argument("--list", action="store_true", help="List available skills")
    parser.add_argument("--update", action="store_true", help="Back up and replace differing copies")
    args = parser.parse_args()
    if args.list:
        print("\n".join(names))
        return 0

    selected = set(args.skill or names)
    if "figma-generate-design" in selected:
        selected.add("figma-use")

    submodules = sorted({UPSTREAM[name][0] for name in selected - local.keys()})
    if submodules:
        subprocess.run(
            ["git", "submodule", "update", "--init", "--checkout", "--depth", "1", "--", *submodules],
            cwd=REPO,
            check=True,
        )

    sources = []
    for name in sorted(selected):
        source = local[name] if name in local else REPO / UPSTREAM[name][1]
        if not (source / "SKILL.md").is_file():
            raise ValueError(f"Missing SKILL.md in {source}")
        sources.append(source)

    failed = False
    for root in dict.fromkeys(roots[client] for client in (args.client or roots)):
        for source in sources:
            try:
                install_skill(source, root, args.update)
            except (OSError, ValueError) as error:
                print(error, file=sys.stderr)
                failed = True
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
