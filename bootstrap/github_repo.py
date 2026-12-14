#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.github.com"
API_VERSION = "2026-03-10"

def load_json(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))

class GitHub:
    def __init__(self, token: str):
        self.token = token

    def request(self, method: str, path: str, body=None):
        data = None if body is None else json.dumps(body).encode("utf-8")
        req = urllib.request.Request(
            API + path,
            data=data,
            method=method,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self.token}",
                "X-GitHub-Api-Version": API_VERSION,
                "User-Agent": "ai-exchange-foundation-bootstrap",
                "Content-Type": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req) as response:
                raw = response.read()
                return response.status, json.loads(raw) if raw else None
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                payload = json.loads(raw)
            except json.JSONDecodeError:
                payload = {"message": raw}
            raise RuntimeError(f"GitHub {method} {path} failed: {exc.code} {payload}") from exc

def desired_repo_patch(policy: dict) -> dict:
    repo = policy["repository"]
    return {
        "is_template": repo["is_template"],
        "allow_squash_merge": repo["allow_squash_merge"],
        "allow_rebase_merge": repo["allow_rebase_merge"],
        "allow_merge_commit": repo["allow_merge_commit"],
        "allow_auto_merge": repo["allow_auto_merge"],
        "delete_branch_on_merge": repo["delete_branch_on_merge"],
        "allow_update_branch": repo["allow_update_branch"],
    }

def repo_drift(remote: dict, desired: dict) -> dict:
    return {k: v for k, v in desired.items() if remote.get(k) != v}

def normalize_ruleset(value: dict) -> dict:
    # Compare only desired-state fields. GitHub adds IDs, links, source metadata, timestamps, etc.
    return {
        "name": value.get("name"),
        "target": value.get("target"),
        "enforcement": value.get("enforcement"),
        "bypass_actors": value.get("bypass_actors", []),
        "conditions": value.get("conditions"),
        "rules": value.get("rules"),
    }

def find_ruleset(items: list[dict], name: str):
    return next((item for item in items if item.get("name") == name), None)

def get_ruleset_full(gh: GitHub, owner: str, repo: str, ruleset_id: int) -> dict:
    _, data = gh.request("GET", f"/repos/{owner}/{repo}/rulesets/{ruleset_id}")
    return data

def upsert_ruleset(gh: GitHub, owner: str, repo: str, desired: dict, apply: bool) -> tuple[bool, str]:
    _, items = gh.request("GET", f"/repos/{owner}/{repo}/rulesets?includes_parents=false")
    match = find_ruleset(items, desired["name"])
    if match is None:
        if apply:
            gh.request("POST", f"/repos/{owner}/{repo}/rulesets", desired)
            return True, "created ruleset"
        return True, "ruleset missing"

    full = get_ruleset_full(gh, owner, repo, match["id"])
    if normalize_ruleset(full) != normalize_ruleset(desired):
        if apply:
            gh.request("PUT", f"/repos/{owner}/{repo}/rulesets/{match['id']}", desired)
            return True, "updated ruleset"
        return True, "ruleset drift"

    return False, "ruleset converged"

def check_or_apply(repo_full: str, apply: bool) -> int:
    token = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    if not token:
        print("BLOCKED BY — GH_TOKEN or GITHUB_TOKEN")
        print("OWNER — a GitHub credential with access to the target repository")
        print("UNBLOCK WHEN — the token is available in the environment")
        print("ON UNBLOCK — rerun this command; no token is written to disk")
        return 2

    try:
        owner, repo = repo_full.split("/", 1)
    except ValueError:
        print("--repo must be OWNER/REPO", file=sys.stderr)
        return 2

    gh = GitHub(token)
    policy = load_json("governance/repository-policy.json")
    ruleset = load_json("governance/rulesets/main.json")

    try:
        _, remote = gh.request("GET", f"/repos/{owner}/{repo}")
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        print("If the repository exists but is private, ensure the token/app is installed for its owner.")
        return 2

    desired_patch = desired_repo_patch(policy)
    drift = repo_drift(remote, desired_patch)
    changed = False

    if drift:
        if apply:
            gh.request("PATCH", f"/repos/{owner}/{repo}", desired_patch)
            print("repository settings: updated")
            changed = True
        else:
            print("repository settings: DRIFT")
            for key, value in drift.items():
                print(f"  - {key}: remote={remote.get(key)!r} desired={value!r}")
    else:
        print("repository settings: converged")

    try:
        rs_changed, message = upsert_ruleset(gh, owner, repo, ruleset, apply)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        print("Applying/updating rulesets requires repository Administration write permission.")
        return 2

    print(f"default-branch ruleset: {message}")
    changed = changed or rs_changed

    if apply:
        # Verify after convergence.
        _, remote2 = gh.request("GET", f"/repos/{owner}/{repo}")
        drift2 = repo_drift(remote2, desired_patch)
        _, items2 = gh.request("GET", f"/repos/{owner}/{repo}/rulesets?includes_parents=false")
        match2 = find_ruleset(items2, ruleset["name"])
        rs_ok = False
        if match2 is not None:
            full2 = get_ruleset_full(gh, owner, repo, match2["id"])
            rs_ok = normalize_ruleset(full2) == normalize_ruleset(ruleset)
        if drift2 or not rs_ok:
            print("REMOTE GOVERNANCE: FAIL")
            return 1
        print("REMOTE GOVERNANCE: PASS")
        return 0

    if drift or rs_changed:
        print("REMOTE GOVERNANCE: DRIFT")
        return 1

    print("REMOTE GOVERNANCE: PASS")
    return 0

def main() -> int:
    parser = argparse.ArgumentParser(description="Idempotently check/apply GitHub repository governance desired state.")
    parser.add_argument("--repo", required=True, help="OWNER/REPO")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Read-only drift check")
    mode.add_argument("--apply", action="store_true", help="Converge repository settings and ruleset")
    args = parser.parse_args()
    return check_or_apply(args.repo, apply=args.apply)

if __name__ == "__main__":
    raise SystemExit(main())
