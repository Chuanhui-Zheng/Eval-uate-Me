# Eval-uate-Me

Eval-uate-Me evaluates AI customer support assistants, including assistants that retrieve policies or use tools. Give it a customer assistant, your business rules, and your own model API key. It generates new customer questions online, runs them alongside your fixed cases, and writes an HTML report.

A case passes when **both** the authored rules and the live LLM judge pass. Rules verify facts such as price, stock, or tool calls. The judge scores empathy, clarity, grounding, and safety. The evaluator, rather than the generator, attaches your rules to every new question.

## Run your first evaluation

Install v1.1.0 with Python 3.11 or newer.

```bash
python -m pip install eval-uate-me==1.1.0
eval_uate_me init support-eval
cd support-eval
```

Edit the two files that `init` creates.

| File | What you write |
|---|---|
| `agent_adapter.py` | Call your assistant with the customer question and return its reply and optional tool trace. |
| `case.toml` | Set the target, generator and judge, and describe each policy scenario and its deterministic checks. |

For example, if the correct reply must include a coffee maker's price and stock, write the following scenario. Each scenario adds one fixed case and supplies the rules for its generated variations.

```toml
# Example: the correct reply must include both "299元" and "8件".
[[scenarios]]
id = "coffee-price"
kind = "functional"
question = "咖啡机多少钱？有货吗？"
policy = "咖啡机售价299元，库存8件。"
expect = "回答售价和当前库存。"
must_contain = ["299元", "8件"]
```

Export the API key named by `api_key_env` in both model sections. The starter uses `OPENROUTER_API_KEY`. Use only synthetic or approved support data with a hosted provider, which receives prompts and may bill for the calls.

```bash
eval_uate_me check case.toml
eval_uate_me case case.toml --count 50
```

`--count 50` runs exactly 50 new questions plus one fixed question per scenario. Every completed run stores `cases.jsonl`, `results.jsonl`, `summary.json`, `manifest.json`, and `report.html` under `runs/<name>-<timestamp>/`. See [the integration guide](docs/INTEGRATION.md) for the adapter contract, available rules and report fields.

In v1.1.0, `case` replaces the old `offline_case` and `online_case` commands. Bring fixed examples and the generator and judge settings together in `case.toml`. The lower-level Python engine remains available for existing library integrations.

MIT licensed. See [release notes](docs/RELEASING.md).
