# Repository governance

`repository-policy.json` is the single local desired-state owner. `rulesets/main.json` is the GitHub API payload for the default-branch ruleset.

The target state:

- repository is marked as a template;
- `main` is protected by an active ruleset with **no bypass actors**;
- direct updates must arrive through pull requests;
- at least one approval is required;
- stale approvals are dismissed;
- the last reviewable push must be approved by someone else;
- review threads must be resolved;
- unattributed automated changes require extra human review;
- force pushes and deletion are blocked;
- history stays linear;
- the `foundation` check must pass;
- squash and rebase are allowed; merge commits are disabled;
- merged branches are deleted automatically.

## Natural-owner rule

If future repositories live under a GitHub organization that can own these rules centrally, prefer an **organization ruleset/provisioner** instead of running a copy of governance logic in every repository. This repository keeps a per-repo desired-state fallback because GitHub template copies do not themselves propagate repository rulesets/settings.

## Apply/check

`bootstrap/github_repo.py` uses the GitHub REST API with a token from `GH_TOKEN` or `GITHUB_TOKEN`.

Check only:

```bash
GH_TOKEN=... python3 bootstrap/github_repo.py --repo OWNER/REPO --check
```

Converge remote settings and ruleset:

```bash
GH_TOKEN=... python3 bootstrap/github_repo.py --repo OWNER/REPO --apply
```

Applying repository settings/rulesets requires a token with repository administration write permission. The script never stores the token.
