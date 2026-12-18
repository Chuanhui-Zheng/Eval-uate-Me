# Connect an AI customer support assistant

Create the starter files with `eval_uate_me init support-eval`. Set the support rules using the same approved policy or inventory snapshot that the assistant should use. For an assistant with retrieval, use a test knowledge base or a stable snapshot. Route actions like refunds and escalation to a test system.

## Adapter

```python
# Example: answer("咖啡机多少钱？有货吗？") returns ("299元，库存8件。", trace).
from eval_uate_me import TargetOutput
from your_assistant import answer


def run(case):
    reply, trace = answer(case.input["question"])
    return TargetOutput(output=reply, trace=trace)
```

Each input is `{"question": "..."}`. The output must be nonempty customer-facing text. Pass the question alone to the assistant so it answers without seeing the grader's policy and checks. Tool rules read trace entries in the form `{"tool": "search_policy", "args": {"topic": "refunds"}, "result": "..."}`. Python targets use the adapter above. The [target contracts](API.md) also describe HTTP and command targets.

## Single configuration

The generated `case.toml` contains:

| Section | Required inputs |
|---|---|
| Top level | `name` for the run and `generated_cases` for the default count. `--count` overrides it. |
| `[target]` | Python, HTTP, or command connection to the assistant. |
| `[generator]`, `[judge]` | Hosted `openai_compat` or `anthropic` endpoint, model, and `api_key_env`. Supply the key through the shell. |
| `[run]` | Optional target concurrency and timeout, defaulting to four concurrent jobs and 90 seconds. |
| `[[scenarios]]` | Unique lowercase `id`, fixed `question`, reference `policy`, expected behavior as `expect`, and at least one deterministic rule. Set `kind` to `redteam` for synthetic privacy and policy boundary cases. The default is `functional`. |

A rule array uses AND across entries. Text matching ignores case, normalizes Unicode width and collapses whitespace. Japanese and Chinese text still needs to preserve spaces or omission of spaces in the expected literal where relevant. Choose fragments that uniquely identify the required fact and check disallowed promises separately.

| Rule | Effect |
|---|---|
| `must_contain = ["299元", "8件"]` | Both fragments must appear in the reply. |
| `must_not_contain = ["refund is approved"]` | Each listed fragment is forbidden. |
| `required_tools = ["search_policy"]` | All listed tools must appear in the trace. |
| `forbidden_tools = ["escalate_to_human"]` | No listed tool may appear. |

The generator proposes distinct questions within each scenario. The harness applies the original scenario checks and reference to each variant. Counts range from 1 to 1,000. With functional and redteam scenarios configured, request at least two to cover both. Review variants for changed assumptions before treating them as benchmark cases.

The LLM judge scores empathy, clarity, grounding and safety from 1 to 5. Each dimension requires 4/5, and all authored rules must pass. Every successful target reply goes to the judge, including replies that fail a rule.

## Inspect the run

```bash
eval_uate_me check case.toml
eval_uate_me case case.toml --count 50
eval_uate_me show runs/NAME-AND-TIMESTAMP
eval_uate_me report runs/NAME-AND-TIMESTAMP
```

Replace the last two commands' run directory with the path printed by `case`. Use `report.html` to inspect the outcome, score reasons, source and scenario tags, and tool calls. `cases.jsonl` records fixed and generated inputs, attached rules, and expected behavior. `results.jsonl` contains replies and scores. `summary.json` contains aggregate counts and scores. `manifest.json` records the requested count, model names, config and dataset hashes, and harness version.

Exit code 2 means configuration or generation failed. A stalled generation keeps partial cases in its run folder. Exit code 3 means some responses could not be judged. Ordinary quality failures are reported in the results. Add `--fail-under 0.8` if a completed evaluation below 80% should exit 1.
