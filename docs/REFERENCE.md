# Eval-uate-Me reference

See [the integration guide](INTEGRATION.md) for the v1.1 customer evaluation configuration, model keys, grading and output formats.

| Command | Use |
|---|---|
| `eval_uate_me init DIRECTORY` | Create a commented `case.toml` and Python adapter. |
| `eval_uate_me check [case.toml]` | Validate the config, key presence and adapter without a model call. |
| `eval_uate_me case [case.toml] [--count N] [--fail-under RATE]` | Generate cases live, run the assistant, apply the rules and judge, and write the report. |
| `eval_uate_me show RUN_DIR` | Print run metadata and the summary. |
| `eval_uate_me report RUN_DIR` | Regenerate the HTML report. |
| `eval_uate_me --version` | Print the installed version. |

The public CLI uses one configuration and one run directory per evaluation. For inherited low-level SDK usage, see [the Python API](API.md).
