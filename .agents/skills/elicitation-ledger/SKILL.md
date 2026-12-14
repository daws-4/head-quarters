---
name: elicitation-ledger
description: >-
  Use when successive questions intentionally uncover a durable decision,
  principle, boundary, requirement, or strategy. Preserve replayable source
  evidence before advancing, keep interpretation/authority separate, and
  maintain one reviewable manifest for the elicitation corpus.
metadata:
  title: Elicitation ledger
---

# Elicitation ledger

Elicitation is **live evidence production**.

> **Capture before asking the next discriminating question.**

The goal is not a transcript. It is the smallest replayable evidence corpus that lets a later mind derive a different interpretation without inventing missing source.

Use [principles-not-souvenirs](../principles-not-souvenirs/SKILL.md) for evidence admission, [own-less](../own-less/SKILL.md) for natural ownership, and [next-mind](../next-mind/SKILL.md) for findability/proof. Use [capsule-owner](../capsule-owner/SKILL.md) for blockers, delegation, and REJOIN mechanics rather than duplicating them here.

## Contract

The owning ledger/issue owns the inquiry and accepted state. The elicitation corpus owns replayable Q&A evidence.

When persisting or validating the corpus, read:

- [record schema](references/record.schema.json) — stable shape for one elicitation relation;
- [manifest schema](references/manifest.schema.json) — stable register for the corpus.

Those references own field mechanics. Do not restate their schema in issues, comments, or this skill.

Raw evidence never becomes policy merely because it was preserved, repeated, analyzed, or expensive to recover.

## Hot path

1. **Ask** — one governing discriminating question.
2. **Capture** — preserve exact prompt/response and provenance before advancing.
3. **Resolve bindings** — classify selected/contextual material by semantic relation to the governing intention.
4. **Process** — record assessments, claims, and open questions without rewriting raw source.
5. **Checkpoint** — update the owning ledger with changed state plus direct evidence links.
6. **Advance** — ask only the next question justified by current evidence.
7. **Reverse-audit** — test recent siblings for accidental over-splitting.
8. **Close** — record gaps, retired fragments, execution state, review state, and decision links in the manifest.

If the current answer materially changes the next question and cannot yet be persisted with source fidelity, stop and use the capsule-owner blocker contract.

## Granularity

A record owns **one governing elicitation intention**, not one message and not one selection token.

Classify each binding relative to that intention:

- **primary** — the question the record exists to answer;
- **clarifies** — narrows a term or premise;
- **extends** — adds a dimension to the same governing question;
- **synthesizes** — connects or summarizes already-live evidence;
- **context** — helps interpretation but remains subordinate;
- **independent** — carries its own decision, authority change, durable uncertainty, or next move.

Only **independent** relations earn a separate record, and exact source mapping is required before splitting.

Granularity is bidirectional:

- **split** when bundling would hide an independent governing intention;
- **merge** when sibling records from the same source turn are really premise + clarification, principle + accepted synthesis, or question + same-turn resolution.

Preserve retired IDs in the manifest when a prior splice is merged. Do not renumber surviving records merely to make the sequence tidy.

## Evidence boundary

Keep these layers distinguishable:

1. **Raw source** — what was actually asked and answered.
2. **Elicitation design** — intention, hypotheses, intended outcome.
3. **Processing** — optional analysis lenses, claims, open questions.
4. **Authority** — claims carry their own status; accepted decisions stay linked from the owning ledger/manifest rather than being copied into every record.
5. **Later observation** — what subsequent reality shows.

Never reconstruct missing dialogue from processed notes. Record the gap instead.

Later review feedback may augment processing or extensions with a direct source reference, but it must not rewrite raw prompt/response fields.

Record relations such as supersession/refinement apply to **processed states**, not to the existence of raw evidence.

## Manifest discipline

The manifest is a register, not another policy document.

It should point to:

- the stable schemas and this skill;
- the owning ledger;
- live records in order;
- explicit gaps;
- retired record IDs and where their source now lives;
- execution/review state;
- corpus-level accepted decision references, when any.

Do not copy capture policy prose, derived counts, review summaries, or status narration into the manifest when they can be derived or are already owned elsewhere.

## Checkpoint

Human-facing checkpoints should stay small:

```text
NOW — <what became clearer>
[ANCHOR] <direct evidence link> — <why it matters>
AUTHORITY — <evidence | proposed | accepted | superseded>
NEXT — <one next discriminating question or handoff>
```

Do not paste raw records into the issue comment.

## Completion test

Hide the originating conversation.

Can a new processor:

- recover the exact source evidence;
- distinguish source, analysis, and accepted authority;
- identify the governing intention of each live record;
- rerun another analysis lens without mutating raw evidence;
- find unresolved gaps and the next boundary;
- validate the corpus from its manifest and linked schemas?

If not, the elicitation corpus is not complete.

## Not this

- A full transcript dump.
- A checkpoint summary presented as raw dialogue.
- A new record for every selection token.
- One omnibus record for several independent decisions.
- A fixed analysis lens promoted into the stable data contract.
- Incident-specific policy prose copied into every manifest.
- Review feedback silently inserted into original source.
- Asking the next important question before the current answer has a durable home.
