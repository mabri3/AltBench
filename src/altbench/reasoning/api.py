"""Optional chat selection; frozen content is shared by both existing arms."""
from pathlib import Path
import tomllib

from legal_reasoning.contracts import Scope, SetupError, Skill
from legal_reasoning.planning import LEARNERS, read_config
from legal_reasoning.skills import get_skill, render_skill, save_skill, seed_from_directory, skill_hash
from legal_reasoning.storage import Store, base, uid


class ChatSkills:
    def __init__(self, root: Path, store_root: Path | None = None):
        self.root = root
        self.store_root = store_root or root / ".altbench/reasoning"

    def context(self):
        config_path = self.root / "config/reasoning-fcra.toml"
        if not config_path.exists():
            return None
        config = read_config(config_path)
        if not config["enabled"]:
            return None
        scope = Scope(workspace_id=config["workspace_id"], workflow_id=config["workflow_id"])
        store = Store(self.store_root)
        directory = self.root / "workflows" / scope.workflow_id / "skills" / config["skill_id"] / "v1"
        for lane in LEARNERS:
            identity = f"{config['skill_id']}-{lane}-v1"
            if not store.path(scope, "skills", identity + ".json").exists():
                seed_from_directory(store, scope, directory, lane)
        return config, scope, store

    def catalog(self):
        context = self.context()
        if context is None:
            return {"enabled": False, "workflows": [], "skills": [], "status": "experimental"}
        config, scope, store = context
        values = store.list(scope, "skills")
        return {"enabled": True, "workflows": [scope.workflow_id], "status": "experimental",
                "skills": [{"id": s["id"], "workflow_id": s["workflow_id"], "skill_id": s["skill_id"],
                            "version": s["version"], "learner_lane_id": s["learner_lane_id"], "status": s["status"],
                            "model": LEARNERS[s["learner_lane_id"]].model_dump(), "core": s["core"]} for s in values]}

    def resolve(self, selection: dict | None, model) -> dict | None:
        if selection is None:
            return None
        if set(selection) != {"workflow_id", "skill_id", "version_id"}:
            raise SetupError("select the exact workflow, skill, and version")
        context = self.context()
        if context is None:
            raise SetupError("experimental reasoning chat integration is disabled")
        _, scope, store = context
        skill = get_skill(store, scope, selection["version_id"])
        if selection["workflow_id"] != scope.workflow_id or selection["skill_id"] != skill.skill_id:
            raise SetupError("skill selection crosses workflow scope")
        expected = LEARNERS[skill.learner_lane_id]
        if (model.provider, model.model, model.effort) != (expected.provider, expected.model, expected.effort):
            raise SetupError("selected skill requires its exact learner model and effort")
        return {"workflow_id": scope.workflow_id, "skill_id": skill.skill_id, "version_id": skill.id,
                "version": skill.version, "learner_lane_id": skill.learner_lane_id, "content_hash": skill.content_hash,
                "status": skill.status, "text": render_skill(skill, skill.learner_lane_id)}

    def draft(self, value: dict):
        context = self.context()
        if context is None:
            raise SetupError("experimental reasoning chat integration is disabled")
        _, scope, store = context
        if set(value) != {"parent_id", "core"} or not isinstance(value["core"], str) or not value["core"].strip():
            raise SetupError("draft requires a parent ID and non-empty Markdown core")
        parent = get_skill(store, scope, value["parent_id"])
        identity = uid("draft")
        skill = parent.model_copy(update={"id": identity, "version": identity, "parent_hash": parent.content_hash,
            "core": value["core"], "content_hash": skill_hash(value["core"], parent.adapters), "status": "draft",
            "purpose": "Explicit operator Markdown draft; not evaluated or activated.", "proposal_id": None})
        save_skill(store, scope, skill)
        store.append(scope, {"type": "skill_draft_saved", "skill_id": skill.id, "parent_id": parent.id})
        return {"status": "draft", "version_id": skill.id, "catalog": self.catalog()}
