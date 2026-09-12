"""Run an exported runtime bundle without importing AltBench or PlayMaker."""
import argparse
import importlib.util
import json
from pathlib import Path

from legal_reasoning.authority import PinnedAuthority
from legal_reasoning.bundles import import_bundle
from legal_reasoning.contracts import PublicCase, Scope
from legal_reasoning.fixtures import FixtureRunner
from legal_reasoning.planning import LEARNERS
from legal_reasoning.runtime import learner_request, solve
from legal_reasoning.skills import get_skill
from legal_reasoning.storage import Store, base


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--store", type=Path, required=True)
    args = parser.parse_args()
    assert importlib.util.find_spec("altbench") is None
    assert importlib.util.find_spec("playmaker") is None
    store = Store(args.store)
    imported = import_bundle(store, args.manifest, "standalone")
    scope = Scope.model_validate(imported["scope"])
    skills = [s for s in store.list(scope, "skills") if s["learner_lane_id"] == "luna-medium"]
    skill = get_skill(store, scope, skills[0]["id"], "luna-medium")
    sources = PinnedAuthority(store).read(scope, [a["id"] for a in store.list(scope, "authority")])
    case = PublicCase(**base(scope, "standalone-case"), matter_id="standalone", as_of="2026-09-12",
                      question="FICTIONAL FIXTURE: issue a ticket?", facts=["Token is blue.", "Waiver is absent."],
                      source_versions=[a.id for a in sources])
    request = learner_request(case, sources, skill, "luna-medium", LEARNERS["luna-medium"],
                              "Give a fixture answer from supplied material.", "standalone-call", 12000, 200000)
    result = solve(FixtureRunner(), request)
    assert result["available"] and result["fixture"]
    print(json.dumps({"status": "passed", "fixture": True, "host_imports_absent": True, "answer": result["answer"]}))


if __name__ == "__main__":
    main()
