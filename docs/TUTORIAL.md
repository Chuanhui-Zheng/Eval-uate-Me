# Run a customer support evaluation

Install Eval-uate-Me 1.1.0 in Python 3.11 or newer and export the API key for your model provider. The starter specifies `OPENROUTER_API_KEY`.

```bash tutorial
eval_uate_me init support-eval
cd support-eval
eval_uate_me check case.toml # expect: rules and live LLM judge required
```

The check loads the adapter and verifies configuration and key presence. Open `agent_adapter.py` and replace its example with a call to your support assistant. In `case.toml`, describe your approved policies, real business rules, and expected behavior. See the [integration guide](INTEGRATION.md) for a complete adapter example.

```bash
eval_uate_me case case.toml --count 50
```

This calls your generator for 50 new questions and runs them together with the fixed questions. Open the HTML report path printed at the end. Use the generated case list to verify the AI preserved the original policy boundaries, then examine any cases where the rules or judge failed.
