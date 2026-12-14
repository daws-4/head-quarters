from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("github_repo", ROOT / "bootstrap" / "github_repo.py")
mod = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(mod)

class GovernanceTests(unittest.TestCase):
    def setUp(self):
        self.policy = json.loads((ROOT / "governance/repository-policy.json").read_text(encoding="utf-8"))
        self.ruleset = json.loads((ROOT / "governance/rulesets/main.json").read_text(encoding="utf-8"))

    def test_repo_drift_is_idempotent(self):
        desired = mod.desired_repo_patch(self.policy)
        self.assertEqual(mod.repo_drift(desired.copy(), desired), {})

    def test_repo_drift_detects_change(self):
        desired = mod.desired_repo_patch(self.policy)
        remote = desired.copy()
        remote["allow_merge_commit"] = True
        self.assertEqual(mod.repo_drift(remote, desired), {"allow_merge_commit": False})

    def test_ruleset_normalization_ignores_server_metadata(self):
        remote = self.ruleset.copy()
        remote = dict(remote)
        remote.update({"id": 42, "source": "owner/repo", "created_at": "now"})
        self.assertEqual(mod.normalize_ruleset(remote), mod.normalize_ruleset(self.ruleset))

    def test_no_ruleset_bypass(self):
        self.assertEqual(self.ruleset["bypass_actors"], [])

    def test_default_branch_has_required_safety_rules(self):
        types = {r["type"] for r in self.ruleset["rules"]}
        self.assertTrue({"deletion", "non_fast_forward", "required_linear_history", "pull_request", "required_status_checks"} <= types)

if __name__ == "__main__":
    unittest.main()
