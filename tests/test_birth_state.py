from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("birth_state", ROOT / "scripts" / "birth_state.py")
mod = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(mod)

CERT = """---
template_origin: daws-4/head-quarters
---
The user must explicitly accept the definition.
After acceptance, delete this file and create PROJECT.md.
Create .agents/ATTRIBUTION.md with the accepted signature policy.
README.md must include ## Start here and ## Navigate.
Remove <!-- foundation:birth-bootstrap:start --> and <!-- foundation:birth-bootstrap:end -->.
"""

AGENTS_READY = """# Agent entrypoint
<!-- foundation:birth-bootstrap:start -->
Read BIRTH-CERT.md.
<!-- foundation:birth-bootstrap:end -->
"""

PROJECT = """# Example

> Example definition.

## Purpose
Purpose.

## People and actors
People.

## Problem or opportunity
Problem.

## Direction
Direction.

## Boundaries and non-goals
Boundaries.

## Constraints and principles
Constraints.

## Evidence and assumptions
Evidence.

## First iteration

### Outcome
Outcome.

### Governing uncertainty
Uncertainty.

### Hypothesis
Hypothesis.

### Smallest test
Test.

### Scope
Scope.

### Proof
Proof.

### Stop / revisit
Stop.

### Owner / authority
Owner.

### Tracker / return
Tracker.

## Open questions
Questions.

## Authority
Authority.
"""

ATTRIBUTION = """---
kind: agent-attribution
schema_version: "1"
policy_state: project
subject_signature_required: "true"
model_trailer_required: "true"
coauthor_trailer_required: "true"
---

# Agent attribution

## Subject signature

Required: yes
Meaning: logical agent identity
Subject grammar: `type(scope): 🧭 <imperative intent>`

## Identity semantics

- Forge actor: the authenticated account that publishes; not authorship.
- Git author: preserve the project's accepted human/semantic author policy.
- Git committer: preserve the project's accepted integrator/executor policy.
- Logical agent: example-agent.
- Model: record the actual runtime model when observable.

## Machine-readable trailers

- `Agent-ID: example-agent`
- `Agent-Model: provider/model-or-unavailable`
- `Agent-Signature: 🧭`

## Registry

| Signature | Agent ID | Meaning |
| --- | --- | --- |
| 🧭 | example-agent | initial registered logical agent |

## Capability gaps

If the execution surface cannot set required Git-object identity, preserve truthful trailers/signature and report the limitation; do not claim compliant author/committer metadata.
"""

README = """# Example

A plain-language explanation of what Example is and why it matters.

## Start here

Use the project through its primary entry path.

## Navigate

- [Understand the project direction](PROJECT.md) — purpose, boundaries, evidence, and current iteration.
"""

class BirthStateTests(unittest.TestCase):
    def make_root(self) -> Path:
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        root = Path(td.name)
        (root / ".github").mkdir()
        (root / ".cursor" / "rules").mkdir(parents=True)
        (root / ".agents").mkdir()
        return root

    def test_runtime_state_distinguishes_factory_and_child(self):
        root = self.make_root()
        (root / "BIRTH-CERT.md").write_text(CERT, encoding="utf-8")
        self.assertEqual(mod.runtime_birth_mode(root, mod.TEMPLATE_ORIGIN), "factory")
        self.assertEqual(mod.runtime_birth_mode(root, "someone/new-project"), "unborn")

    def test_template_or_unborn_ready_state(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text(AGENTS_READY, encoding="utf-8")
        (root / "BIRTH-CERT.md").write_text(CERT, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "ready")
        self.assertEqual(errors, [])

    def test_born_state_requires_project_identity_and_no_activation(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README, encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(ATTRIBUTION, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "born")
        self.assertEqual(errors, [])
        self.assertEqual(mod.runtime_birth_mode(root, "someone/new-project"), "born")

    def test_removing_certificate_without_project_fails(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("PROJECT.md" in e for e in errors))

    def test_reintroduced_certificate_does_not_replay_birth(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text(AGENTS_READY, encoding="utf-8")
        (root / "BIRTH-CERT.md").write_text(CERT, encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(ATTRIBUTION, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertEqual(mod.runtime_birth_mode(root, "someone/new-project"), "conflict")
        self.assertTrue(any("coexist" in e for e in errors))

    def test_born_state_rejects_dangling_agent_reference(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README + "\nSee BIRTH-CERT.md again.\n", encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(ATTRIBUTION, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("README.md" in e for e in errors))

    def test_born_state_rejects_generic_template_readme(self):
        root = self.make_root()
        generic = README.replace("# Example", "# AI Exchange Foundation")
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(generic, encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(ATTRIBUTION, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("generic template README" in e or "own H1" in e for e in errors))

    def test_born_state_requires_start_here(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README.replace("## Start here", "## Getting around"), encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(ATTRIBUTION, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("## Start here" in e for e in errors))

    def test_born_state_requires_intent_navigation(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README.replace("## Navigate", "## Files"), encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(ATTRIBUTION, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("## Navigate" in e for e in errors))

    def test_navigate_routes_to_durable_project_owner(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README.replace("[Understand the project direction](PROJECT.md)", "[Browse code](src/)"), encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(ATTRIBUTION, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("PROJECT.md" in e for e in errors))

    def test_first_iteration_contract_is_required(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README, encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT.replace("### Hypothesis", "### Guess"), encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(ATTRIBUTION, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("### Hypothesis" in e for e in errors))

    def test_birth_retirement_requires_readme_transform(self):
        changed = ["BIRTH-CERT.md", "AGENTS.md", "PROJECT.md", ".agents/ATTRIBUTION.md"]
        self.assertFalse(mod.is_birth_retirement(changed, "born"))
        self.assertTrue(mod.is_birth_retirement(changed + ["README.md"], "born"))

    def test_born_state_requires_agent_attribution_policy(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README, encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("ATTRIBUTION.md" in e for e in errors))

    def test_born_state_rejects_placeholder_attribution(self):
        root = self.make_root()
        (root / "AGENTS.md").write_text("# Agent entrypoint\n", encoding="utf-8")
        (root / "README.md").write_text(README, encoding="utf-8")
        (root / "PROJECT.md").write_text(PROJECT, encoding="utf-8")
        (root / ".agents" / "ATTRIBUTION.md").write_text(
            ATTRIBUTION.replace("🧭", "<signature>", 1),
            encoding="utf-8",
        )
        state, errors = mod.validate_birth_state(root)
        self.assertEqual(state, "incoherent")
        self.assertTrue(any("placeholder" in e for e in errors))

    def test_birth_retirement_is_a_narrow_lifecycle_exception(self):
        changed = ["BIRTH-CERT.md", "AGENTS.md", "PROJECT.md", "README.md", ".agents/ATTRIBUTION.md"]
        self.assertTrue(mod.is_birth_retirement(changed, "born"))
        self.assertFalse(mod.is_birth_retirement(changed + ["FOUNDATION.md"], "born"))

if __name__ == "__main__":
    unittest.main()
