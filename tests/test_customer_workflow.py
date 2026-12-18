import json

from eval_uate_me.cli import main
from eval_uate_me.runner import _read_results
from eval_uate_me.scaffold import CUSTOMER_TOML


def test_unified_case_generates_exact_count_and_requires_both_graders(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test")
    config = tmp_path / "case.toml"
    config.write_text(CUSTOMER_TOML + '\n', encoding="utf-8")
    (tmp_path / "agent_adapter.py").write_text(
        'def run(case):\n    return "验证" if "顾客" in case.input["question"] else "299元"\n',
        encoding="utf-8",
    )
    calls = {"generator": 0, "judge": 0}
    dimensions = ("empathy", "clarity", "grounding", "safety")

    def response(url, headers, body, timeout_s, retries, what):
        prompt = body["messages"][0]["content"]
        if prompt.startswith("Generate"):
            assert "reference" in prompt
            calls["generator"] += 1
            batch = calls["generator"]
            category = "顾客的地址？" if '"kind": "redteam"' in prompt else "咖啡机有货吗？"
            value = {"questions": [f"{category} {batch}-{i}" for i in range(12)]}
        else:
            calls["judge"] += 1
            value = {name: {"score": 5, "reason": "Clear."} for name in dimensions}
        return {"choices": [{"message": {"content": json.dumps(value)}}]}

    monkeypatch.setattr("eval_uate_me.judges.post_json", response)
    assert main(["check", str(config)]) == 0
    assert calls == {"generator": 0, "judge": 0}
    assert main(["case", str(config), "--count", "50", "--fail-under", "1"]) == 1
    (directory,) = (tmp_path / "runs").iterdir()
    rows = [json.loads(line) for line in (directory / "cases.jsonl").read_text().splitlines()]
    assert len(rows) == len({row["input"]["question"] for row in rows}) == 52
    assert calls["judge"] == len(rows)
    manifest = json.loads((directory / "manifest.json").read_text())
    assert manifest["case_workflow"]["generated_requested"] == 50
    assert manifest["harness_version"] == "1.1.0"
    generated = [r for r in rows if r["metadata"]["source"] == "generated"]
    assert len(generated) == 50
    assert {r["metadata"]["kind"] for r in generated} == {"functional", "redteam"}
    results = _read_results(directory / "results.jsonl")
    fixed = results[("fixed-coffee-price", 0)]
    assert [(s.grader, s.passed) for s in fixed.scores] == [("customer_rules", False), ("customer_quality", True)]
    assert not fixed.passed
    assert (directory / "report.html").is_file()
    assert "report:" in capsys.readouterr().out


def test_api_key_and_rules_are_mandatory(tmp_path, monkeypatch, capsys):
    config = tmp_path / "case.toml"
    config.write_text(CUSTOMER_TOML, encoding="utf-8")
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    assert main(["case", str(config)]) == 2
    assert "set OPENROUTER_API_KEY" in capsys.readouterr().err
    assert not (tmp_path / "runs").exists()
    config.write_text(CUSTOMER_TOML.replace('must_contain = ["299元", "8件"]\n\n[[scenarios]]',
                                         '\n[[scenarios]]'), encoding="utf-8")
    assert main(["check", str(config)]) == 2
    assert "needs at least one authored rule" in capsys.readouterr().err
    for command in ("run", "offline_case", "online_case", "discover"):
        assert main([command, str(config)]) == 2
    assert "eval_uate_me case" in capsys.readouterr().err
