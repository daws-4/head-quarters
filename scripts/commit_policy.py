#!/usr/bin/env python3
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
ATTRIBUTION_PATH = ROOT / ".agents" / "ATTRIBUTION.md"
REPO_POLICY_PATH = ROOT / "governance" / "repository-policy.json"
ZERO_SHA = "0" * 40

ROUTE = (
    "follow .agents/skills/compose-commits/SKILL.md -> "
    ".agents/skills/compose-commits/references/attribution.md -> "
    ".agents/ATTRIBUTION.md"
)

@dataclass(frozen=True)
class RegistryEntry:
    signature: str
    agent_id: str
    mailbox: str
    meaning: str

@dataclass(frozen=True)
class AttributionPolicy:
    state: str
    signature_required: bool
    model_required: bool
    coauthor_required: bool
    registry: dict[str, RegistryEntry]

def _frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    result: dict[str, str] = {}
    for raw in text[4:end].splitlines():
        if ":" not in raw:
            continue
        key, value = raw.split(":", 1)
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result

def _section(text: str, heading: str) -> str:
    marker = re.search(rf"(?m)^{re.escape(heading)}\s*$", text)
    if marker is None:
        return ""
    start = marker.end()
    next_heading = re.search(r"(?m)^##\s+", text[start:])
    end = start + next_heading.start() if next_heading else len(text)
    return text[start:end].strip()

def _bool(value: str | None) -> bool:
    return (value or "").strip().lower() in {"1", "true", "yes", "on"}

def load_attribution_policy(path: Path = ATTRIBUTION_PATH) -> AttributionPolicy:
    text = path.read_text(encoding="utf-8")
    meta = _frontmatter(text)
    registry: dict[str, RegistryEntry] = {}
    for line in _section(text, "## Registry").splitlines():
        if not line.strip().startswith("|") or "---" in line or "Signature" in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        signature, agent_id, mailbox, meaning = cells[:4]
        if signature and agent_id:
            registry[signature] = RegistryEntry(signature, agent_id, mailbox, meaning)
    return AttributionPolicy(
        state=meta.get("policy_state", ""),
        signature_required=_bool(meta.get("subject_signature_required")),
        model_required=_bool(meta.get("model_trailer_required")),
        coauthor_required=_bool(meta.get("coauthor_trailer_required")),
        registry=registry,
    )

def load_repo_policy() -> dict:
    return json.loads(REPO_POLICY_PATH.read_text(encoding="utf-8"))

def _message_parts(message: str) -> tuple[str, list[str], dict[str, list[str]]]:
    lines = message.rstrip("\n").splitlines()
    subject = lines[0].strip() if lines else ""
    body_lines = lines[1:] if len(lines) > 1 else []
    trailers: dict[str, list[str]] = {}
    for line in body_lines:
        match = re.match(r"^([A-Za-z][A-Za-z0-9-]*):\s*(.+?)\s*$", line)
        if match:
            trailers.setdefault(match.group(1), []).append(match.group(2))
    return subject, body_lines, trailers

def _semantic_body(body_lines: list[str]) -> str:
    content: list[str] = []
    trailer = re.compile(r"^[A-Za-z][A-Za-z0-9-]*:\s*.+$")
    for line in body_lines:
        stripped = line.strip()
        if not stripped:
            continue
        if trailer.match(stripped):
            continue
        content.append(stripped)
    return " ".join(content)

def validate_message(
    message: str,
    attribution: AttributionPolicy | None = None,
    repo_policy: dict | None = None,
) -> list[str]:
    attribution = attribution or load_attribution_policy()
    repo_policy = repo_policy or load_repo_policy()
    errors: list[str] = []
    subject, body_lines, trailers = _message_parts(message)

    types = repo_policy.get("commit", {}).get("types") or [
        "init", "feat", "fix", "docs", "refactor", "test", "chore",
        "ci", "build", "perf", "research", "decision", "evidence", "governance",
    ]
    type_alt = "|".join(re.escape(x) for x in types)
    match = re.fullmatch(
        rf"(?P<type>{type_alt})(?:\([a-z0-9._/-]+\))?!?:\s+(?P<signature>\S+)\s+(?P<intent>.+)",
        subject,
    )
    if match is None:
        errors.append(
            "subject must be Conventional Commit + registered signature + imperative intent"
        )
        return errors

    signature = match.group("signature")
    entry = attribution.registry.get(signature)
    if attribution.signature_required and entry is None:
        errors.append(f"unregistered subject signature: {signature!r}")

    if repo_policy.get("commit", {}).get("require_causal_body", True):
        semantic = _semantic_body(body_lines)
        if len(semantic) < 40:
            errors.append("commit body must preserve a meaningful causal explanation")

    required = repo_policy.get("commit", {}).get(
        "required_agent_trailers",
        ["Agent-ID", "Agent-Model", "Agent-Signature"],
    )
    for key in required:
        if len(trailers.get(key, [])) != 1:
            errors.append(f"expected exactly one {key} trailer")

    if attribution.coauthor_required and len(trailers.get("Co-authored-by", [])) != 1:
        errors.append("expected exactly one Co-authored-by model credit")

    agent_id = trailers.get("Agent-ID", [None])[0]
    model = trailers.get("Agent-Model", [None])[0]
    trailer_signature = trailers.get("Agent-Signature", [None])[0]

    if entry is not None and agent_id is not None and agent_id != entry.agent_id:
        errors.append(
            f"Agent-ID {agent_id!r} does not match signature {signature!r} registry owner {entry.agent_id!r}"
        )
    if trailer_signature is not None and trailer_signature != signature:
        errors.append(
            f"Agent-Signature {trailer_signature!r} does not match subject signature {signature!r}"
        )
    if attribution.model_required and (model is None or model.lower() in {"unknown", "tbd", "todo"}):
        errors.append("Agent-Model must contain the observed model identity, not a placeholder")

    if entry is not None and trailers.get("Co-authored-by"):
        credit = trailers["Co-authored-by"][0]
        mailbox_match = re.search(r"<([^<>]+)>\s*$", credit)
        mailbox = mailbox_match.group(1) if mailbox_match else ""
        if entry.mailbox and mailbox != entry.mailbox:
            errors.append(
                f"Co-authored-by mailbox {mailbox!r} does not match registry mailbox {entry.mailbox!r}"
            )

    return errors

