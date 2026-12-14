# Contributing

After repository bootstrap, all changes follow issue → branch → pull request.

## Branch

Use:

```text
type/<issue>-<slug>
```

Examples:

```text
feat/123-add-export
research/41-compare-options
governance/7-harden-rules
```

Automation branches such as `dependabot/*` are accepted.

## Pull request contract

A pull request must make these reviewable:

- **Outcome** — what becomes true.
- **Evidence** — observations and direct sources.
- **Authority** — who can accept the consequential state.
- **Pressure** — the decision-changing test, or why the change is too cheap/reversible to justify one.
- **Proof** — what verifies the real claim.
- **Rollback** — how to reverse or contain failure.

Foundation/governance changes also require a `FOUNDATION_VERSION` bump and `CHANGELOG.md` update.

## Merge

The desired repository governance permits only linear merge methods and requires review plus the `foundation` check. Do not weaken governance to merge a change.
