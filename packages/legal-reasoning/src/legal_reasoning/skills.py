"""Immutable skill versions and separately recorded operator selection."""
import difflib
from pathlib import Path
import tomllib

from .contracts import Model, Scope, SetupError, Skill, identifier
from .storage import Store, base, digest, uid


def skill_hash(core: str, adapters: dict[str, str]) -> str:
    return digest({"core": core, "adapters": adapters})


def save_skill(store: Store, scope: Scope, skill: Skill) -> Skill:
    if skill.content_hash != skill_hash(skill.core, skill.adapters):
        raise SetupError("skill content hash mismatch")
    store.put(scope, "skills", skill.id, skill)
    # Real isolated directories are useful to inspect, diff, and copy to another host.
    folder = store.path(scope, "skill-files", skill.id)
    for name, text in {"CORE.md": skill.core, "PURPOSE.md": skill.purpose}.items():
        store.write_once(folder / name, text.encode())
    for lane, text in skill.adapters.items():
        store.write_once(folder / "adapters" / (identifier(lane) + ".md"), text.encode())
    return skill


def seed_from_directory(store: Store, scope: Scope, folder: Path, lane: str) -> Skill:
    manifest = tomllib.loads((folder / "manifest.toml").read_text())
    if manifest["schema_version"] != 1 or manifest["workflow_id"] != scope.workflow_id:
        raise SetupError("seed manifest scope/version mismatch")
    core = (folder / "CORE.md").read_text()
    adapters = {p.stem: p.read_text() for p in sorted((folder / "adapters").glob("*.md"))}
    skill = Skill(**base(scope, f"{manifest['skill_id']}-{lane}-{manifest['version']}"),
                  skill_id=manifest["skill_id"], learner_lane_id=lane, version=manifest["version"],
                  parent_hash=None, core=core, adapters=adapters, purpose=(folder / "PURPOSE.md").read_text(),
                  source_versions=manifest.get("source_versions", []), content_hash=skill_hash(core, adapters),
                  status="seed_experimental")
    return save_skill(store, scope, skill)


def get_skill(store: Store, scope: Scope, identity: str, lane: str | None = None) -> Skill:
    value = Skill.model_validate(store.get(scope, "skills", identity))
    if value.content_hash != skill_hash(value.core, value.adapters):
        raise SetupError("skill was modified after finalization")
    if lane is not None and value.learner_lane_id != lane:
        raise SetupError("cross-learner skill transfer needs a separate experiment")
    return value


def render_skill(skill: Skill | None, lane: str) -> str:
    if skill is None:
        return ""
    if skill.learner_lane_id != lane or lane not in skill.adapters:
        raise SetupError("missing or incompatible exact learner adapter")
    return skill.core + "\n\n" + skill.adapters[lane]


def apply_proposal(store: Store, scope: Scope, parent: Skill, proposal: dict, *, max_changed_chars: int = 6000) -> Skill:
    required = {"id", "skill_id", "learner_lane_id", "parent_hash", "target", "old", "new", "purpose",
                "pattern_ids", "rationale", "expected_improvement", "regression_risks", "source_versions"}
    if set(proposal) != required:
        raise SetupError("proposal fields do not match the bounded change contract")
    identifier(proposal["id"])
    if (proposal["skill_id"], proposal["learner_lane_id"], proposal["parent_hash"]) != (parent.skill_id, parent.learner_lane_id, parent.content_hash):
        raise SetupError("proposal scope or parent mismatch")
    allowed = {"CORE.md", f"adapters/{parent.learner_lane_id}.md"}
    if proposal["target"] not in allowed:
        raise SetupError("proposal may change one core or the same-lane adapter only")
    if proposal["source_versions"] != parent.source_versions or not proposal["pattern_ids"]:
        raise SetupError("proposal source scope changed or supporting patterns are absent")
    for identity in proposal["pattern_ids"]:
        pattern = store.get(scope, "patterns", identity)
        if pattern["learner_lane_id"] != parent.learner_lane_id or pattern["skill_id"] != parent.skill_id:
            raise SetupError("cross-lane pattern")
    old, new = proposal["old"], proposal["new"]
    for case in store.list(scope, "cases"):
        if case["id"] in new or any(len(fact) > 45 and fact in new for fact in case["facts"]):
            raise SetupError("proposal embeds case-specific material")
    if "PRIVATE_" in new:
        raise SetupError("proposal embeds private fixture material")
    original = parent.core if proposal["target"] == "CORE.md" else parent.adapters[parent.learner_lane_id]
    if not old or old == new or original.count(old) != 1 or len(old) + len(new) > max_changed_chars:
        raise SetupError("change must be one small, unique replacement")
    updated = original.replace(old, new, 1)
    adapters = dict(parent.adapters)
    core = updated if proposal["target"] == "CORE.md" else parent.core
    if proposal["target"] != "CORE.md":
        adapters[parent.learner_lane_id] = updated
    version = "p-" + proposal["id"]
    diff = "".join(difflib.unified_diff(original.splitlines(True), updated.splitlines(True),
                                     fromfile=proposal["target"], tofile=proposal["target"]))
    record = {**base(scope, proposal["id"]), **proposal, "diff": diff, "parent_id": parent.id}
    store.put(scope, "proposals", proposal["id"], record)
    candidate = Skill(**base(scope, f"{parent.learner_lane_id}-{version}"),
                      skill_id=parent.skill_id, learner_lane_id=parent.learner_lane_id, version=version,
                      parent_hash=parent.content_hash, core=core, adapters=adapters,
                      purpose=parent.purpose + "\n\n" + proposal["purpose"], source_versions=parent.source_versions,
                      content_hash=skill_hash(core, adapters), proposal_id=proposal["id"], status="candidate")
    return save_skill(store, scope, candidate)


def activate(store: Store, scope: Scope, skill: Skill, model: Model, *, rollback: bool = False) -> dict:
    receipts = store.list(scope, "validation-receipts")
    matching = [r for r in receipts if r["skill_hash"] == skill.content_hash and r["skill_id"] == skill.skill_id
                and r["learner_lane_id"] == skill.learner_lane_id and r["model"] == model.model_dump()
                and r["disposition"] in {"accepted_experimental", "seed_validated"}]
    if not matching:
        raise SetupError("activation requires a matching exact-model/core/adapter validation receipt")
    name = f"selected-{skill.skill_id}-{skill.learner_lane_id}"
    with store.lock(scope, name):
        prior = store.pointer(scope, name)
        history = store.list(scope, "activations")
        if rollback and not any(r["skill_id"] == skill.id for r in history):
            raise SetupError("rollback target was never selected")
        result = {**base(scope, uid("activation")), "skill_id": skill.id, "skill_hash": skill.content_hash,
                  "model": model.model_dump(), "prior": prior, "rollback": rollback,
                  "validation_receipt": matching[-1]["id"], "status": "experimental"}
        store.put(scope, "activations", result["id"], result)
        store.append(scope, {"type": "skill_rollback" if rollback else "skill_activated", "receipt": result["id"]})
        store.pointer(scope, name, {"skill_id": skill.id, "receipt": result["id"]})
    return result
