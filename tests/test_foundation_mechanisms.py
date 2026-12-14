from __future__ import annotations

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class FoundationMechanismTests(unittest.TestCase):
    def read(self, rel: str) -> str:
        return (ROOT / rel).read_text(encoding="utf-8")

    def test_rejoin_is_a_discoverable_executable_mode(self):
        agents = self.read("AGENTS.md")
        capsule = self.read(".agents/skills/capsule-owner/SKILL.md")
        rejoin = ROOT / ".agents/skills/capsule-owner/references/rejoin.md"
        self.assertIn("Prompt entrypoint and re-entry", agents)
        self.assertIn("REJOIN", agents)
        self.assertIn("Route the mode", capsule)
        self.assertTrue(rejoin.exists())
        text = rejoin.read_text(encoding="utf-8")
        for marker in ("Recursive unwind", "semantic fixed point", "Replacement"):
            self.assertIn(marker, text)

    def test_commit_history_keeps_semantic_retrieval_contract(self):
        agents = self.read("AGENTS.md")
        compose = self.read(".agents/skills/compose-commits/SKILL.md")
        foundation = self.read("FOUNDATION.md")
        self.assertIn("Git history is semantic memory", agents)
        self.assertIn("commit is a retrieval unit", compose)
        self.assertIn("body explains the causal change", compose)
        self.assertIn("why this change exists", compose)
        self.assertIn("what became true", compose)
        self.assertIn("what remains unverified", compose)
        self.assertIn("Git history as semantic index", foundation)

    def test_agent_attribution_remains_measurable(self):
        compose = self.read(".agents/skills/compose-commits/SKILL.md")
        reference = self.read(".agents/skills/compose-commits/references/attribution.md")
        birth_path = ROOT / "BIRTH-CERT.md"
        lifecycle = birth_path.read_text(encoding="utf-8") if birth_path.exists() else self.read(".agents/ATTRIBUTION.md")
        foundation = self.read("FOUNDATION.md")
        for marker in ("forge/OAuth actor", "Git author", "Git committer", "logical agent identity", "actual model identity", "compact subject signature"):
            self.assertIn(marker, compose)
        for marker in ("Agent-ID", "Agent-Model", "Agent-Signature"):
            self.assertIn(marker, reference)
            self.assertIn(marker, lifecycle)
        self.assertIn(".agents/ATTRIBUTION.md", reference)
        self.assertIn("Attribution as observability", foundation)

    def test_core_skills_keep_operational_mechanisms(self):
        expected = {
            "principles-not-souvenirs": ("Evidence admission", "Three levels"),
            "pressure-test": ("Minimum test", "Stop condition"),
            "next-mind": ("Placement follows the local register", "Recovery vs continuity"),
            "own-less": ("When ownership is justified", "Ownership implies stewardship"),
            "capsule-owner": ("Route the mode", "Human gem"),
            "integration-ledger": ("Recompute the parent", "Close only at integration"),
            "elicitation-ledger": ("Granularity", "Completion test"),
            "skill-refiner": ("coherence pass", "Apply and verify"),
        }
        for skill, markers in expected.items():
            text = self.read(f".agents/skills/{skill}/SKILL.md")
            for marker in markers:
                self.assertIn(marker, text, f"{skill} lost mechanism {marker!r}")

    def test_ownership_first_engineering_is_preventive_and_recoverable(self):
        agents = self.read("AGENTS.md")
        foundation = self.read("FOUNDATION.md")
        index = self.read(".agents/skills/README.md")
        skill = self.read(".agents/skills/ownership-first-engineering/SKILL.md")
        recovery = self.read(".agents/skills/ownership-first-engineering/references/refactoring.md")
        own_less = self.read(".agents/skills/own-less/SKILL.md")

        self.assertIn("Shape software from ownership before code", agents)
        self.assertIn("Ownership-first engineering", foundation)
        self.assertIn("Engineering core", index)
        for marker in ("Construction mode", "Make ownership executable", "Review mode", "Recovery mode"):
            self.assertIn(marker, skill)
        for marker in ("Characterize behavior before moving it", "Choose the smallest seam", "Prove parity", "Recompute from current reality"):
            self.assertIn(marker, recovery)
        self.assertIn("Intrinsic vs contextual ownership", own_less)
        birth_path = ROOT / "BIRTH-CERT.md"
        if birth_path.exists():
            self.assertIn("first iteration includes software", birth_path.read_text(encoding="utf-8"))
        else:
            self.assertTrue((ROOT / "PROJECT.md").exists())

    def test_repository_adapters_remain_conditional_not_deleted(self):
        index = self.read(".agents/skills/README.md")
        for skill in ("forge-register", "capsule-mr", "compose-commits"):
            self.assertTrue((ROOT / ".agents/skills" / skill / "SKILL.md").exists())
            self.assertIn(skill, index)
        self.assertIn("Load them only when the capsule actually changes repository state", index)

    def test_elicitation_support_contract_is_self_contained(self):
        for rel in (
            ".agents/skills/elicitation-ledger/references/record.schema.json",
            ".agents/skills/elicitation-ledger/references/manifest.schema.json",
        ):
            self.assertTrue((ROOT / rel).exists())

    def test_abstraction_fidelity_is_explicit(self):
        foundation = self.read("FOUNDATION.md")
        agents = self.read("AGENTS.md")
        self.assertIn("Behavior-preserving abstraction", foundation)
        self.assertIn("trigger", foundation)
        self.assertIn("stopping condition", foundation)
        self.assertIn("observability hooks", foundation)
        self.assertIn("Abstraction must preserve behavior and observability", agents)

if __name__ == "__main__":
    unittest.main()
