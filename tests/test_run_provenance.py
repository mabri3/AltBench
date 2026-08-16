from __future__ import annotations

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from altbench.api import create_app
from altbench.contracts import ModelCallResult, ModelChoice


class AnswerModel:
    def __init__(self, choice: ModelChoice):
        self.choice = choice

    def call(self, messages, schema=None):
        del messages, schema
        return ModelCallResult(json.dumps({
            "answer": "Fixture answer.",
            "notes": [],
            "search_queries": [],
            "memory_operations": [],
            "fetch_result_ids": [],
        }), {"latency_ms": 1})


class WorkspaceModel(AnswerModel):
    def call(self, messages, schema=None):
        if schema and "pin_operations" in schema.get("properties", {}):
            return ModelCallResult(json.dumps({"draft": "workspace", "finish": True,
                "memory_operations": [], "search_queries": [], "fetch_result_ids": [],
                "pin_operations": []}), {"latency_ms": 1})
        if schema and set(schema.get("properties", {})) == {"draft", "finish"}:
            return ModelCallResult(json.dumps({"draft": "workspace", "finish": True}), {"latency_ms": 1})
        return super().call(messages, schema)


def _project(root: Path, harness: str) -> None:
    (root / "prompts").mkdir(parents=True)
    (root / "config").mkdir()
    for name in ("core", "analyze", "research", "judge"):
        (root / "prompts" / f"{name}.md").write_text(name, encoding="utf-8")
    (root / "config" / "harness.toml").write_text(harness, encoding="utf-8")


def _harness(
    strategy: str, *, selection: str = "first_fetchable", carry_stage_notes: bool = True
) -> str:
    return (
        'stages = ["answer"]\n'
        f'carry_stage_notes = {str(carry_stage_notes).lower()}\n'
        f'[memory]\nstrategy = "{strategy}"\n'
        '[research]\ntransports = []\n'
        f'selection = "{selection}"\n'
    )


def test_run_snapshot_keeps_setup_condition_after_editor_changes(tmp_path: Path) -> None:
    initial_harness = _harness("full_context")
    _project(tmp_path, initial_harness)

    def model_builder(choice: ModelChoice):
        return lambda: AnswerModel(choice)

    app = create_app(
        root=tmp_path,
        trace_root=tmp_path / "runs",
        model_factory_builder=model_builder,
        providers_factory=lambda: [],
    )
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        response = client.post("/api/runs", json={
            "question": "What is required?",
            "sources": [],
            "model": {"provider": "fixture", "model": "small", "effort": "low"},
            "prompts": prompts,
        })
        assert response.status_code == 200
        run_id = response.json()["run_id"]

        expected = {
            "provider": "fixture",
            "model": "small",
            "effort": "low",
            "memory_strategy": "full_context",
            "memory_policy": "full source text",
            "research_transports": [],
            "research_selection": "first_fetchable",
            "carry_stage_notes": True,
            "stages": ["answer"],
        }
        assert response.json()["condition"] == expected

        changed = dict(prompts)
        changed["harness"] = _harness("lexical_tools", carry_stage_notes=False)
        assert client.post("/api/prompts", json=changed).status_code == 200

        assert client.get(f"/api/runs/{run_id}").json()["condition"] == expected

        snapshot = json.loads((tmp_path / "runs" / run_id / "starting-snapshot.json").read_text())
        assert snapshot["stage_notes"] == {"carry": True}
        assert set(snapshot["app_revision"]) == {"git_commit", "worktree_dirty"}
        assert snapshot["app_revision"] == {"git_commit": None, "worktree_dirty": None}


def test_carry_stage_notes_requires_a_boolean() -> None:
    from altbench.harness import parse_harness_toml

    with pytest.raises(ValueError, match="must be true or false"):
        parse_harness_toml('carry_stage_notes = "true"\n')


def test_workspace_condition_and_snapshot_freeze_effective_settings(tmp_path: Path) -> None:
    workspace_harness = '''
stages = ["builtin:workspace"]
[workspace]
max_iterations = 2
max_pins = 3
max_pin_chars = 400
max_pin_slice_chars = 100
review_on_finish = false
[memory]
strategy = "lexical_tools"
retrievers = ["builtin:lexical"]
assembler = "builtin:bounded"
[research]
transports = []
'''
    _project(tmp_path, workspace_harness)
    app = create_app(root=tmp_path, trace_root=tmp_path / "runs",
        model_factory_builder=lambda choice: lambda: WorkspaceModel(choice), providers_factory=lambda: [])
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        created = client.post("/api/runs", json={"question": "Q", "sources": [],
            "model": {"provider": "fixture", "model": "small", "effort": "low"}, "prompts": prompts})
        assert created.status_code == 200
        run_id = created.json()["run_id"]
        expected = {"max_iterations": 2, "min_iterations": 1, "max_pins": 3,
                    "max_pin_chars": 400, "max_pin_slice_chars": 100,
                    "review_on_finish": False, "first_pass_instruction": "",
                    "second_pass_instruction": ""}
        assert created.json()["condition"]["workspace"] == expected
        changed = dict(prompts); changed["harness"] = _harness("full_context")
        assert client.post("/api/prompts", json=changed).status_code == 200
        for _ in range(50):
            snapshot = client.get(f"/api/runs/{run_id}").json()
            if not snapshot["action_running"]:
                break
        assert snapshot["condition"]["workspace"] == expected
        frozen = json.loads((tmp_path / "runs" / run_id / "starting-snapshot.json").read_text())
        assert frozen["workspace"] == expected
        assert "workspace" not in _frozen_non_workspace_condition(tmp_path)


def _frozen_non_workspace_condition(root: Path) -> dict:
    app = create_app(root=root, trace_root=root / "other-runs",
        model_factory_builder=lambda choice: lambda: AnswerModel(choice), providers_factory=lambda: [])
    with TestClient(app) as client:
        prompts = client.get("/api/bootstrap").json()["prompts"]
        response = client.post("/api/runs", json={"question": "Q", "sources": [],
            "model": {"provider": "fixture", "model": "small", "effort": "low"}, "prompts": prompts})
        return response.json()["condition"]
