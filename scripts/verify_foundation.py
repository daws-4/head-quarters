#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

from birth_state import classify_birth_state, is_birth_retirement, validate_birth_state
from pr_policy import (
    is_mechanical_workflow_uses_diff,
    is_trusted_dependabot_pr,
    validate_pr_metadata,
)

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_SKILLS = {
    "principles-not-souvenirs",
    "pressure-test",
    "next-mind",
    "own-less",
    "ownership-first-engineering",
    "capsule-owner",
    "integration-ledger",
    "elicitation-ledger",
    "skill-refiner",
    "forge-register",
    "capsule-mr",
    "compose-commits",
}

REQUIRED_PATHS = [
    "README.md",
    "AGENTS.md",
    "FOUNDATION.md",
    "FOUNDATION_VERSION",
    "CHANGELOG.md",
    "foundation/invariants.json",
    "foundation/PRESSURE_MATRIX.md",
    "foundation/COVERAGE.md",
    "governance/repository-policy.json",
    "governance/rulesets/main.json",
    ".github/workflows/foundation.yml",
    ".github/pull_request_template.md",
    "bootstrap/github_repo.py",
    "scripts/birth_state.py",
    "scripts/pr_policy.py",
    "scripts/pressure_test.py",
    ".agents/skills/capsule-owner/references/delegation.md",
    ".agents/skills/ownership-first-engineering/references/refactoring.md",
    ".agents/skills/capsule-owner/references/rejoin.md",
    ".agents/skills/compose-commits/references/attribution.md",
    ".agents/skills/elicitation-ledger/references/record.schema.json",
    ".agents/skills/elicitation-ledger/references/manifest.schema.json",
    ".agents/skills/skill-refiner/agents/openai.yaml",
]

SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)

def fail(errors: list[str], message: str) -> None:
    errors.append(message)

def load_json(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))

def resolve_git_base(base_ref: str) -> str | None:
    for base in (f"origin/{base_ref}", base_ref):
        probe = subprocess.run(
            ["git", "rev-parse", "--verify", base],
            cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL
        )
        if probe.returncode == 0:
            return base
    return None

def git_changed_files(base_ref: str) -> list[str]:
    base = resolve_git_base(base_ref)
    if base is None:
        return []
    out = subprocess.check_output(
        ["git", "diff", "--name-only", f"{base}...HEAD"],
        cwd=ROOT, text=True
    )
    return [line.strip() for line in out.splitlines() if line.strip()]

def git_diff_text(base_ref: str) -> str:
    base = resolve_git_base(base_ref)
    if base is None:
        return ""
    return subprocess.check_output(
        ["git", "diff", "--unified=0", f"{base}...HEAD"],
        cwd=ROOT, text=True
    )

def is_foundation_change(path: str, prefixes: list[str]) -> bool:
    for item in prefixes:
        if item.endswith("/") and path.startswith(item):
            return True
        if path == item:
            return True
    return False

