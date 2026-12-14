---
kind: agent-attribution
schema_version: "1"
policy_state: factory
subject_signature_required: "true"
model_trailer_required: "true"
coauthor_trailer_required: "true"
---

# Agent attribution

This file is the **active attribution owner for maintenance of the canonical foundation factory**.

A generated child inherits this file only as bootstrap context. Birth must replace the factory policy with the user's accepted project policy before the child retires `BIRTH-CERT.md` or publishes its first persistent project commit.

## Subject signature

Required: yes

Meaning: registered logical agent identity/class.

Subject grammar: `type(scope): <signature> <imperative intent>`.

The canonical factory retains UKLOK's established **🦉** marker for AIPAL CODEX work and uses **✳️** for Claude Code work. A visible signature is a human scanning index; it does not replace machine-readable trailers.

## Identity semantics

- **Forge actor:** the authenticated account that publishes the Git object. For the current GitHub connector this is `aipal-agent`; it is transport identity, not proof of authorship.
- **Git author:** use the house-provided `GFA_*` author identity in a Git-capable surface. The GitHub connector cannot currently set this field; do not claim that it did.
- **Git committer:** use the house-provided `GFA_*` committer identity in a Git-capable surface. The GitHub connector cannot currently set this field; do not claim that it did.
- **Logical agent:** use the stable registered agent ID associated with the subject signature.
- **Model:** record the actual model/version/effort exposed by the current execution surface; never derive it from Git config or the forge actor.

In a Git-capable local clone of `daws-4/head-quarters`, the forge actor is the account that pushes (`daws-4`), and Claude Code commits keep the operator's own configured Git identity as author and committer. The agent is credited only through the trailers below and `Co-authored-by`, never by rewriting Git identities.

For ordinary factory maintenance, no `UKLOK-Session` trailer is required unless work is running inside a registered exchange session. Do not invent a session ID.

## Machine-readable trailers

Every human/agent factory-maintenance commit using a registered agent signature must contain:

- `Agent-ID: <registered logical agent ID>`
- `Agent-Model: <observed provider/model[/effort]>`
- `Agent-Signature: <registered signature>`
- `Co-authored-by: <actual model display> <registered model mailbox>`

When a registered exchange session exists, also preserve its accepted `UKLOK-Session` / `UKLOK-Agent` trailers as required by that session's protocol.

## Registry

| Signature | Agent ID | Co-author mailbox | Meaning |
| --- | --- | --- | --- |
| 🦉 | aipal-codex | aipal_codex@uklok.ai | AIPAL CODEX / OpenAI Codex-family execution |
| ✳️ | claude-code | noreply@anthropic.com | Claude Code / Anthropic Claude-family execution |

The model display remains run-specific. For `aipal-codex`, use `AIPAL CODEX (<short observed model + effort>)`; for `claude-code`, use `Claude <short observed model>` (for example `Claude Opus 5.5`). Do not freeze a model version in the registry.

Future factory agents must be registered here through the normal reviewed repository path before their first persistent commit. Reusing an existing signature for another logical agent is a collision and must fail validation.

## Capability gaps

The GitHub API execution surface used by this repository can create commit objects but does not expose explicit Git author/committer parameters.

Therefore, on that surface:

1. preserve the registered subject signature and machine-readable agent/model trailers;
2. record the real model, not the authenticated GitHub account;
3. do not claim Git author/committer compliance;
4. use the house `GFA_*` / `git fix-author` mechanism only from a Git-capable environment where it is actually available;
5. do not block an otherwise valid API-only factory commit solely because the API cannot set Git-object identities—the limitation must remain explicit.

A generated child must replace this capability rule during birth if its execution environment or desired identity semantics differ.
