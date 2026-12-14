#!/usr/bin/env python3
from __future__ import annotations

from collections import Counter
import re
from typing import Any


USES_LINE = re.compile(
    r"^\s*(?:-\s*)?uses:\s+([^@\s]+)@([^\s#]+)(?:\s+#.*)?$"
)


def is_trusted_dependabot_pr(
    event: dict[str, Any],
    branch: str,
    policy: dict[str, Any],
) -> bool:
    config = policy.get("automation", {}).get("dependabot", {})
    pr = event.get("pull_request", {})
    user = pr.get("user") or {}
    head = pr.get("head") or {}
    head_repo = head.get("repo") or {}
    event_repo = event.get("repository") or {}

    expected_login = config.get("actor_login")
    expected_id = config.get("actor_id")
    expected_type = config.get("actor_type")
    head_prefix = config.get("head_prefix")

    if not all((expected_login, expected_id, expected_type, head_prefix)):
        return False

    return (
        user.get("login") == expected_login
        and user.get("id") == expected_id
        and user.get("type") == expected_type
        and head.get("ref") == branch
        and branch.startswith(head_prefix)
        and bool(event_repo.get("full_name"))
        and head_repo.get("full_name") == event_repo.get("full_name")
    )


def validate_pr_metadata(
    event: dict[str, Any],
    branch: str,
    policy: dict[str, Any],
) -> list[str]:
    errors: list[str] = []
    workflow = policy["workflow"]

    if branch and re.fullmatch(workflow["branch_pattern"], branch) is None:
        errors.append(f"branch name does not match policy: {branch}")

    pr = event.get("pull_request", {})
    title = pr.get("title", "")
    body = pr.get("body") or ""

    if re.fullmatch(workflow["pr_title_pattern"], title) is None:
        errors.append(f"PR title is not conventional: {title!r}")

    trusted_dependabot = is_trusted_dependabot_pr(event, branch, policy)
    allow_generated_body = (
        trusted_dependabot
        and policy.get("automation", {})
        .get("dependabot", {})
        .get("allow_generated_pr_body") is True
    )

    if not allow_generated_body:
        for section in workflow["required_pr_sections"]:
            if re.search(
                rf"^##\s+{re.escape(section)}\s*$",
                body,
                flags=re.I | re.M,
            ) is None:
                errors.append(f"PR body missing required section: {section}")

    return errors


def is_mechanical_workflow_uses_diff(
    changed_files: list[str],
    diff_text: str,
    allowed_path_patterns: list[str],
) -> bool:
    if not changed_files or not allowed_path_patterns:
        return False

    compiled = [re.compile(pattern) for pattern in allowed_path_patterns]
    if any(
        not any(pattern.fullmatch(path) for pattern in compiled)
        for path in changed_files
    ):
        return False

    removed_targets: list[str] = []
    added_targets: list[str] = []

    for line in diff_text.splitlines():
        if line.startswith(("+++", "---")):
            continue
        if not line.startswith(("+", "-")):
            continue

        match = USES_LINE.fullmatch(line[1:])
        if match is None:
            return False

        target = match.group(1)
        if line.startswith("-"):
            removed_targets.append(target)
        else:
            added_targets.append(target)

    return (
        bool(removed_targets)
        and bool(added_targets)
        and Counter(removed_targets) == Counter(added_targets)
    )
