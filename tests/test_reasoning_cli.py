from __future__ import annotations
import json
from pathlib import Path
import subprocess
import sys

from altbench.reasoning.verification import fixture_setup

ROOT = Path(__file__).resolve().parents[1]


def cli(*arguments, expected=0):
    result = subprocess.run([sys.executable, '-m', 'altbench.cli', 'reasoning', *map(str, arguments), '--json'], cwd=ROOT, text=True, capture_output=True)
    assert result.returncode == expected, (result.stdout, result.stderr)
    assert len(result.stdout.splitlines()) == 1
    value = json.loads(result.stdout)
    assert value['exit_code'] == expected
    return value


def test_fresh_shell_cli_import_plan_solve_feedback_and_inspect(tmp_path):
    store, scope, plan = fixture_setup(ROOT, tmp_path)
    common = ['--config', tmp_path / 'config.toml', '--store', store.root]
    doctor = cli('doctor', '--offline', *common)
    assert doctor['model_calls'] == 0 and doctor['adapter']['live_probe'] == 'not_probed'
    cli('authority', 'validate', '--version', 'fiction-v1', *common)
    cli('corpus', 'validate', '--corpus', 'fixture-corpus', *common)
    planned = cli('plan', '--protocol', tmp_path / 'plans', *common)
    assert planned['defects'] == [] and planned['call_estimate']['scheduled_upper_bound'] > 0
    frozen = cli('freeze', '--plan', planned['plan'], *common)
    baseline = cli('baseline', '--plan', frozen['plan'], '--execute', *common)
    assert baseline['status'] == 'complete'
    inspection = cli('inspect', '--run', baseline['id'], *common)
    assert inspection['counts']['complete'] == 24
    cli('skill', 'activate', '--version', 'v1', '--learner', 'luna-medium', *common)
    case = json.loads((tmp_path / 'corpus-fixture-private.json').read_text())['cases'][0]
    request = tmp_path / 'request.json'
    request.write_text(json.dumps({'case': case, 'learner': 'luna-medium', 'version': plan['seed_skills']['luna-medium']}))
    solved = cli('solve', '--request', request, '--execute', *common)
    assert solved['status'] == 'complete' and solved['answer'].startswith('FIXTURE')
    evaluated = cli('evaluate', '--run', solved['id'], '--execute', *common)
    assert evaluated['judgment']['rubric_only']
    resumed = cli('resume', '--run', solved['id'], '--execute', *common)
    assert resumed['status'] == 'already_complete'
    missing = cli('solve', '--request', request, *common, expected=2)
    assert '--execute' in missing['error']
    cli('skill', 'list', *common)
    cli('wiki', 'check', '--learner', 'luna-medium', *common)
    feedback = tmp_path / 'feedback.json'
    feedback.write_text(json.dumps({'answer_id': solved['answer_id'], 'type': 'format_edit', 'correction': 'Use short sentences.',
        'author': 'fixture', 'review_status': 'unreviewed', 'permission_scope': 'workspace only', 'matter_id': case['matter_id']}))
    recorded = cli('feedback', 'record', '--run', solved['id'], '--input', feedback, *common)
    reviewed = cli('feedback', 'review', '--event', recorded['id'], '--decision', 'eligible', *common)
    assert reviewed['derived_role'] == 'format_regression'
    exported = cli('bundle', 'export', '--profile', 'runtime', '--output', tmp_path / 'cli-bundle', *common)
    imported = cli('bundle', 'import', '--manifest', exported['manifest'], '--workspace', 'new-workspace', *common)
    assert imported['activated'] is False


def test_headless_dispatch_never_enters_launcher(monkeypatch, capsys):
    import altbench.cli as launcher
    from altbench.reasoning import cli as reasoning
    monkeypatch.setattr(launcher, '_wait_for_port', lambda *a, **k: (_ for _ in ()).throw(AssertionError('server start')))
    monkeypatch.setattr(launcher.webbrowser, 'open', lambda *a: (_ for _ in ()).throw(AssertionError('browser start')))
    called = []
    monkeypatch.setattr(reasoning, 'main', lambda args: called.append(args) or 0)
    assert launcher.main(['reasoning', 'doctor', '--offline']) == 0
    assert called == [['doctor', '--offline']]
    # Original bare launcher still checks its ordinary local ports.
    monkeypatch.setattr(launcher, '_port_is_open', lambda *a: True)
    assert launcher.main(['--no-browser']) == 1
    assert 'already in use' in capsys.readouterr().err
