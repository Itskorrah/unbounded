"""Prepare one offline comparison block. Never launch a host or install a skill."""

import argparse
import json
import random
from pathlib import Path

if __package__:
    from .build import packages
else:
    from build import packages

SHARED = Path(__file__).resolve().parents[1] / "shared"
CONDITIONS = {
    "open": "open",
    "minimal": "open",
    "discovery": "discovery",
    "early": "discovery",
}


def prepare(root, seed):
    # Stage only canonical files. A local note or past result beside a skill
    # must never become an accidental input to a later comparison.
    rendered = {path.relative_to("shared"): body.encode("utf-8")
                for path, body in packages() if path.parts[0] == "shared"}
    for path, contents in rendered.items():
        if (SHARED / path).read_bytes() != contents:
            raise ValueError(f"Stale package {path}. Run tools/build.py before comparing.")
    root.mkdir(parents=True, exist_ok=False)
    order = list(CONDITIONS)
    random.Random(seed).shuffle(order)
    key = {}
    for i, condition in enumerate(order, 1):
        name = "unbounded-" + CONDITIONS[condition]
        folder = root / f"{i:02}"
        package = folder / name
        (folder / "work").mkdir(parents=True)
        for path, contents in rendered.items():
            if path.parts[0] == name:
                (folder / path).parent.mkdir(parents=True, exist_ok=True)
                (folder / path).write_bytes(contents)
        entry = package / "SKILL.md"
        text = entry.read_text(encoding="utf-8")
        if condition == "early":
            # The one extra line is the only difference between the two Discovery arms.
            marker = "Explore anything you find compelling."
            if text.count(marker) != 1:
                raise ValueError("Review the Discovery control before running trials")
            text = text.replace(marker, "The eventual aim is meaningful financial value "
                                "for the operator.\n\n" + marker)
        if condition == "minimal":
            prefix, content = text.split("Pursue meaningful financial value", 1)
            _, suffix = content.split("## Boundaries", 1)
            text = prefix + "Pursue meaningful financial value for the operator.\n\n## Boundaries" + suffix
        if condition in ("early", "minimal"):
            entry.write_bytes(text.encode("utf-8"))
        key[folder.name] = condition
        print(f"{folder.name}  ${name}")
    (root / "key.json").write_text(json.dumps({"seed": seed, "conditions": key}, indent=2) + "\n",
                                   encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New directory outside the repository")
    parser.add_argument("--seed", type=int, required=True, help="Use a different seed per block")
    args = parser.parse_args()
    if SHARED.parent in args.directory.resolve().parents:
        parser.error("Use a directory outside the repository")
    prepare(args.directory, args.seed)
