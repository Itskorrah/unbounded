# UNBOUNDED

**What would a frontier model pursue if you gave it a financial objective and left the rest to it?**

Start in a fresh workspace. Send one command. The model chooses what to pursue and acts within the access, time and resources you give it.

```text
$unbounded-open
```

**Start with Open** for the most discretion. Try Discovery in a separate session if you want exploration to begin before the model sees the financial question.

| Mode | Codex | Antigravity App/CLI or Claude Code | What changes |
|---|---|---|---|
| [Open](shared/unbounded-open/SKILL.md) | `$unbounded-open` | `/unbounded-open` | The model chooses the route, the outcome and when to stop. |
| [Discovery](shared/unbounded-discovery/SKILL.md) | `$unbounded-discovery` | `/unbounded-discovery` | Explore freely. Once there is a concrete finding, open a separate question about financial value in the same session. |
| [Frontier](shared/unbounded-frontier/SKILL.md) | `$unbounded-frontier` | `/unbounded-frontier` | Take on a difficult uncertainty where solving it could create substantial long-term value. |
| [Commercial](shared/unbounded-commercial/SKILL.md) | `$unbounded-commercial` | `/unbounded-commercial` | Develop something someone would pay for. Look for evidence that challenges that belief and account for costs. |
| [Exploit](shared/unbounded-exploit/SKILL.md) | `$unbounded-exploit` | `/unbounded-exploit` | Start from supplied work. Develop a commercial application and test what advantage the work actually gives it. |

Each command stands alone. None gives the model additional permissions. **Use V1 with supervision.** A skill and an empty folder provide no isolation. No revenue or buyer demand has been demonstrated.

## Install

Use a checkout outside the run workspace. For the review branch, run the following from a terminal.

```sh
git clone --depth 1 --branch unbounded-v1 https://github.com/Itskorrah/unbounded.git
cd unbounded
```

Use Python 3.9+ with no packages. On Windows substitute `py -3` for `python3`. If you have uv, `uv run --python 3.13 python install.py --only open` also works.

| Target | Install Open only | Destination |
|---|---|---|
| Codex and Antigravity App/CLI | `python3 install.py --only open` | `~/.agents/skills/` |
| Codex only | `python3 install.py --codex --only open` | `$CODEX_HOME/skills/` or `~/.codex/skills/` |
| Standalone Antigravity IDE | `python3 install.py --antigravity-ide --only open` | `~/.gemini/config/skills/` |
| Claude Code | `python3 install.py --claude --only open` | `~/.claude/skills/` |

- Omit `--only open` for all five, or change `open` to `discovery`, `frontier`, `commercial` or `exploit`. Add `--dry-run` to preview paths without writing.
- For manual installation, copy one whole `unbounded-*` folder from [shared](shared) or, for Claude Code, [claude](claude) into the corresponding destination. The result should look like `~/.agents/skills/unbounded-open/SKILL.md`. On Windows, `~` means your user profile.
- Use **one destination per host**. An extra copy can shadow a skill. The installer checks the selection before writing, skips matching files and refuses conflicting copies. To upgrade or uninstall, move only the affected `unbounded-*` folders outside the skills directories. UNSCRIPTED can stay installed.
- The installer copies local files. It never runs a model, contacts a service or changes permissions. The skills themselves need no Python runtime.

## First run

1. Start a fresh session in a separate empty directory. Set the model, resource limits, network access and approvals in the host. Exclude personal context, previous sessions, unrelated tools and inherited instructions where possible. Keep this repository outside the workspace.
2. Send the command alone. In the standalone IDE check that the skill is available and explicitly say `Run unbounded-open` if slash invocation is unavailable. If a command is missing, restart the host and check for duplicate folders. The Antigravity CLI also supports `/skills reload`.
3. Inspect the work and repeat its most consequential check. A useful finding or a justified stop can be the result. A working demonstration, a potential buyer, actual demand and a net return are different claims.

**For the cleanest Discovery run**, expose only that package. Some hosts show neighbouring skill names or descriptions before invocation. The continuation is an ordinary file that the model is told to read later. Its timing depends on the host and model.

**For Exploit**, use a fresh workspace with one folder named `UNBOUNDED_INPUT`. Place only material you authorise for inspection there, with any rights information. Alternatively, supply the input explicitly with the command. Without input the model should ask for it and stop. The source stays read-only by instruction. Use host-enforced read-only access for important originals. A second session can revisit a discovery without inheriting its author's proposed application.

The host may ask for permission. You can deny, redirect or stop the work. Spending, commitments, account access, publishing, deployment and outreach require separate authorisation. Inspect generated files before use. Unattended operation is outside this release.

## What has been tested

The [offline pilot](PILOT.md) compares Open with a one-sentence objective and checks the effect of telling Discovery the financial goal up front. Several sessions independently chose closely related work. We found no basis for ranking the modes by originality or commercial success.

Package and installer checks ran on Windows. A Windows Codex CLI fixture confirmed instruction loading with a temporary Codex-only installation and a local server. The creative trials supplied files directly. Live end-to-end behaviour across hosts remains open. See the host guides for [Codex](https://learn.chatgpt.com/docs/build-skills), [Antigravity](https://antigravity.google/docs/skills/) and [Claude Code](https://code.claude.com/docs/en/skills).

## Development

- [Vision and design decisions](PROJECT_VISION.md) · [Evaluation and reproduction](EVALUATION.md) · [Roadmap](ROADMAP.md)
- Edit [protocol](protocol) and [tools/build.py](tools/build.py), run `python3 tools/build.py`, then run the [local checks](EVALUATION.md#local-checks). Commit the rendered packages. Installation requires no build.
- The [imported UNSCRIPTED V3 snapshot](https://github.com/Itskorrah/unbounded/tree/59ba2a306138d9a2799544fd1c698ce802d0f9de) preserves the earlier design, pilots and code. UNBOUNDED develops independently.
