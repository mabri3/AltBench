from pathlib import Path
import json
import time
from fastapi.testclient import TestClient

from altbench.reasoning.browser_fixture import fixture_app

ROOT = Path(__file__).resolve().parents[1]


def wait(client, run_id):
    for _ in range(100):
        value = client.get(f'/api/runs/{run_id}').json()
        if not value['action_running'] and value['evaluation']['status'] != 'running': return value
        time.sleep(.01)
    raise AssertionError('fixture did not finish')


def test_chat_skill_is_same_for_both_arms_pinned_and_manual_evaluation(tmp_path):
    captured = []
    app = fixture_app(ROOT, tmp_path, captured)
    with TestClient(app) as client:
        bootstrap = client.get('/api/bootstrap').json()
        assert bootstrap['fixture_mode'] and bootstrap['reasoning']['enabled']
        selected = next(s for s in bootstrap['reasoning']['skills'] if s['learner_lane_id'] == 'luna-medium')
        body = {'question': 'FICTIONAL token decision', 'sources': [{'kind': 'local_text', 'value': 'fiction'}],
                'model': bootstrap['model'], 'prompts': bootstrap['prompts'],
                'reasoning_selection': {'workflow_id': selected['workflow_id'], 'skill_id': selected['skill_id'], 'version_id': selected['id']}}
        started = client.post('/api/runs', json=body)
        assert started.status_code == 200
        run_id = started.json()['run_id']
        completed = wait(client, run_id)
        assert completed['evaluation']['status'] == 'idle'
        assert completed['condition']['reasoning_skill']['version_id'] == selected['id']
        assert completed['raw']['answer'].startswith('FIXTURE') and completed['staged']['answer'].startswith('FIXTURE')
        answer_calls = [messages for messages in captured if selected['core'] in messages[0]['content']]
        assert len(answer_calls) >= 2
        original_hash = completed['condition']['reasoning_skill']['content_hash']
        draft = client.post('/api/reasoning/drafts', json={'parent_id': selected['id'], 'core': selected['core'] + '\nNEW DRAFT SENTINEL'}).json()
        assert draft['status'] == 'draft' and draft['version_id'] != selected['id']
        captured.clear()
        assert client.post(f'/api/runs/{run_id}/follow-ups', json={'message': 'Shorten the response.'}).status_code == 200
        followed = wait(client, run_id)
        assert followed['condition']['reasoning_skill']['content_hash'] == original_hash
        assert all('NEW DRAFT SENTINEL' not in json.dumps(m) for m in captured)
        assert followed['raw']['messages'][-2]['content'] == followed['staged']['messages'][-2]['content']
        assert client.post(f'/api/runs/{run_id}/evaluate').status_code == 200
        assert wait(client, run_id)['evaluation']['status'] == 'complete'
        wrong_model = {**body, 'model': {**body['model'], 'model': 'gpt-5.6-sol'}}
        assert client.post('/api/runs', json=wrong_model).status_code == 400
        # The saved default Harness and source prompt have not been changed by selection/draft.
        assert client.get('/api/bootstrap').json()['prompts'] == bootstrap['prompts']
        snap = json.loads((tmp_path / 'runs' / run_id / 'starting-snapshot.json').read_text())
        assert snap['reasoning_skill']['content_hash'] == original_hash