def _git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()

def repository_identity() -> str:
    env = os.getenv("GITHUB_REPOSITORY", "").strip()
    if env:
        return env
    try:
        remote = _git("config", "--get", "remote.origin.url")
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""
    remote = remote.removesuffix(".git")
    match = re.search(r"github\.com[/:]([^/]+/[^/]+)$", remote)
    return match.group(1) if match else ""

def validate_policy_state(attribution: AttributionPolicy | None = None) -> list[str]:
    attribution = attribution or load_attribution_policy()
    identity = repository_identity()
    template = "daws-4/head-quarters"
    if attribution.state == "factory" and identity and identity != template:
        return [
            "generated child still carries the factory attribution policy; "
            "complete BIRTH-CERT.md and replace .agents/ATTRIBUTION.md before committing"
        ]
    return []

def _trusted_dependabot_event(repo_policy: dict) -> bool:
    if os.getenv("GITHUB_EVENT_NAME") != "pull_request":
        return False
    event_path = os.getenv("GITHUB_EVENT_PATH")
    if not event_path or not Path(event_path).exists():
        return False
    from pr_policy import is_trusted_dependabot_pr
    event = json.loads(Path(event_path).read_text(encoding="utf-8"))
    branch = os.getenv("GITHUB_HEAD_REF", "")
    return is_trusted_dependabot_pr(event, branch, repo_policy)

def _commits_for_range(base: str, head: str = "HEAD") -> list[str]:
    return [x for x in _git("rev-list", "--reverse", f"{base}..{head}").splitlines() if x]

def _message_for_commit(sha: str) -> str:
    return subprocess.check_output(
        ["git", "show", "-s", "--format=%B", sha], cwd=ROOT, text=True
    )

def validate_commits(commits: Iterable[str], allow_trusted_automation: bool = False) -> list[str]:
    attribution = load_attribution_policy()
    repo_policy = load_repo_policy()
    errors = validate_policy_state(attribution)
    if allow_trusted_automation and _trusted_dependabot_event(repo_policy):
        return errors
    for sha in commits:
        message = _message_for_commit(sha)
        for item in validate_message(message, attribution, repo_policy):
            errors.append(f"{sha[:12]}: {item}")
    return errors

def resolve_base(base_ref: str) -> str:
    for candidate in (f"origin/{base_ref}", base_ref):
        try:
            _git("rev-parse", "--verify", candidate)
            return candidate
        except subprocess.CalledProcessError:
            continue
    raise SystemExit(f"cannot resolve commit-policy base ref: {base_ref}")

def check_push(stdin: str) -> list[str]:
    commits: list[str] = []
    for line in stdin.splitlines():
        fields = line.split()
        if len(fields) != 4:
            continue
        _local_ref, local_sha, _remote_ref, remote_sha = fields
        if local_sha == ZERO_SHA:
            continue
        if remote_sha != ZERO_SHA:
            commits.extend(_commits_for_range(remote_sha, local_sha))
            continue
        try:
            base = _git("merge-base", local_sha, "origin/main")
            commits.extend(_commits_for_range(base, local_sha))
        except subprocess.CalledProcessError:
            commits.append(local_sha)
    return validate_commits(dict.fromkeys(commits))

def report(errors: list[str]) -> int:
    if not errors:
        print("COMMIT POLICY: PASS")
        return 0
    print("COMMIT POLICY: FAIL", file=sys.stderr)
    for item in errors:
        print(f"- {item}", file=sys.stderr)
    print(f"- {ROUTE}", file=sys.stderr)
    return 1

def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)

    message = sub.add_parser("check-message")
    message.add_argument("path")

    commit_range = sub.add_parser("check-range")
    commit_range.add_argument("--base", required=True)
    commit_range.add_argument("--head", default="HEAD")
    commit_range.add_argument("--ci", action="store_true")

    sub.add_parser("check-push")
    sub.add_parser("check-policy")

    args = parser.parse_args()
    attribution = load_attribution_policy()

    if args.command == "check-message":
        text = Path(args.path).read_text(encoding="utf-8")
        return report(validate_policy_state(attribution) + validate_message(text, attribution))
    if args.command == "check-range":
        base = resolve_base(args.base)
        commits = _commits_for_range(base, args.head)
        return report(validate_commits(commits, allow_trusted_automation=args.ci))
    if args.command == "check-push":
        return report(check_push(sys.stdin.read()))
    return report(validate_policy_state(attribution))

if __name__ == "__main__":
    raise SystemExit(main())
