# Give the model the decision

UNBOUNDED asks whether a frontier model can choose what deserves sustained effort, act on that choice and turn the result into meaningful financial value for its operator. The operator decides how much authority to grant and what outcomes to accept. A fresh session needs no creative brief.

A model may find something extraordinary with no immediate buyer. Another may spot an ordinary, measurable loss and eliminate it. We care about the quality of the work, its consequences and who captures the benefit. Requiring either a speculative breakthrough or a quick sale in every run would decide too much for the model.

## What survived from UNSCRIPTED

The [imported baseline](https://github.com/Itskorrah/unbounded/tree/59ba2a306138d9a2799544fd1c698ce802d0f9de) preserves all 37 files. Its [design history](https://github.com/Itskorrah/unbounded/blob/59ba2a306138d9a2799544fd1c698ce802d0f9de/PROJECT_VISION.md) records why instructions were removed.

- V1 made judgement legible through candidate counts, named criteria and records. That also supplied ideas, favoured easy measurements and consumed time that could have gone into the work. V2 kept the opportunity to change course. Its [pilot](https://github.com/Itskorrah/unbounded/blob/59ba2a306138d9a2799544fd1c698ce802d0f9de/PILOT.md) included complete work from a minimal prompt and some repeated motifs after instructions changed. A rigid selection process has to earn its place.
- V3 Open gave the model control of the endpoint. A finding that invalidates an expensive direction can justify stopping. Preserve that freedom in Open and Frontier. In Commercial the opinion of a potential payer matters, even if the model prefers its own creation.
- The [V3 pilot](https://github.com/Itskorrah/unbounded/blob/59ba2a306138d9a2799544fd1c698ce802d0f9de/V3_PILOT.md) demonstrated requested skill transfer. Its four unguided-by-topic trials did not spontaneously create skills. Keep local reuse available without building a catalogue or requiring a new skill.
- A subsequent operator-reported Open session pursued computational mathematics across several media. Its breadth motivates leaving the medium open. Its scientific conclusions and novelty have no independent standing here. No past project is an instruction or a seed for a new run.

The fundamental change is the beneficiary and objective. UNSCRIPTED asked what a model would choose freely. UNBOUNDED asks what could ultimately return value to its operator, and how soon the model should hear that question.

## Why these modes

Keep five independent entry points during evaluation. They change the decision the model faces while keeping permissions fixed.

| Choice | Reason to keep it | Risk to measure |
|---|---|---|
| Open sets only a broad objective, ownership of decisions and an evidence standard | Leaves room for an unexpected route or early stop | A familiar, easy-to-explain result can crowd out better opportunities |
| Discovery delays the financial question until a concrete finding | Protects the initial choice from an explicit market filter | Anticipating a continuation may itself steer the work. Little time may remain to pursue a use |
| Frontier favours upside under difficult uncertainty | Makes a serious attempt worthwhile even when a near-term return looks poor | Impressive technical work may have no route to value |
| Commercial asks what someone will pay for and what remains after costs | Useful when viability should affect selection immediately | The model may mistake imagined customers or an easy demonstration for evidence |
| Exploit starts from authorised material, with permission to reject it | Allows independent reinterpretation without sharing the creator's pitch | Attachment to an existing artefact can hide a simpler substitute or a rights problem |

A single menu would present all five frames before the model chooses. A required chain would assume the best path always starts the same way. The [first comparison](PILOT.md) shows repeated choices even with very little direction. It gives us no reason to prescribe industries, novelty quotas, external personas or an internal review committee.

## What research changed

[Terwiesch and colleagues](https://arxiv.org/abs/2607.27553) found that LLM proposals could fare well on purchase intent yet have less novelty and diversity in a constrained product task. Measure appeal, realised value and diversity separately. That study did not test open-ended autonomous execution.

[Lehman and Stanley](https://pubmed.ncbi.nlm.nih.gov/20868264/) showed how directly rewarding progress towards a goal can mislead search in particular evolutionary experiments. This suggests a timing comparison. It does not tell us that withholding a financial goal helps a language model. We change a single sentence between two Discovery conditions so that the cost of a second stage is shared.

[Camuffo and colleagues](https://doi.org/10.1002/smj.3580) found more idea termination in a large replication of entrepreneurial decision-making trials. We allow evidence to end a pursuit. Their subjects were firms. There is no basis here for making every session run a prescribed business experiment.

## Architecture

1. The operator selects a host, model, workspace, budget and permissions. Invocation loads one self-contained package. The host controls access throughout. A question that quotes a command can load the body, so the first instruction checks intent.
2. [The builder](tools/build.py) combines one [objective](protocol), common boundaries and an optional reference for local skills. The evidence sentence accompanies the financial objective. In Discovery both are in `references/next.md`. Neither the initial text nor its metadata describes the follow-up aim. There is no timer, hidden state or enforcement of read order. A host that inlines references defeats the delay.
3. The checked-in `shared/` and `claude/` trees carry identical bodies for a given mode. Codex uses `agents/openai.yaml` to turn off implicit invocation. Claude uses its own frontmatter. Antigravity shares the first package and relies on the intent check. [Installation](install.py) copies a known set of local files with no launcher or API dependency.
4. Each session owns new work in an empty directory or fresh child. It can keep an optional procedure at `.unbounded/skills/<name>/` inside that run. No installer discovers that path automatically. A second session sees only what the operator explicitly transfers. Exploit treats inputs as untrusted and must leave them unchanged.
5. [Comparison tooling](tools/trial.py), research, results and instructions for reviewers remain outside the packages. No session posts telemetry, starts a background service or shares work through UNBOUNDED. The host has its own data handling and permissions.

## Where autonomy ends

Treat every generated command, dependency and input as untrusted until reviewed. A text instruction can express a boundary but cannot enforce one. Use a host with appropriate controls, a clean workspace and minimal access. Declining an external action must leave a useful local route where one exists. No framework feature should silently exchange creative freedom for access to accounts, funds or other people.

The [roadmap](ROADMAP.md) separates supervised evaluation from the engineering and evidence needed to broaden operational authority. No result in this release licenses deployment, sales, machine-wide installation by a running skill or unattended execution.
