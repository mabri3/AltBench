from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from legal_reasoning.authority import PinnedAuthority, import_authority
from legal_reasoning.bundles import export_bundle, import_bundle
from legal_reasoning.contracts import IncompleteError, Model, PublicCase, Request, Response, Scope, SetupError, Skill
from legal_reasoning.corpus import import_corpus, item_review_hash, key_review_hash
from legal_reasoning.evaluation import WEIGHTS, gate, validate_judgment, family_mean
from legal_reasoning.evolution import final_test, run_baseline, run_evolution
from legal_reasoning.fixtures import FixtureRunner, authority_manifest, corpus_manifest
from legal_reasoning.generation import generate_corpus, generation_plan
from legal_reasoning.operations import resume_run
from legal_reasoning.planning import LEARNERS, build_plan, freeze
from legal_reasoning.runs import RecordedRunner, create_run, inspect_run
from legal_reasoning.runtime import learner_request, solve
from legal_reasoning.skills import get_skill, apply_proposal
from legal_reasoning.storage import Store, digest, encode
from altbench.reasoning.adapters import IsolatedModelRunner, provider_audit
from altbench.reasoning.verification import fixture_setup, workflow_proof

ROOT = Path(__file__).resolve().parents[1]


def test_offline_full_lifecycle_and_separation(tmp_path, monkeypatch):
    monkeypatch.setattr('socket.socket.connect', lambda *a, **k: pytest.fail('external connection'))
    monkeypatch.setattr('webbrowser.open', lambda *a, **k: pytest.fail('browser opened'))
    monkeypatch.setattr('altbench.cli._wait_for_port', lambda *a, **k: pytest.fail('server started'))
    result = workflow_proof(ROOT, tmp_path)
    assert result['status'] == 'passed' and result['external_calls'] == 0
    assert len(result['checks']) >= 12


def test_authority_dates_coverage_and_private_case_contract(tmp_path):
    scope = Scope(workspace_id='w', workflow_id='fcra-credit-notices')
    store = Store(tmp_path)
    manifest = authority_manifest(scope)
    malformed = copy.deepcopy(manifest)
    malformed['authorities'][0]['effective_from'] = '2026-13-01'
    with pytest.raises(ValueError): import_authority(store, scope, malformed)
    malformed = copy.deepcopy(manifest)
    malformed['authorities'][0]['date_evidence'] = 'unknown'
    with pytest.raises(SetupError, match='effective dates'): import_authority(store, scope, malformed)
    import_authority(store, scope, manifest)
    corpus = corpus_manifest(scope)
    leaked = copy.deepcopy(corpus['cases'][0]); leaked['expected_answer'] = 'PRIVATE'
    with pytest.raises(ValidationError): PublicCase.model_validate(leaked)
    malformed = copy.deepcopy(corpus)
    item = malformed['keys'][0]['items'][0]
    item['sources'][0]['quote'] = 'not in the law'
    item['review']['reviewed_hash'] = item_review_hash(item)
    malformed['keys'][0]['review']['reviewed_hash'] = key_review_hash(malformed['keys'][0])
    with pytest.raises(SetupError, match='inexact'): import_corpus(store, scope, malformed)
    malformed = copy.deepcopy(corpus)
    malformed['keys'][0]['items'][0]['review']['status'] = 'unresolved'
    malformed['keys'][0]['review']['reviewed_hash'] = key_review_hash(malformed['keys'][0])
    with pytest.raises(SetupError, match='semantic support'): import_corpus(store, scope, malformed)
    malformed = copy.deepcopy(corpus)
    malformed['keys'][0]['family_id'] = malformed['keys'][4]['family_id']
    malformed['keys'][0]['review']['reviewed_hash'] = key_review_hash(malformed['keys'][0])
    with pytest.raises(SetupError, match='leakage'): import_corpus(store, scope, malformed)
    malformed = copy.deepcopy(corpus)
    malformed['keys'][0]['items'][0]['required_components'].append('definition')
    malformed['keys'][0]['items'][0]['review']['reviewed_hash'] = item_review_hash(malformed['keys'][0]['items'][0])
    malformed['keys'][0]['review']['reviewed_hash'] = key_review_hash(malformed['keys'][0])
    with pytest.raises(SetupError, match='coverage'): import_corpus(store, scope, malformed)
    assert import_corpus(store, scope, corpus)['evaluator_ready'] is False


