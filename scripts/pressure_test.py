#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

from birth_state import validate_birth_state

ROOT = Path(__file__).resolve().parents[1]

def has(text: str, needle: str) -> bool:
    return needle.lower() in text.lower()

def main() -> int:
    policy = json.loads((ROOT / "governance/repository-policy.json").read_text(encoding="utf-8"))
    rules = json.loads((ROOT / "governance/rulesets/main.json").read_text(encoding="utf-8"))
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    foundation = (ROOT / "FOUNDATION.md").read_text(encoding="utf-8")
    bootstrap = (ROOT / "bootstrap/github_repo.py").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/foundation.yml").read_text(encoding="utf-8")
    birth_state, birth_errors = validate_birth_state(ROOT)
    birth_path = ROOT / "BIRTH-CERT.md"
    birth = birth_path.read_text(encoding="utf-8") if birth_path.exists() else ""
    attribution = (ROOT / ".agents/ATTRIBUTION.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    rule_types = {r["type"] for r in rules["rules"]}
    pr = next(r["parameters"] for r in rules["rules"] if r["type"] == "pull_request")
    status = next(r["parameters"] for r in rules["rules"] if r["type"] == "required_status_checks")

    tests = {
        "idempotent": (
            has(bootstrap, "upsert_ruleset")
            and has(bootstrap, "--check")
            and rules["bypass_actors"] == []
        ),
        "resilient": (
            {"deletion", "non_fast_forward", "pull_request", "required_status_checks"} <= rule_types
            and pr["dismiss_stale_reviews_on_push"]
            and pr["require_last_push_approval"]
            and pr["required_review_thread_resolution"]
        ),
        "self_contained": (
            has(workflow, "python3 scripts/verify_foundation.py")
            and has(workflow, "python3 scripts/pressure_test.py")
            and "requests" not in bootstrap
        ),
        "scalable": (
            has(agents, "bounded capsules")
            and has(agents, "natural owner")
            and (ROOT / ".agents/skills/integration-ledger/SKILL.md").exists()
        ),
        "reliable": (
            policy["branch"]["required_status_check"] in
            [x["context"] for x in status["required_status_checks"]]
            and pr["required_approving_review_count"] >= 1
            and has(agents, "Prove the real claim")
        ),
        "context_aware": (
            has(agents, "Transmit the right context")
            and has(foundation, "Recovery")
            and has(foundation, "continuity")
            and (ROOT / ".agents/skills/next-mind/SKILL.md").exists()
        ),
        "relevant_space": (
            has(agents, "Widen before inventing")
            and has(foundation, "Relevant space before invention")
            and has((ROOT / ".agents/skills/own-less/SKILL.md").read_text(encoding="utf-8"), "Search the environment")
        ),
        "ownership_first_engineering": (
            has(agents, "Shape software from ownership before code")
            and has(foundation, "Ownership-first engineering")
            and has((ROOT / ".agents/skills/ownership-first-engineering/SKILL.md").read_text(encoding="utf-8"), "Construction mode")
            and has((ROOT / ".agents/skills/ownership-first-engineering/SKILL.md").read_text(encoding="utf-8"), "Recovery mode")
            and has((ROOT / ".agents/skills/ownership-first-engineering/references/refactoring.md").read_text(encoding="utf-8"), "Characterize behavior before moving it")
            and has((ROOT / ".agents/skills/own-less/SKILL.md").read_text(encoding="utf-8"), "Intrinsic vs contextual ownership")
        ),
        "lean_reentry": (
            has(agents, "Prompt entrypoint and re-entry")
            and has(agents, "REJOIN")
            and (ROOT / ".agents/skills/capsule-owner/references/rejoin.md").exists()
            and has((ROOT / ".agents/skills/capsule-owner/SKILL.md").read_text(encoding="utf-8"), "Route the mode")
        ),
        "semantic_history": (
            has(foundation, "Git history as semantic index")
            and has(agents, "Git history is semantic memory")
            and has((ROOT / ".agents/skills/compose-commits/SKILL.md").read_text(encoding="utf-8"), "commit is a retrieval unit")
        ),
        "attribution_observability": (
            has(foundation, "Attribution as observability")
            and has(agents, "Attribution is observability")
            and (
                has(birth, ".agents/ATTRIBUTION.md")
                if birth
                else (
                    has(attribution, "Agent-ID")
                    and has(attribution, "Agent-Model")
                    and has(attribution, "Agent-Signature")
                )
            )
            and has((ROOT / ".agents/skills/compose-commits/references/attribution.md").read_text(encoding="utf-8"), "Agent-ID")
            and has((ROOT / ".agents/skills/compose-commits/references/attribution.md").read_text(encoding="utf-8"), "Agent-Model")
            and has((ROOT / ".agents/skills/compose-commits/references/attribution.md").read_text(encoding="utf-8"), "Agent-Signature")
        ),
        "abstraction_fidelity": (
            has(foundation, "Behavior-preserving abstraction")
            and has(agents, "Abstraction must preserve behavior")
            and has((ROOT / ".agents/skills/skill-refiner/SKILL.md").read_text(encoding="utf-8"), "coherence pass")
        ),
        "one_shot_initialization": (
            birth_state in {"ready", "born"}
            and not birth_errors
            and has(foundation, "Ephemeral initialization")
        ),
        "navigable_landing": (
            has(foundation, "README as landing projection")
            and has(agents, "README is the landing projection")
            and (
                (
                    has(birth, "## Navigate")
                    and has(birth, "## Start here")
                )
                if birth
                else (
                    has(readme, "## Navigate")
                    and has(readme, "## Start here")
                )
            )
        ),
        "auditable": (
            (ROOT / "PROVENANCE.md").exists()
            and (ROOT / "CHANGELOG.md").exists()
            and (ROOT / "FOUNDATION_VERSION").exists()
        ),
        "reversible": (
            has((ROOT / ".github/pull_request_template.md").read_text(encoding="utf-8"), "Rollback")
            and "required_linear_history" in rule_types
        ),
        "self_coherent": (
            has(foundation, "implemented")
            and has(foundation, "justified")
            and has(foundation, "routed")
        ),
    }

    failed = [name for name, ok in tests.items() if not ok]
    for name, ok in tests.items():
        print(f"{name}: {'PASS' if ok else 'FAIL'}")

    verify = subprocess.run([sys.executable, str(ROOT / "scripts/verify_foundation.py")], cwd=ROOT)
    if verify.returncode != 0:
        failed.append("foundation_verifier")

    if failed:
        print("PRESSURE TEST: FAIL")
        print("failed:", ", ".join(sorted(set(failed))))
        return 1

    print("PRESSURE TEST: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
