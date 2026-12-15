"""Link selected skills to an agent directory. Python 3.9+, Git for external sources."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def catalog():
    items = {p.parent.name: p.parent for p in (ROOT / "skills").glob("*/SKILL.md")}
    for key, source in json.loads((ROOT / "external/sources.json").read_text()).items():
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", source["repo"]):
            raise ValueError("Invalid repository")
        if not re.fullmatch("[a-f0-9]{40}", source["revision"]):
            raise ValueError("Expected a full Git commit")
        for path in source["skills"]:
            if not re.fullmatch(r"skills/(?:[a-z0-9-]+/)*[a-z0-9-]+", path):
                raise ValueError(f"Invalid skill path {path}")
            name = Path(path).name
            if name in items:
                raise ValueError(f"Duplicate skill {name}")
            items[name] = (key, source, path)
    return items


def fetch(source):
    rev = source["revision"]
    base = ROOT / ".external" / rev
    url = "https://github.com/" + source["repo"] + ".git"

    def git(directory, *args):
        return subprocess.check_output(["git", "-C", str(directory), *args], text=True).strip()

    def verify(directory):
        if (directory.is_symlink() or not (directory / ".git").is_dir()
                or git(directory, "rev-parse", "HEAD") != rev
                or git(directory, "status", "--porcelain", "--ignored")):
            raise ValueError(f"Inspect incomplete or modified checkout at {directory}")

    if base.exists():
        verify(base)
    else:
        base.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=base.parent) as temp:
            checkout = Path(temp) / "checkout"
            checkout.mkdir()
            git(checkout, "init", "-q")
            git(checkout, "fetch", "-q", "--depth=1", url, rev)
            git(checkout, "checkout", "-q", "--detach", rev)
            verify(checkout)
            checkout.rename(base)
    return base


def manage(action, names, target):
    items = catalog()
    if action == "list":
        for name, item in sorted(items.items()):
            print(name, item[0] if isinstance(item, tuple) else "local")
        return
    plan = []
    defaults = sorted(k for k, v in items.items() if isinstance(v, Path))
    for name in dict.fromkeys(names or defaults):
        if name not in items:
            raise ValueError(f"Unknown skill {name}")
        item = items[name]
        dest = target / name
        if isinstance(item, tuple):
            _, source, rel = item
            src = ROOT / ".external" / source["revision"] / rel
            if action == "install":
                base = fetch(source)
                if not src.resolve().is_relative_to(base) or any(p.is_symlink() for p in src.rglob("*")):
                    raise ValueError(f"Unsafe path in {name}")
        else:
            src = item
        ours = dest.is_symlink() and os.readlink(dest) == str(src)
        if action == "remove":
            if ours:
                plan.append((dest, src))
        elif not (src / "SKILL.md").is_file():
            raise ValueError(f"Missing SKILL.md for {name}")
        elif not ours:
            if os.path.lexists(dest):
                raise ValueError(f"Already occupied: {dest}")
            plan.append((dest, src))

    if plan and action == "install":
        target.mkdir(parents=True, exist_ok=True)
        linked = []
        try:
            for dest, src in plan:
                dest.symlink_to(src, target_is_directory=True)
                linked.append((dest, src))
        except OSError:
            for dest, src in linked:
                if dest.is_symlink() and os.readlink(dest) == str(src):
                    dest.unlink()
            raise
    for dest, src in plan:
        if action == "remove":
            dest.unlink()
        print(action, dest)
    if not plan:
        print("No changes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["list", "install", "remove"])
    parser.add_argument("names", nargs="*", help="Defaults to all local skills")
    parser.add_argument("--target", type=Path, default=Path.home() / ".agents/skills")
    args = parser.parse_args()
    try:
        manage(args.action, args.names, args.target.expanduser())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
