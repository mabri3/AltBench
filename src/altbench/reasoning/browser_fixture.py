"""Manual builder smoke-test host. Routine reasoning CLI tests never start it."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import shutil

from altbench.api import create_app
from altbench.contracts import ModelCallResult, SourceRecord
from altbench.judge import BlindedJudge, DIMENSION_WEIGHTS
from legal_reasoning.fixtures import FIXTURE_TEXT
from legal_reasoning.storage import digest


def fixture_app(root: Path, fixture_root: Path, captured=None):
    fixture_root.mkdir(parents=True, exist_ok=True)
    shutil.copytree(root / 'prompts', fixture_root / 'prompts', dirs_exist_ok=True)
    shutil.copytree(root / 'workflows/fcra-credit-notices', fixture_root / 'workflows/fcra-credit-notices', dirs_exist_ok=True)
    (fixture_root / 'config').mkdir(exist_ok=True)
    (fixture_root / 'config/harness.toml').write_text('stages = ["builtin:analyze", "builtin:research", "builtin:answer"]\n[memory]\nstrategy = "full_context"\n[research]\ntransports = []\n')
    config = (root / 'config/reasoning-fcra.toml').read_text().replace('enabled = false', 'enabled = true', 1)
    (fixture_root / 'config/reasoning-fcra.toml').write_text(config)
    captured = captured if captured is not None else []
    class FixtureModel:
        def __init__(self, choice): self.choice = choice
        def call(self, messages, schema=None):
            captured.append([dict(m) for m in messages])
            value = {'answer': 'FIXTURE RESPONSE. Check the supplied facts and source. This is not legal advice or a model-quality result.',
                     'notes': [], 'search_queries': [], 'memory_operations': [], 'fetch_result_ids': []}
            return ModelCallResult(json.dumps(value), {'latency_ms': 0}, ('Fixture provider; no external calls.',))
    class Loader:
        def load(self, source):
            return SourceRecord(id='fixture-source', kind=source.kind, name='FICTIONAL source, not law', origin=source.value,
                                final_url='https://example.invalid/fixture', text=FIXTURE_TEXT, sha256=digest(FIXTURE_TEXT), loaded_at='2026-09-12T00:00:00Z')
    def judge():
        def run(prompt, directory):
            return {'candidates': {label: {'dimensions': {n: {'score': 80, 'rationale': 'Fixture score only.'} for n in DIMENSION_WEIGHTS},
                'weighted_aggregate': 80, 'material_findings': ['Invented software fixture, not legal review.']} for label in ('candidate_a', 'candidate_b')},
                'comparison': 'Fixture comparison only.'}, {'fixture': True}
        return BlindedJudge(runner=run)
    return create_app(root=fixture_root, trace_root=fixture_root / 'runs', model_factory_builder=lambda choice: lambda: FixtureModel(choice),
        source_loader_factory=Loader, judge_factory=judge, fixture_mode=True,
        providers_factory=lambda: [{'name': 'chatgpt', 'models': ['gpt-5.6-luna', 'gpt-5.6-sol'], 'efforts': ['medium']}])


def main():
    parser = argparse.ArgumentParser(description='Explicit manual fixture browser host')
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--port', type=int, default=8876)
    args = parser.parse_args()
    import uvicorn
    from fastapi.staticfiles import StaticFiles
    root = Path(__file__).resolve().parents[3]
    app = fixture_app(root, args.root)
    app.mount('/', StaticFiles(directory=root / 'web/dist', html=True), name='fixture-web')
    uvicorn.run(app, host='127.0.0.1', port=args.port)

if __name__ == '__main__':
    main()