def validate_local() -> list[str]:
    errors: list[str] = []

    for rel in REQUIRED_PATHS:
        if not (ROOT / rel).exists():
            fail(errors, f"missing required path: {rel}")

    version = (ROOT / "FOUNDATION_VERSION").read_text(encoding="utf-8").strip()
    if not SEMVER.match(version):
        fail(errors, f"FOUNDATION_VERSION is not valid SemVer: {version!r}")

    inv = load_json("foundation/invariants.json")
    if inv.get("foundation_version") != version:
        fail(errors, "foundation/invariants.json foundation_version does not match FOUNDATION_VERSION")
    ids = [item.get("id") for item in inv.get("invariants", [])]
    if len(ids) != len(set(ids)):
        fail(errors, "foundation invariant IDs must be unique")
    if len(ids) < 10:
        fail(errors, "foundation invariant registry is unexpectedly small")
    for item in inv.get("invariants", []):
        if not item.get("statement") or not item.get("test"):
            fail(errors, f"invariant missing statement/test: {item.get('id')}")

    policy = load_json("governance/repository-policy.json")
    if policy.get("foundation_version") != version:
        fail(errors, "repository policy foundation_version does not match FOUNDATION_VERSION")

    ruleset = load_json("governance/rulesets/main.json")
    branch_policy = policy["branch"]
    if ruleset.get("name") != branch_policy["ruleset_name"]:
        fail(errors, "ruleset name does not match policy")
    if ruleset.get("enforcement") != "active":
        fail(errors, "default-branch ruleset must be active")
    if ruleset.get("bypass_actors") != []:
        fail(errors, "default-branch ruleset must not define bypass actors")
    includes = ruleset.get("conditions", {}).get("ref_name", {}).get("include", [])
    if "~DEFAULT_BRANCH" not in includes:
        fail(errors, "ruleset must target ~DEFAULT_BRANCH")

    rule_map = {r.get("type"): r for r in ruleset.get("rules", [])}
    for required_type in ("deletion", "non_fast_forward", "required_linear_history", "pull_request", "required_status_checks"):
        if required_type not in rule_map:
            fail(errors, f"ruleset missing rule: {required_type}")

    pr = rule_map.get("pull_request", {}).get("parameters", {})
    expected_pairs = {
        "required_approving_review_count": branch_policy["required_approvals"],
        "dismiss_stale_reviews_on_push": branch_policy["dismiss_stale_reviews"],
        "require_last_push_approval": branch_policy["require_last_push_approval"],
        "required_review_thread_resolution": branch_policy["require_review_thread_resolution"],
        "require_extra_approval_for_unattributed_changes": branch_policy["require_extra_approval_for_unattributed_changes"],
    }
    for key, expected in expected_pairs.items():
        if pr.get(key) != expected:
            fail(errors, f"pull_request ruleset parameter {key} != policy")
    if sorted(pr.get("allowed_merge_methods", [])) != sorted(branch_policy["allowed_merge_methods"]):
        fail(errors, "allowed merge methods do not match policy")

    status = rule_map.get("required_status_checks", {}).get("parameters", {})
    contexts = [x.get("context") for x in status.get("required_status_checks", [])]
    if branch_policy["required_status_check"] not in contexts:
        fail(errors, "required foundation status check is missing from ruleset")
    if status.get("strict_required_status_checks_policy") is not True:
        fail(errors, "required status checks must be strict/up-to-date")

    skills_dir = ROOT / ".agents" / "skills"
    found = {p.parent.name for p in skills_dir.glob("*/SKILL.md")}
    if found != REQUIRED_SKILLS:
        fail(errors, f"skill set mismatch; expected {sorted(REQUIRED_SKILLS)}, found {sorted(found)}")
    if (ROOT / "skills").exists() or (ROOT / ".cursor" / "skills").exists():
        fail(errors, "duplicate skill catalog detected; .agents/skills is the single owner")

    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for skill in REQUIRED_SKILLS:
        if skill not in agents:
            fail(errors, f"AGENTS.md does not route to skill: {skill}")

    for marker in (
        "Prompt entrypoint and re-entry",
        "REJOIN",
        "Widen before inventing",
        "Git history is semantic memory",
        "Attribution is observability",
        "Abstraction must preserve behavior and observability",
        "Shape software from ownership before code",
    ):
        if marker not in agents:
            fail(errors, f"AGENTS.md missing operational mechanism: {marker}")

    birth_state, birth_errors = validate_birth_state(ROOT)
    for item in birth_errors:
        fail(errors, f"birth state: {item}")

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if f"## [{version}]" not in changelog:
        fail(errors, f"CHANGELOG.md has no entry for foundation version {version}")

    workflow = (ROOT / ".github" / "workflows" / "foundation.yml").read_text(encoding="utf-8")
    if "name: foundation" not in workflow or "python3 scripts/verify_foundation.py --ci" not in workflow:
        fail(errors, "foundation workflow does not expose/run the expected foundation gate")

    # Validate relative Markdown links for local .md files under foundation-owned surfaces.
    md_roots = [ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "FOUNDATION.md", ROOT / ".agents" / "skills"]
    if (ROOT / "BIRTH-CERT.md").exists():
        md_roots.append(ROOT / "BIRTH-CERT.md")
    if (ROOT / "PROJECT.md").exists():
        md_roots.append(ROOT / "PROJECT.md")

    md_files: list[Path] = []
    for candidate in md_roots:
        if candidate.is_file():
            md_files.append(candidate)
        elif candidate.is_dir():
            md_files.extend(candidate.rglob("*.md"))
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    fenced_re = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$|^\s*~~~[^\n]*\n.*?^\s*~~~\s*$")
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        navigable_text = fenced_re.sub("", text)
        for raw in link_re.findall(navigable_text):
            target = raw.split("#", 1)[0].strip()
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            target = unquote(target)
            resolved = (md.parent / target).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                fail(errors, f"{md.relative_to(ROOT)} link escapes repository: {raw}")
                continue
            if not resolved.exists():
                fail(errors, f"{md.relative_to(ROOT)} has broken local link: {raw}")

    return errors

def validate_ci() -> list[str]:
    errors: list[str] = []
    policy = load_json("governance/repository-policy.json")
    event_name = os.getenv("GITHUB_EVENT_NAME", "")
    if event_name != "pull_request":
        return errors

    branch = os.getenv("GITHUB_HEAD_REF", "")
    event: dict = {}
    event_path = os.getenv("GITHUB_EVENT_PATH")
    if event_path and Path(event_path).exists():
        event = json.loads(Path(event_path).read_text(encoding="utf-8"))
        errors.extend(validate_pr_metadata(event, branch, policy))

    trusted_dependabot = bool(event) and is_trusted_dependabot_pr(
        event, branch, policy
    )

    base = os.getenv("GITHUB_BASE_REF", "")
    changed = git_changed_files(base) if base else []
    if changed:
        state = classify_birth_state(ROOT)
        birth_retirement = is_birth_retirement(changed, state)
        foundation_changed = any(
            is_foundation_change(p, policy["foundation_change_paths"])
            for p in changed
        )

        dependabot_config = policy.get("automation", {}).get("dependabot", {})
        mechanical_dependabot_refresh = (
            trusted_dependabot
            and dependabot_config.get("allow_mechanical_workflow_uses_semver_exemption") is True
            and is_mechanical_workflow_uses_diff(
                changed,
                git_diff_text(base),
                dependabot_config.get(
                    "mechanical_semver_exempt_path_patterns", []
                ),
            )
        )

        if (
            foundation_changed
            and not birth_retirement
            and not mechanical_dependabot_refresh
        ):
            if "FOUNDATION_VERSION" not in changed:
                fail(errors, "foundation/governance changed without FOUNDATION_VERSION change")
            if "CHANGELOG.md" not in changed:
                fail(errors, "foundation/governance changed without CHANGELOG.md change")

    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ci", action="store_true")
    args = parser.parse_args()

    errors = validate_local()
    if args.ci:
        errors.extend(validate_ci())

    if errors:
        print("FOUNDATION CHECK: FAIL")
        for item in errors:
            print(f"- {item}")
        return 1

    state = classify_birth_state(ROOT)
    print(f"BIRTH STATE: {state}")
    print("FOUNDATION CHECK: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
