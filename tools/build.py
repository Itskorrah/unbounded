"""Render standalone packages from the editable protocol files. Python 3.9+."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = {
    "open": "Choose your own path to financial value",
    "discovery": "Follow an idea of your own choosing wherever it leads",
    "frontier": "Pursue a difficult possibility with long-term upside",
    "commercial": "Develop something people would realistically pay for",
    "exploit": "Find and develop a valuable use for supplied work",
}


def source(name):
    return (ROOT / "protocol" / f"{name}.md").read_text(encoding="utf-8").strip()


def packages():
    for mode, summary in MODES.items():
        name = f"unbounded-{mode}"
        description = (f"{summary}. Use only on explicit invocation of {name} "
                       "by the user. Skip mentions, edits and other modes.")
        objective = source(mode)
        if mode != "discovery":
            objective += "\n\n" + source("evidence")
        body = f"""# UNBOUNDED · {mode.title()}

Start only when the user explicitly asks to run `{name}` itself. A quoted command, a question or another mode does not start this run. Don't ask for a creative brief or a vote.

{objective}

{source('boundaries')}

## Optional skills

You can make and reuse tools or skills within this run. If you make a skill, read [the local instructions](references/skills.md). Never install it or expand permissions.
"""
        for host in ("shared", "claude"):
            folder = Path(host) / name
            extra = "disable-model-invocation: true\n" if host == "claude" else ""
            header = f"---\nname: {name}\ndescription: {json.dumps(description)}\n{extra}---\n\n"
            yield folder / "SKILL.md", header + body
            yield folder / "references/skills.md", source("skills") + "\n"
            if mode == "discovery":
                follow_up = source("references/next") + "\n\n" + source("evidence")
                yield folder / "references/next.md", follow_up + "\n"
        yield Path("shared") / name / "agents/openai.yaml", f"""interface:
  display_name: "UNBOUNDED · {mode.title()}"
  short_description: "{summary}"
  default_prompt: "${name}"
policy:
  allow_implicit_invocation: false
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on drift without writing.")
    args = parser.parse_args()
    stale = []
    for relative, contents in packages():
        target = ROOT / relative
        if args.check:
            if not target.is_file() or target.read_text(encoding="utf-8") != contents:
                stale.append(str(relative))
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(contents.encode("utf-8"))
    if stale:
        raise SystemExit("Run python3 tools/build.py to refresh " + ", ".join(stale))


if __name__ == "__main__":
    main()