def test_scope_immutability_and_runtime_boundaries(tmp_path):
    store, scope, plan = fixture_setup(ROOT, tmp_path)
    store.put(scope, 'notes', 'n1', {'value': 1})
    store.put(scope, 'notes', 'n1', {'value': 1})
    with pytest.raises(SetupError, match='immutable'): store.put(scope, 'notes', 'n1', {'value': 2})
    with pytest.raises(ValueError): store.path(scope, '../private')
    escape = store.path(scope, 'escape'); escape.symlink_to(tmp_path.parent, target_is_directory=True)
    with pytest.raises(SetupError, match='symlink'): store.path(scope, 'escape', 'x')
    other = Scope(workspace_id=scope.workspace_id, workflow_id='invented-other')
    with pytest.raises(FileNotFoundError): store.get(other, 'cases', 'family-0-c0')
    case = PublicCase.model_validate(store.get(scope, 'cases', 'family-0-c0'))
    sources = PinnedAuthority(store).read(scope, case.source_versions)
    skill = get_skill(store, scope, plan['seed_skills']['luna-medium'])
    with pytest.raises(SetupError, match='cross-learner'): get_skill(store, scope, skill.id, 'sol-medium')
    with pytest.raises(SetupError, match='exceeds'): learner_request(case, sources, skill, 'luna-medium', LEARNERS['luna-medium'], 'core', 'call', 100, 1)
    req = learner_request(case, sources, skill, 'luna-medium', LEARNERS['luna-medium'], 'core', 'call', 1000, 200000)
    with pytest.raises(ValidationError): Request.model_validate({**req.model_dump(), 'tools': ['shell']})
    class BrokenWrapper:
        mode = 'fixture'
        def run(self, request): return Response(text='Useful unwrapped fixture prose {', attempts=[{'id': 'one'}], fixture=True)
    result = solve(BrokenWrapper(), req)
    assert result['available'] and result['raw_text'] == result['answer']
    assert result['metrics']['cost_usd'] is None
    assert 'PRIVATE_' not in encode(req).decode()
    with pytest.raises(SetupError, match='cross-workflow'):
        learner_request(case.model_copy(update={'workflow_id': 'invented-other'}), sources, skill, 'luna-medium', LEARNERS['luna-medium'], 'core', 'call', 1000, 200000)


def profile(score, harm='none', uncertainty=''):
    return {'scale': '0-100', 'dimensions': {n: {'score': score, 'rationale': 'Evidence'} for n in WEIGHTS},
            'items': {'i': {'state': 'present', 'source_support': True, 'material_harm': harm, 'answer_quote': 'text', 'support_explanation': 'supported'}},
            'outcome': 'same', 'outcome_supported': True, 'uncertainty': uncertainty, 'aggregate': score}


def test_gate_mean_never_hides_harm_or_uncertainty():
    rows = [{'case_id': c, 'family_id': c, 'repeat': rep, 'valid': True, 'fixture': True, 'slices': ['protected'],
             'pair_id': None, 'incumbent': profile(80), 'candidate': profile(90)} for c in ('a', 'b') for rep in range(3)]
    assert gate(rows, repeats=3, expected_cases={'a', 'b'})['disposition'] == 'accepted_experimental'
    harm = copy.deepcopy(rows); harm[0]['candidate']['items']['i']['material_harm'] = 'confirmed'
    result = gate(harm, repeats=3, expected_cases={'a', 'b'})
    assert result['disposition'] == 'rejected' and result['observed_leader'] == 'candidate'
    unsure = copy.deepcopy(rows); unsure[0]['candidate']['uncertainty'] = 'unresolved finding'
    assert gate(unsure, repeats=3, expected_cases={'a', 'b'})['disposition'] == 'needs_review'
    assert gate(rows[:-1], repeats=3, expected_cases={'a', 'b'})['disposition'] == 'invalid_setup'
    assert family_mean([{'family_id':'a','v':100}]*10 + [{'family_id':'b','v':0}], lambda r: r['v']) == 50


@pytest.mark.parametrize('invalid', [float('nan'), float('inf'), 101, -1, True])
def test_invalid_score_is_never_rescaled_or_clamped(invalid):
    p = profile(80); p.pop('aggregate'); p['items'] = {}; p['dimensions']['legal_accuracy']['score'] = invalid
    with pytest.raises(SetupError, match='score'):
        validate_judgment({'candidates': {'candidate_a': p}, 'comparison': ''}, {'candidate_a': 'text'}, None)


