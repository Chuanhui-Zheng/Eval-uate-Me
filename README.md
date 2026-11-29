<p align="center">
  <img src="assets/readme-banner.svg" alt="eval_uate_me — Agent Evaluation Harness" width="100%">
</p>

**A lightweight evaluation harness that lets Agent developers test behavior, inspect tool traces, and catch regressions without building an evaluation system from scratch.**

`eval_uate_me` is a small, plugin-based Python framework for running an agent against a dataset, scoring its behavior with deterministic rules or an LLM judge, and reviewing the results case by case. It helps teams answer three questions: did the agent behave correctly, what evidence supports the score, and would the evaluation catch a regression?

```text
cases.jsonl → Runner → Target agent → Graders → Results, traces, reports, and regression gates
```

## What it provides

- **Repeatable evaluations:** run the same dataset and configuration across agent versions.
- **Flexible targets:** evaluate a Python function, HTTP service, command, or custom plugin.
- **Mixed grading:** use exact rules for schemas, labels, and tool behavior; use an LLM judge for open-ended quality.
- **Inspectable evidence:** keep per-case outputs, grader reasons, errors, costs, latency, and traces.
- **Regression checks:** compare runs with a baseline and block meaningful drops in CI.
- **Evaluation quality checks:** use mutation-based meta-evaluation to find cases where a weak grader accepts broken outputs.
- **AI-assisted discovery:** v1.0.9 source can generate capability and red-team candidate suites with separate reports and a remediation prompt.

## Add evaluation to an existing Agent

Connect an Agent as a Python function, HTTP endpoint, command, or plugin. Return the final answer and, when available, tool calls
in `TargetOutput.trace`. Then define cases and graders, or use `online_case` to generate candidate capability and red-team cases.

```bash
eval_uate_me check eval.toml
eval_uate_me offline_case eval.toml
eval_uate_me report "runs/NAME-AND-TIMESTAMP"
```

Start with the [Agent integration guide](docs/INTEGRATION.md) for a copyable adapter, trace format, and the AI-discovery workflow.
Replace `NAME-AND-TIMESTAMP` with the run directory printed by `offline_case`. AI-generated cases are candidates to review; they are not trusted benchmark labels by default.

The core package has no runtime dependencies and supports Python 3.11+. Agent and model provider dependencies are installed separately for each target.

## What the project does

The harness evaluates AI agents against repeatable datasets and configurable target adapters. Deterministic graders check
verifiable contracts such as schemas, labels, and tool behavior; an LLM judge scores open-ended qualities such as helpfulness
and tone. Each run records case-level outputs, grader explanations, errors, costs, latency, and available traces. Baseline
comparison and CI gates help detect regressions, while mutation-based meta-evaluation reveals grader blind spots.

The current working branch also supports AI-assisted evaluation discovery. Given an agent description and optional tools,
schemas, system prompt, existing cases, and traces, it generates capability and red-team candidate suites, reports them
separately, and drafts an advisory remediation prompt from observed red-team failures. Generated cases require review before
being treated as trusted benchmark labels.

The repository keeps the original customer-support Agent source under `examples/customer_triage_eval/`. It is a separate upstream project, not an evaluation fixture shipped by this harness.

## Documentation

| File | Contents |
|---|---|
| [docs/TUTORIAL.md](docs/TUTORIAL.md) | Step-by-step guide to installing, running, grading, and gating an evaluation |
| [docs/REFERENCE.md](docs/REFERENCE.md) | Commands, options, configuration keys, reports, and AI-assisted discovery |
| [docs/API.md](docs/API.md) | Python API for writing targets, graders, and judge backends |
| [docs/DESIGN.md](docs/DESIGN.md) | Architecture, design trade-offs, and known limitations |
| [docs/RELEASING.md](docs/RELEASING.md) | Release history and instructions for preparing a release |
| [docs/ci/eval-on-pull-request.yml](docs/ci/eval-on-pull-request.yml) | Optional GitHub Actions template for reporting evaluation regressions on pull requests |

The source repository is at **v1.0.10**. `online_case` requires v1.0.9 or newer. Check the [PyPI release history](https://pypi.org/project/eval-uate-me/#history) for the currently published version; use `pip install eval-uate-me` to install it. The core package has no runtime dependencies and supports Python 3.11+. Licensed under the [MIT License](LICENSE).
