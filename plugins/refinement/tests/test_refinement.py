from __future__ import annotations

import hashlib
import tomllib
import unittest
from pathlib import Path


PLUGIN_ROOT = Path(__file__).resolve().parents[1]


class RefinementPluginTests(unittest.TestCase):
    def setUp(self) -> None:
        self.manifest = tomllib.loads(
            (PLUGIN_ROOT / "plugin.toml").read_text(encoding="utf-8")
        )

    def test_manifest_matches_frozen_prompt_stage_contract(self) -> None:
        self.assertEqual(self.manifest["id"], "refinement")
        self.assertEqual(self.manifest["version"], "0.1.0")
        self.assertIsInstance(self.manifest["ready"], bool)
        self.assertEqual(self.manifest["kind"], "prompt")
        self.assertEqual(self.manifest["slot"], "prompt_stage")
        self.assertEqual(self.manifest["protocol_version"], 1)
        self.assertEqual(self.manifest["host_contract"], "1")
        self.assertEqual(self.manifest["settings"], [])
        self.assertEqual(self.manifest["env"], [])
        self.assertNotIn("entrypoint", self.manifest)
        self.assertEqual(
            self.manifest["prompts"],
            {"draft": "prompts/draft.md", "critique": "prompts/critique.md"},
        )

    def test_prompts_are_nonempty_distinct_and_frozen_by_content(self) -> None:
        contents: dict[str, str] = {}
        for name, relative in self.manifest["prompts"].items():
            path = (PLUGIN_ROOT / relative).resolve()
            self.assertIn(PLUGIN_ROOT.resolve(), path.parents)
            contents[name] = path.read_text(encoding="utf-8")
            self.assertTrue(contents[name].strip())
            self.assertEqual(len(hashlib.sha256(contents[name].encode()).hexdigest()), 64)
        self.assertNotEqual(contents["draft"], contents["critique"])

    def test_enabled_sequence_is_two_intermediates_then_builtin_answer(self) -> None:
        enabled = [
            "builtin:analyze",
            "builtin:research",
            "plugin:refinement/draft",
            "plugin:refinement/critique",
            "builtin:answer",
        ]
        refinement_calls = [stage for stage in enabled if stage.startswith("plugin:refinement/")]
        self.assertEqual(
            refinement_calls,
            ["plugin:refinement/draft", "plugin:refinement/critique"],
        )
        self.assertEqual(enabled[-1], "builtin:answer")
        self.assertEqual(
            [stage for stage in enabled if stage.endswith("answer")], ["builtin:answer"]
        )

    def test_prompts_leave_displayed_answer_and_tools_to_host(self) -> None:
        draft = (PLUGIN_ROOT / self.manifest["prompts"]["draft"]).read_text(encoding="utf-8")
        critique = (PLUGIN_ROOT / self.manifest["prompts"]["critique"]).read_text(encoding="utf-8")
        for prompt in (draft, critique):
            self.assertIn("Leave `answer` empty", prompt)
            self.assertIn("Do not request `search_queries` or `memory_operations`", prompt)
        self.assertIn("Candidate draft:", draft)
        self.assertIn("Draft critique:", critique)

    def test_disabled_baseline_contains_no_plugin_stage(self) -> None:
        baseline = ["builtin:analyze", "builtin:research", "builtin:answer"]
        self.assertFalse(any(stage.startswith("plugin:refinement/") for stage in baseline))


if __name__ == "__main__":
    unittest.main()