def test_uncertain_resume_and_completed_response_tamper(tmp_path):
    store, scope, plan = fixture_setup(ROOT, tmp_path)
    with pytest.raises(IncompleteError): run_baseline(store, scope, plan, FixtureRunner(fail_at=1, uncertain=True))
    run = store.list(scope, 'runs')[-1]
    recovery = FixtureRunner()
    with pytest.raises(IncompleteError, match='uncertain'): resume_run(store, scope, run['id'], recovery)
    assert recovery.requests == []
    # Completed run re-inspection is call-free, and altered code/config cannot be resumed.
    altered = copy.deepcopy(plan); altered['config']['evolution']['validation_repeats'] = 4
    with pytest.raises(SetupError, match='drift'): run_baseline(store, scope, altered, FixtureRunner())
    schedule = plan['schedule'][:1]
    m = create_run(store, scope, kind='unit', plan=plan, schedule=schedule)
    runner = RecordedRunner(store, scope, m, FixtureRunner())
    case = PublicCase.model_validate(store.get(scope, 'cases', schedule[0]['case_id']))
    req = learner_request(case, PinnedAuthority(store).read(scope, case.source_versions), None, schedule[0]['lane'], LEARNERS[schedule[0]['lane']],
                          plan['prompts']['answer'], schedule[0]['id'], schedule[0]['output_chars'], plan['limits']['input_chars'])
    runner.run(req)
    path = store.path(scope, 'run-files', m['id']) / 'calls' / req.call_id / 'response-1.json'
    value = json.loads(path.read_bytes()); value['text'] = 'tampered'; path.write_bytes(encode(value))
    with pytest.raises(SetupError, match='hash'): runner.run(req)


def test_unlocked_final_and_bundle_traversal(tmp_path):
    store, scope, plan = fixture_setup(ROOT, tmp_path)
    with pytest.raises(FileNotFoundError): final_test(store, scope, plan, FixtureRunner())
    exported = export_bundle(store, scope, tmp_path / 'bundle')
    manifest_path = Path(exported['manifest']); manifest = json.loads(manifest_path.read_bytes())
    manifest['files']['../escape.json'] = 'bad'; manifest_path.write_bytes(encode(manifest))
    with pytest.raises(SetupError, match='forbidden'): import_bundle(Store(tmp_path / 'import'), manifest_path, 'imported')
    audit = provider_audit()
    assert audit['live_probe'] == 'not_probed' and audit['fallback'] == audit['repairs'] == 'disabled'
    with pytest.raises(SetupError, match='authorization'): IsolatedModelRunner({'live_calls_enabled': False})
    with pytest.raises(SetupError, match='not_probed'): IsolatedModelRunner({'live_calls_enabled': True, 'authorization_receipt': 'not-a-real-probe'})


def test_real_generation_handlers_use_three_isolated_fixture_roles(tmp_path):
    store, scope, plan = fixture_setup(ROOT, tmp_path)
    family_plan = {'schema_version': 1, 'id': 'generated-fixture', 'source_versions': ['fiction-v1'], 'scope_review_receipt': 'fixture',
        'families': [{'id': f'new-family-{i}', 'split': split, 'scenarios': ['positive', 'negative', 'exception', 'control'],
                      'decisive_factors': ['color', 'waiver'], 'slices': ['exception']} for i, split in enumerate(('train','validation','test'))]}
    generated_plan = generation_plan(store, scope, plan['config'], family_plan, plan['prompts'], provider_audit())
    runner = FixtureRunner()
    result = generate_corpus(store, scope, generated_plan, runner)
    assert result['status'] == 'complete' and len(runner.requests) == 9
    assert [r.role for r in runner.requests] == ['generator', 'challenger', 'verifier'] * 3
    assert result['corpus']['cases'] == 12 and not result['evaluator_ready']


def test_actual_adapter_uses_only_audited_primitive(monkeypatch):
    from playmaker.providers.chatgpt_codex import ChatGPTCodexProvider
    from playmaker.providers.base import ProviderResult
    from altbench.reasoning import adapters
    audit = provider_audit()
    receipt = {'fixture': False, 'adapter_hash': audit['adapter_hash'], 'status': 'passed', 'all_roles': True, 'tools_disabled': True,
               'single_attempt': True, 'model_effort_verified': True, 'scale_schema_verified': True}
    runner = IsolatedModelRunner({'live_calls_enabled': True, 'authorization_receipt': 'fixture-transport-test'}, receipt)
    calls = []
    def client(choice):
        provider = ChatGPTCodexProvider(choice.model, reasoning_effort=choice.effort)
        def forbidden(*a, **k): pytest.fail('fallback/structured wrapper was called')
        provider._exec_call = forbidden
        provider.structured = forbidden
        def first(prompt, schema, *, allow_repair):
            calls.append((choice, prompt, schema, allow_repair))
            return ProviderResult({'__altbench_raw_provider_text__': 'Raw useful {malformed'}, {'input_tokens': 1})
        provider._app_server_call = first
        from types import SimpleNamespace
        return SimpleNamespace(_provider=provider)
    monkeypatch.setattr(adapters, 'build_model_client', client)
    request = Request(call_id='one', role='learner', model=LEARNERS['luna-medium'], messages=[{'role':'user','content':'public facts'}], output_chars=1000)
    response = runner.run(request)
    assert response.text == 'Raw useful {malformed' and len(calls) == 1 and calls[0][3] is False
    assert calls[0][0].model == 'gpt-5.6-luna' and calls[0][0].effort == 'medium'
    assert response.metrics['cost_usd'] is None


