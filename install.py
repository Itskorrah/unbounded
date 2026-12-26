"""Install UNBOUNDED for Codex and Antigravity, the standalone IDE or Claude Code."""

import argparse
import os
import stat
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODES = ("open", "discovery", "frontier", "commercial", "exploit")


def is_link(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(info.st_mode) or (
        os.name == "nt" and bool(info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    )


def package(folder, mode, claude):
    # Never copy arbitrary extras or follow links in an existing package.
    paths = ["SKILL.md", "references/skills.md"]
    if mode == "discovery":
        paths.append("references/next.md")
    if not claude:
        paths.append("agents/openai.yaml")
    files = {}
    for relative in paths:
        path = folder / relative
        if is_link(folder) or is_link(path.parent) or is_link(path) or not path.is_file():
            raise FileExistsError(f"Missing or unsafe package file: {path}")
        files[relative] = path.read_bytes()
    return files


def install(root, modes, dry_run=False, claude=False):
    # Check the entire selection before making changes. Preserve local edits and older versions.
    pending = {}
    for mode in modes:
        name = f"unbounded-{mode}"
        source, target = ROOT / ("claude" if claude else "shared") / name, root / name
        files = package(source, mode, claude)
        if is_link(target) or target.exists():
            try:
                matches = not is_link(target) and target.is_dir() and package(target, mode, claude) == files
            except FileExistsError:
                matches = False
            if matches:
                print(f"Already present  {target}")
                continue
            raise FileExistsError(f"Move the existing {target} outside the skills directory first.")
        pending[target] = files

    for folder, files in pending.items():
        if dry_run:
            print(f"Would install  {folder}")
            continue
        folder.mkdir(parents=True, exist_ok=False)
        for relative, data in files.items():
            path = folder / relative
            path.parent.mkdir(exist_ok=True)
            with path.open("xb") as stream:
                stream.write(data)
        print(f"Installed  {folder}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=MODES, help="Install only this mode (default is all five).")
    host = parser.add_mutually_exclusive_group()
    host.add_argument("--codex", action="store_true",
                      help="Target CODEX_HOME/skills (default ~/.codex/skills) for Codex alone.")
    host.add_argument("--antigravity-ide", action="store_true",
                      help="Target ~/.gemini/config/skills for the standalone Antigravity IDE.")
    host.add_argument("--claude", action="store_true", help="Target ~/.claude/skills for Claude Code.")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing.")
    args = parser.parse_args()
    selection = [args.only] if args.only else MODES
    try:
        root = Path.home() / ".agents/skills"
        if args.codex:
            config = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
            if not config.is_absolute():
                parser.error("Use an absolute CODEX_HOME")
            root = config / "skills"
        elif args.claude:
            root = Path.home() / ".claude/skills"
        elif args.antigravity_ide:
            root = Path.home() / ".gemini/config/skills"
        install(root, selection, args.dry_run, args.claude)
    except OSError as error:
        sys.exit(str(error))
