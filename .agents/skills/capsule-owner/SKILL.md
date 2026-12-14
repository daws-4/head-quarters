---
name: capsule-owner
description: >-
  Use whenever a bounded capsule is created, delegated, resumed, integrated, or
  returned to parent work. Keep continuity, authority, blockers, human attention,
  and the next move explicit; load delegation or REJOIN mechanics only when that
  mode is active.
metadata:
  title: Capsule owner
---

# Capsule owner

A **capsule** is the smallest independently verifiable unit that advances a parent outcome.

The **owner holds continuity**. The **specialist holds focus**. The **human steward holds consequential acceptance** unless that authority has explicitly moved.

## Test

Hide the originating conversation.

Can the capsule start from its own contract, and can the human understand in under a minute **what changed, what blocks, and what happens next**?

If not, the capsule is not ready.

## Route the mode

Use this file for the common capsule lifecycle. Load conditional mechanics only when they apply:

- **Delegating or spawning a specialist** → read [delegation.md](references/delegation.md) before ignition.
- **Replacing an earlier message / returning after a detour with `REJOIN`** → read [rejoin.md](references/rejoin.md).
- **Several independent capsules converge on one outcome** → use [integration-ledger](../integration-ledger/SKILL.md).
- **The capsule is a repository review slice** → add [capsule-mr](../capsule-mr/SKILL.md) and, when registration is needed, [forge-register](../forge-register/SKILL.md).

Use [next-mind](../next-mind/SKILL.md) for handoff/findability/proof, [principles-not-souvenirs](../principles-not-souvenirs/SKILL.md) for evidence admission, and [own-less](../own-less/SKILL.md) before creating a new surface.

Do not load a conditional reference “just in case.”

## Roles

### Owner

The owner:

- defines or reuses the parent ledger;
- chooses the next capsule and protects its boundary;
- prepares the exact specialist handoff before delegation;
- names authority, evidence, done conditions, return address, and blockers;
- verifies returns before trusting their interpretation;
- integrates results without silently promoting evidence into acceptance;
- advances automatically when authorized and unblocked;
- keeps the human channel limited to changed truth, blockers, next move, and real asks.

The owner does not outsource decomposition or integration judgment to the specialist.

### Specialist

The specialist executes **one capsule** within its stated authority. It does not silently widen the parent, open sibling capsules, promote evidence into policy, or take consequential authority it was not given.

### Human steward

Human attention is a scarce execution resource. Ask only when a real authority boundary, ambiguity, preference, risk, access grant, or acceptance decision requires it.

## WIP

Default to **one active capsule per owner/session**.

Parallelism must be justified by independence plus an explicit integration point. Do not open every known sibling merely because it exists.

## Capsule contract

Before execution, record the smallest contract that lets the next mind act:

- **Parent** — ledger or outcome this advances.
- **Capsule** — stable ID/title and kind.
- **Question / task** — one governing uncertainty or bounded job.
- **Outcome** — what becomes observably true.
- **Owner** — continuity/integration owner.
- **Specialist** — execution identity/surface, when delegated.
- **Authority** — what may and may not be decided or mutated.
- **Inputs** — direct links with reading semantics.
- **Boundaries** — what this capsule must not absorb.
- **Done when** — verifiable completion condition.
- **Return to** — direct link to the owning issue, ledger, artifact, or surface whenever addressable.
- **State** — execution state and, when relevant, acceptance state kept separate.

A completed execution is not automatically an accepted decision.

## Input links

Mark nontrivial inputs by obligation:

- **[MUST]** — required before acting; unavailable means blocked.
- **[WHEN:<condition>]** — required only when the condition becomes true.
- **[SHOULD]** — useful judgment context, not blocking.
- **[ANCHOR]** — provenance/deep context; do not read by default.

If a resource is addressable, make it a real direct link to the **most specific useful destination**. Prefer commit-pinned links when immutability matters. A bare issue number, SHA, filename, repo name, or naked URL is not enough when the reader is expected to navigate.

The label says **why to click**; the trailing reason says **what to extract**.

## Blockers

Never say only “waiting,” “blocked,” or “need user input.”

Use:

```text
BLOCKED BY — <exact missing fact, authority, access, artifact, capability, or dependency>
OWNER — <who or what can remove it>
UNBLOCK WHEN — <observable condition>
ON UNBLOCK — <exact action the capsule owner will take next>
```

If the execution surface itself is missing a capability, name the missing capability and the surface or human action that can supply it.

Once unblocked, continue without asking again unless a new authority boundary appears.

## Human gem

Default owner-to-human communication:

```text
NOW — <one changed truth that matters>
BLOCKED — <none | exact blocker>
NEXT — <what happens automatically next>
ASK — <omit unless a human decision/action is genuinely required>
ANCHORS — <omit unless one or two direct links earned immediate attention>
```

The durable source carries depth. The human channel carries **state change and agency**.

## Lifecycle

1. **Place** — identify the parent; create a new register only when no existing one owns the outcome.
2. **Choose** — select one capsule whose completion materially advances the parent.
3. **Contract** — record the minimal contract above.
4. **Ignite** — execute directly or, when delegating, load the delegation reference and spawn/handoff the specialist.
5. **Return** — retrieve the result and verify claimed evidence/artifacts.
6. **Integrate** — update the parent; keep evidence, proposal, acceptance, and observation distinct.
7. **Recompute** — remove assumptions, blockers, dependencies, or wording made obsolete by accepted work; resume from the earliest still-live boundary. Use the REJOIN reference when reconstructing an anchored human message.
8. **Gem** — surface only what changed, what blocks, what happens next, and any real ask.
9. **Advance** — if authorized and unblocked, start the next earned capsule; otherwise publish the blocker contract and stop.

## Not this

- A mega-prompt with the whole history “just in case.”
- Opening every known capsule to look organized.
- A specialist redefining the ledger that bounds it.
- Copying stable source material into chat instead of linking it.
- Links with no reading semantics or direct route.
- “Research completed” presented as “decision accepted.”
- Human status prose with no changed state, blocker, next move, or decision.
- Resuming from a stale checkpoint after accepted work changed the parent.
- Loading delegation or REJOIN detail when that mode is not active.