def test_resume_cannot_reset_wall_limit_and_probe_requires_explicit_scope(tmp_path, monkeypatch):
    from legal_reasoning import runs
    from altbench.reasoning.probes import probe_schedule, run_probe
    store, scope, plan = fixture_setup(ROOT, tmp_path)
    plan = {**plan, 'limits': {**plan['limits'], 'wall_seconds': 1}}
    scheduled = plan['schedule'][0]
    manifest = create_run(store, scope, kind='limit-proof', plan=plan, schedule=[scheduled])
    monkeypatch.setattr(runs, 'now', lambda: '2099-01-01T00:00:00+00:00')
    runner = FixtureRunner()
    req = Request(call_id=scheduled['id'], role='learner', model=LEARNERS[scheduled['lane']],
                  messages=[{'role':'user','content':'fixture'}], output_chars=scheduled['output_chars'])
    for _ in range(2):
        with pytest.raises(IncompleteError, match='wall-clock'):
            RecordedRunner(store, scope, manifest, runner).run(req)
    assert runner.requests == []
    approval = {'schema_version': 1, 'id': 'probe', 'authorization_receipt': 'fixture test of input rejection',
                'approved_call_ids': [c['id'] for c in probe_schedule()]}
    with pytest.raises(SetupError, match='live mode'): run_probe(store, scope, plan['config'], approval)
    approval['approved_call_ids'].pop()
    with pytest.raises(SetupError, match='exact four-call'): run_probe(store, scope, plan['config'], approval)


def test_proposal_parent_paths_and_prior_family_exposure(tmp_path):
    from legal_reasoning.contracts import PrivateKey
    from legal_reasoning.corpus import validate_exposure
    from legal_reasoning.storage import base
    store, scope, plan = fixture_setup(ROOT, tmp_path)
    parent = get_skill(store, scope, plan['seed_skills']['luna-medium'])
    proposal = {'id': 'bad-proposal', 'skill_id': parent.skill_id, 'learner_lane_id': 'luna-medium',
                'parent_hash': parent.content_hash, 'target': '../CORE.md', 'old': 'x', 'new': 'y',
                'purpose': 'test', 'pattern_ids': ['absent'], 'rationale': 'test', 'expected_improvement': 'test',
                'regression_risks': 'test', 'source_versions': parent.source_versions}
    with pytest.raises(SetupError, match='one core'): apply_proposal(store, scope, parent, proposal)
    proposal['parent_hash'] = 'bad'
    with pytest.raises(SetupError, match='parent'): apply_proposal(store, scope, parent, proposal)
    key = PrivateKey.model_validate(store.get(scope, 'private-keys', 'family-2-c0'))
    store.put(scope, 'exposures', 'retired-family', {**base(scope, 'retired-family'), 'fingerprint': 'different',
              'family_id': key.family_id, 'origin_id': key.origin_id, 'split': 'test', 'retired': True})
    with pytest.raises(SetupError, match='exposed'): validate_exposure(store, scope, [key])
    validate_exposure(store, scope, [key.model_copy(update={'split':'train'})])


def test_evaluation_refuses_changed_saved_answer(tmp_path):
    from legal_reasoning.operations import solve_request, evaluate_run
    store, scope, plan = fixture_setup(ROOT, tmp_path)
    plan = {**plan, 'request_case': store.get(scope, 'cases', 'family-0-c0'), 'lane': 'luna-medium',
            'skill_version': plan['seed_skills']['luna-medium']}
    result = solve_request(store, scope, plan, FixtureRunner())
    path = store.path(scope, 'answers', result['answer_id'] + '.json')
    answer = json.loads(path.read_bytes()); answer['raw_text'] = 'changed'
    path.write_bytes(encode(answer))
    provider = FixtureRunner()
    with pytest.raises(SetupError, match='snapshot'): evaluate_run(store, scope, result['id'], provider)
    assert provider.requests == []
