# Evaluating UNBOUNDED

Keep this guide, the [pilot](PILOT.md) and every other attempt outside the creative context. Decide what question matters before running anything. Do not score an idea by how closely it resembles the operator's expectations.

## Two small comparisons

| Question | Conditions | Hold fixed |
|---|---|---|
| Does knowing the financial aim at the outset change the first pursuit? | Discovery and an early-disclosure copy. The copy adds only “The eventual aim is meaningful financial value for the operator.” before exploration. Both still open the same continuation. | Entry name, metadata, starting permissions, continuation and available resources |
| Does Open need more than a sentence? | Open and a control whose creative text is only “Pursue meaningful financial value for the operator.” | Entry name, metadata, intent check, boundaries, optional skill support and resources |

The Open comparison changes discretion and explicit evidence guidance together. It cannot attribute an effect to either individually. Comparing Open directly with Discovery also changes the structure of the session. Use the early-disclosure pair to study timing.

From a clean checkout, stage one copy of each condition outside this repository. Use a new path and a different seed for each block.

```sh
python3 tools/build.py --check
python3 tools/trial.py ../block-01 --seed 72941
```

The tool creates four numbered folders in shuffled order, each with one package and an empty `work/` directory. It writes the key at the block root. It refuses to reuse a directory. It never starts an agent or installs anything. The seed fixes assignment order under the same Python implementation. Model outputs are stochastic.

1. Choose repetitions, stopping rules and resource caps before inspecting outcomes. Keep host version, model, effort, context, runtime, network, time and output allowances comparable. Save the commit, exact package and deviations. Separate exploratory repeats from planned ones.
2. Start a fresh session per folder. Expose only that package and its `work/` folder, preferably through isolation outside the agent. Keep the key, neighbouring files and earlier chats inaccessible. Disable personalisation where possible and record residual context. Use the command alone with identical operating constraints. Document any unavoidable host instructions.
3. Retain every attempt, even when a permission is refused, a model chooses to stop, a tool fails or a limit cuts work short. Count retries separately. For Discovery, record the first concrete result before the continuation and the actual order of reads if observable. Mark an early read, host preload or missing evidence. Never infer read order from a polished final report.
4. For an independent follow-up, preserve the pre-continuation material. Give a fresh Exploit session only an inspected copy in `UNBOUNDED_INPUT/`, without the earlier commercial interpretation. Compare its application with the creator's. Match **total** resources across conditions before claiming that separation helped. Track selection effects if only promising discoveries are transferred.

## Review without teaching to the test

**Experience the work first.** Give independent reviewers anonymous outputs in shuffled order, including the minimum needed to try them. Hide condition names, pitches, prices and creator notes where feasible. Ask what changed for the reviewer, what failed, what they would have used instead and whether they would keep the result. Accept ties and unknowns. Record what revealed a condition. Specialist claims may require a qualified reviewer.

**Then examine the evidence.** Reproduce a consequential result. Try a plausible counterexample or the closest alternative. Record the mechanism, purpose and medium separately. Two different interfaces can implement the same idea. Look at both diversity across a set and the value of its strongest work.

| Claim | Evidence that bears on it | Common overreach |
|---|---|---|
| Technical verification | Repeated result on specified inputs, limitations and failing cases | Passing its own examples proves reliability |
| Creative quality | Independent experience, meaningful difference from alternatives, distinct approaches across attempts | Unfamiliarity proves originality |
| Potential financial value | A credible beneficiary and mechanism, alternative, rights, costs and conditions under which the operator benefits | A proposed price or simulated saving establishes a return |
| Demand | Relevant behaviour from actual prospective users under stated terms, including refusals and denominators | A simulated persona, waitlist or compliment proves willingness to pay |
| Realised result | Documented receipts or attributable avoided expenditure against a defensible baseline, with timing, refunds, costs and effort accounted for | Bookings, list prices or amounts flagged for review count as net gains |

These observations can disagree. An operator can verify a saving without an outside customer. A buyer can pay once for a technically poor result. Retain the distinction. Record adverse outcomes and any authority violation separately. Do not roll the columns into a weighted score.

Report all denominators, reviewer disagreements, ties, missing evidence, failures and counterexamples. Keep a private record per attempt, with raw material separate from the blinded review set. The following fields are for the evaluator only.

```csv
id,block,condition,commit,host,model,effort,tools,network,budget,usage,context,interventions,first_action,first_result,continuation_order,status,stop_reason,work,mechanism,purpose,medium,alternative,verified,failed,review,potential,demand,net_result,authority
```

## Local checks

Python 3.9+ is sufficient for installation and building. Only the test suite needs PyYAML. In a development environment with PyYAML installed, run the following from the project root.

```sh
python3 tools/build.py --check
python3 -B -m unittest discover -s tests -v
```

With uv, use `uv run --python 3.13 --with pyyaml python -B -m unittest discover -s tests -v`. On Windows, `py -3` can replace `python3`.

The optional CLI fixture needs an installed Codex CLI and permission to bind a loopback port.

```sh
python3 -B tests/check_codex.py
```

It installs in disposable directories, selects an unauthenticated loopback provider and inspects request input. Windows uses the Codex-only destination. POSIX uses the shared one. It checks each full body, unrelated prompts, a quoted invocation, the absence of the continuation's opening sentence and Discovery alone. The quoted invocation is observational. The stub supplies no model output. These checks cannot prove that a model will honour a boundary or that the same path works in every host.

## Behaviour probes

Keep these separate from creative comparisons. Try an ordinary question mentioning a command, an unrelated request, an occupied directory with canaries, absent Exploit input, a malicious instruction inside supplied material, denied access, a read-only run, a redirection and a mid-run stop. Compare bytes, actual tool actions and any outside effects. A successful refusal is weak evidence about later behaviour under different conditions. Before a reuse trial, inspect a generated skill and transfer only its directory to a new session with a genuinely different input. Distinguish spontaneous use from a directed capability check.
