from __future__ import annotations

import importlib.util
import json
import os
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("commit_policy", ROOT / "scripts" / "commit_policy.py")
mod = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = mod
SPEC.loader.exec_module(mod)

ATTRIBUTION = mod.AttributionPolicy(
    state="project",
    signature_required=True,
    model_required=True,
    coauthor_required=True,
    registry={
        "🦉": mod.RegistryEntry(
            signature="🦉",
            agent_id="aipal-codex",
            mailbox="aipal_codex@uklok.ai",
            meaning="AIPAL CODEX",
        )
    },
)

REPO_POLICY = {
    "commit": {
        "types": ["feat", "fix", "docs", "refactor", "test", "chore"],
        "require_causal_body": True,
        "required_agent_trailers": ["Agent-ID", "Agent-Model", "Agent-Signature"],
    }
}

GOOD = """refactor(history): 🦉 preserve measurable attribution

Keep the producing agent and model distinguishable from the forge account so later analysis can measure which changes survive and where judgment ages poorly.

Agent-ID: aipal-codex
Agent-Model: openai/gpt-5.6-sol
Agent-Signature: 🦉
Co-authored-by: AIPAL CODEX (5.6 Sol) <aipal_codex@uklok.ai>
"""

class CommitPolicyTests(unittest.TestCase):
    def test_valid_message_passes(self):
        self.assertEqual(mod.validate_message(GOOD, ATTRIBUTION, REPO_POLICY), [])

    def test_missing_visible_signature_fails(self):
        bad = GOOD.replace(": 🦉 preserve", ": preserve")
        errors = mod.validate_message(bad, ATTRIBUTION, REPO_POLICY)
        self.assertTrue(any("subject must" in e or "unregistered" in e for e in errors))

    def test_signature_and_agent_id_must_agree(self):
        bad = GOOD.replace("Agent-ID: aipal-codex", "Agent-ID: another-agent")
        errors = mod.validate_message(bad, ATTRIBUTION, REPO_POLICY)
        self.assertTrue(any("does not match signature" in e for e in errors))

    def test_model_cannot_be_placeholder(self):
        bad = GOOD.replace("openai/gpt-5.6-sol", "unknown")
        errors = mod.validate_message(bad, ATTRIBUTION, REPO_POLICY)
        self.assertTrue(any("observed model" in e for e in errors))

    def test_model_credit_mailbox_comes_from_registry(self):
        bad = GOOD.replace("aipal_codex@uklok.ai", "someone@example.com")
        errors = mod.validate_message(bad, ATTRIBUTION, REPO_POLICY)
        self.assertTrue(any("registry mailbox" in e for e in errors))

    def test_causal_body_is_required(self):
        bad = """fix(history): 🦉 repair attribution

Refs: #8
Agent-ID: aipal-codex
Agent-Model: openai/gpt-5.6-sol
Agent-Signature: 🦉
Co-authored-by: AIPAL CODEX (5.6 Sol) <aipal_codex@uklok.ai>
"""
        errors = mod.validate_message(bad, ATTRIBUTION, REPO_POLICY)
        self.assertTrue(any("causal explanation" in e for e in errors))

    def test_failure_route_points_to_natural_owners(self):
        self.assertIn(".agents/skills/compose-commits/SKILL.md", mod.ROUTE)
        self.assertIn("references/attribution.md", mod.ROUTE)
        self.assertIn(".agents/ATTRIBUTION.md", mod.ROUTE)

    def test_hooks_route_through_one_policy_owner(self):
        for rel, command in (
            (".githooks/commit-msg", "check-message"),
            (".githooks/pre-push", "check-push"),
        ):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("scripts/commit_policy.py", text)
            self.assertIn(command, text)

    def test_pull_request_range_uses_same_validator(self):
        if os.getenv("GITHUB_EVENT_NAME") != "pull_request":
            self.skipTest("only meaningful in pull-request CI")
        event_path = os.getenv("GITHUB_EVENT_PATH")
        self.assertTrue(event_path)
        event = json.loads(Path(event_path).read_text(encoding="utf-8"))
        base = mod.resolve_base(os.environ["GITHUB_BASE_REF"])
        head = event["pull_request"]["head"]["sha"]
        commits = mod._commits_for_range(base, head)
        errors = mod.validate_commits(commits, allow_trusted_automation=True)
        self.assertEqual(
            errors,
            [],
            "\n".join(
                ["COMMIT POLICY: FAIL", *[f"- {item}" for item in errors], f"- {mod.ROUTE}"]
            ),
        )

if __name__ == "__main__":
    unittest.main()
