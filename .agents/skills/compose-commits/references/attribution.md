# Agent attribution reference

Read this file when composing or publishing commits in a project where agents or models may contribute changes.

The goal is **measurable provenance without conflating identities**. Git hosting accounts are often shared with automation, or a human's personal account may authenticate every operation. That should not erase which agent/model produced a change.

## Identity layers

Treat these as separate dimensions:

1. **Forge actor** — account/token that authenticates the API call or push.
2. **Git author** — semantic author recorded in the Git object according to project policy.
3. **Git committer** — identity that created/integrated the Git object according to project policy.
4. **Logical agent** — stable agent identity/role responsible for the change.
5. **Model** — actual model/version/effort when the execution surface exposes it.
6. **Signature** — compact human-visible marker in the commit subject.

None automatically determines another.

## Project-owned policy

The active concrete choices live in root-relative `.agents/ATTRIBUTION.md`. The canonical template carries a `policy_state: factory` UKLOK maintenance mapping; generated children inherit it only as birth evidence and must replace it with `policy_state: project` before their first persistent project commit. The active policy should define:

- whether a subject signature is required;
- what a signature represents (logical agent, model family, or another explicit class);
- the signature registry and collision rule;
- Git author and committer semantics;
- required machine-readable trailers;
- whether `Co-authored-by` is used and how valid identities/mailboxes are obtained;
- fallback behavior when the execution surface cannot set required Git object metadata.

Do not invent a signature, mailbox, session ID, author, or committer that the active policy has not defined.

## Executable enforcement

The natural executable owner is `scripts/commit_policy.py`.

- `.githooks/commit-msg` validates the proposed commit message at commit time when repository hooks are enabled.
- `.githooks/pre-push` validates commits being published from a shell clone.
- the required foundation PR test reuses the same module across the actual pull-request head range;
- `scripts/install_git_hooks.py` is the explicit local setup entrypoint for a git-capable clone.

Failures route back to this reference, `compose-commits`, and the active `.agents/ATTRIBUTION.md` rather than duplicating attribution rules in each caller.

## Recommended observable shape

When the project chooses per-agent visible attribution, a commit can expose both glanceable and structured identity:

```text
type(scope): <signature> <imperative intent>

<Causal body: why this exists, what became true, limits/proof.>

Agent-ID: <stable-logical-agent-id>
Agent-Model: <provider/model[/effort] | unavailable>
Agent-Signature: <signature>
```

`Agent-Session` may be added when a stable session/run identifier actually exists and is useful. Do not invent one.

A standard `Co-authored-by` trailer may be added when the project has a valid, intentional identity/mailbox mapping. It is **additional credit**, not a replacement for explicit agent/model provenance or Git object author/committer fields.

## Signature discipline

The signature is deliberately cheap cognition: a reader scanning `git log --oneline` should be able to distinguish contributors without opening every commit.

Prefer a compact stable token such as an emoji. The project decides its meaning.

- Reuse the same signature for the same registered logical identity/class.
- Do not silently reuse a signature for a different identity.
- If a new agent is not in the registry, register it through the project's normal authority/review path before its first persistent commit.
- If the project intentionally uses one shared AI marker, preserve exact model/agent identity in trailers so measurement remains possible.

## Capability boundary

Some execution surfaces cannot control Git author/committer fields even though they can create commits.

If required metadata cannot be set:

1. state the limitation;
2. do not claim compliant author/committer attribution;
3. use only the signature/trailers the accepted project policy permits as a fallback;
4. move publication to a capable surface when the policy says Git-object identity is mandatory.

A successful commit write is not proof that attribution requirements were satisfied.

## Verification

Before publication, inspect the resulting commit(s), not merely the inputs:

- subject signature matches the registered identity/class;
- required trailers are present and truthful;
- model identity is observed, not guessed;
- author and committer match project policy when the surface can set them;
- forge actor is not being mistaken for any of the above.

The purpose is a history that remains useful for both human retrieval and later longitudinal analysis.
