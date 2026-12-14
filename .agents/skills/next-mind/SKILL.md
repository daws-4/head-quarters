---
name: next-mind
description: >-
  Use whenever naming, placing, handing off, or claiming any work is complete —
  the next reader has no context and must be able to find, act, and trust proof.
metadata:
  title: Next mind
---
# Next mind

The next reader has none of your context. That reader is often you.

## Test

Could a stranger **find it, understand what it is for, know what to do next, and verify the claim** without asking the author what they meant?

If they have to reconstruct navigation, grouping, intent, authority, or proof, the design is unfinished.

This is not a final-document check. Apply it while choosing names, paths, hierarchy, interfaces, defaults, outputs, and failure surfaces. Every one of those choices can either preserve context for the next mind or force it to reconstruct context later.

## Structure is an index

A next mind should gain orientation **before opening the detailed content**.

Placement, grouping and order are part of the interface:

- colocate things whose meaning depends on the same cause, checkpoint, decision, object, or lifecycle;
- separate things that have different owners or lifetimes even when they were produced by the same task;
- use hierarchy when a parent/child relationship carries meaning that filenames alone would force the reader to reconstruct;
- preserve ordering when sequence changes interpretation;
- keep a direct index or return path when evidence is intentionally distributed across natural owners.

The goal is not a decorative directory tree. The test is whether the structure removes a question the reader would otherwise have to ask.

When many callers must remember the same placement or correlation rule, prefer changing the natural owner's interface/default so the rule happens automatically. **Spend the cognitive load once at write/design time instead of charging every later reader or caller.**

"Don't make me think" is therefore an operational constraint: the system should reveal the next useful distinction progressively, not merely explain a confusing structure with better prose.

## Handoff focus

For delegated work, the receiving mind should be able to act after reading the capsule and its linked contract.

State, in this order:

1. **Outcome** — what must become true.
2. **Essential inputs** — only what materially changes execution.
3. **Authority and boundaries** — what may be decided or changed here.
4. **Proof** — what observation establishes completion.
5. **Return address** — where the result goes.

Keep the originating conversation's reasoning in a linked evidence record only when it changes the task. A complete backstory is not a better handoff.

A manifest, issue, decision record, or runbook identifies the work; it is not a second essay about how the task arose. Hide the originating conversation: can the next mind still begin?

## Recovery vs continuity

Not every next mind is context-free.

- **Recovery** — a new environment lacks the needed state. Give it the smallest self-contained contract and direct anchors required to act.
- **Continuity** — the receiving mind/session/environment already owns the relevant context. Give it the **delta**: what changed its assumptions, authority, or next action.

Do not replay knowledge merely because it was expensive to establish.

Before repeating context, ask:

1. Can the receiver retrieve or already observe this from its environment?
2. Has this information changed since the last shared state?
3. Would repeating it change the receiver's next action or judgment?

If the answers are yes / no / no, omit it.

For continuity, transmit the changed state rather than replaying how it was discovered. Accepted infrastructure can remain discoverable in its owning environment instead of being retold.

## Prove the real claim

Placement, naming, local register, and verification are one move: **spend cognitive load once at write time, not on every later visit**.

A proxy is not the outcome.

- Research: “20 sources reviewed” is not “the governing uncertainty is resolved.”
- Decision: “recommendation written” is not “the authorized steward accepted it.”
- Operations: “request sent” is not “the external system changed.”
- Governance: “policy file exists” is not “the authority boundary is understood and exercised.”
- Software: CI green is not “the user-visible failure is fixed.”

Proof should touch the claim the human or parent ledger actually cares about.

## Placement follows the local register

Do not invent a new drawer because this task feels special. Read how the current system already stores the same kind of thing.

First look for the natural grouping already present. If the current owner repeatedly emits a flat or ambiguous surface that every consumer must reorganize mentally, improve that owner rather than teaching each consumer a private navigation ritual.

Examples:

- Put durable research evidence where other investigations live, not in a chat transcript.
- Put an accepted decision in the decision register, not buried inside the analysis that proposed it.
- Put an operational state change in the system of record, not only in a status message.
- Put source code where the repository's structure already teaches readers to look.

The path, title, or link should answer what the thing is and why a reader should open it.

## Not this

- A handoff that requires the old chat to make sense.
- “Done” supported only by an activity count or proxy.
- A new naming/placement dialect beside an existing one.
- A raw identifier when a direct navigable destination exists.
- Freezing one project's folder names or ceremonies as universal law.
- Treating a continuing mind like a context-free recovery and replaying the whole setup.

Read the environment in front of you. Preserve the principle; adapt the surface.
