---
name: pressure-test
description: >-
  Use before a consequential claim, interpretation, decision, delegation, or
  action is promoted into a state with more authority, cost, blast radius, or
  irreversibility. Challenge the load-bearing assumption with the smallest
  concrete test that could change the move, then advance, narrow, fail, or block
  from evidence rather than confidence.
metadata:
  title: Pressure test
---

# Pressure test

Pressure-testing is how a promising move earns the right to become a more consequential one.

> **Pressure follows promotion.**

Do not challenge every raw thought. Apply pressure when something is about to gain authority, cost, blast radius, permanence, or dependence.

Typical transitions include:

- evidence → interpretation;
- interpretation → proposal or decision;
- decision → action;
- local experiment → shared/default behavior;
- reversible move → hard-to-reverse commitment;
- trusted execution → greater delegated authority.

The goal is not skepticism. The goal is **earned speed**: find the weakest load-bearing assumption early enough that reality can still change the move cheaply.

## Minimum test

Before promotion, answer:

1. **MOVE** — what is about to become more consequential?
2. **ASSUMPTION** — what must be true for this move to remain sound?
3. **PRESSURE** — what concrete case could make that assumption false, incomplete, or dangerous?
4. **EVIDENCE** — what is the smallest observation or test that discriminates between “sound enough” and “needs revision”?
5. **VERDICT** — `survives`, `narrows`, `fails`, or `unresolved`.
6. **NEXT** — advance, refine, reverse, or block accordingly.

If the test cannot affect the move, it is theater. Choose a different test or stop.

## Pick one useful pressure point

Do not run every lens by default. Choose the one most likely to change the decision.

| Move | Useful pressure |
| --- | --- |
| Principle / value | A concrete trade-off where two desirable commitments conflict |
| Interpretation / claim | A plausible counterexample, contradictory source, or alternative explanation |
| Strategy / decision | A competing path, pre-mortem, concentrated harm, or hidden dependency |
| Delegation | Remove originating context; test whether authority, escalation, evidence, and return still work |
| Implementation | Boundary case, failure injection, rollback, negative test, or representative fixture |
| Process / scale | Load, coordination cost, incentive drift, bottleneck, or failure-surface growth |
| Trust / autonomy | A case where trust is wrong; test whether observability and escalation catch it before consequence compounds |

Use the domain's existing test machinery when one already exists. Do not invent a parallel validation system.

## Ownership boundary

`pressure-test` owns the promotion gate: identify the load-bearing assumption, select discriminating pressure, and classify the result. It does **not** own domain-specific validation machinery, evidence storage, elicitation, delegation, or acceptance authority. Reuse those natural owners and link their evidence instead of copying their rules here.

## Concrete before abstract

Prefer a specific case over a broad debate.

Bad pressure:

> Could this principle ever fail?

Useful pressure:

> A trusted teammate repeatedly misses a responsibility while the team still values their belonging. What does the principle require us to protect, diagnose, change, or stop?

The case should be plausible enough to expose behavior, not bizarre enough to win an argument.

For implementation, “concrete” usually means an executable test or fixture. For strategy and governance, it may mean a scenario with explicit actors, incentives, losses, timing, and authority.

## Preserve the epistemic boundary

Pressure-testing does not grant authority.

Keep distinct:

- what was observed;
- what the test suggests;
- what is proposed;
- what was accepted;
- what happened after action.

A move that survives one pressure test is **supported for the present consequence**, not proven universally true.

Use [principles-not-souvenirs](../principles-not-souvenirs/SKILL.md) when the result could become durable guidance. Use [elicitation-ledger](../elicitation-ledger/SKILL.md) when the pressure test is conducted through successive human questions. Use [capsule-owner](../capsule-owner/SKILL.md) when the test is delegated, blocked, or must rejoin parent work.

## Scale pressure with consequence

Spend more pressure where failure is expensive, opaque, contagious, or hard to reverse.

Cheap, reversible exploration may need only a mental counterexample.

High-consequence moves may require independent evidence, adversarial review, a canary, rollback proof, staged authority, or a real-world observation window.

Do not confuse ceremony with rigor. The right amount of pressure is the **smallest amount that can still reveal a decision-changing weakness**.

## Stop condition

Pressure-testing must converge.

Stop when one of these is true:

- **survives** — the tested assumption remains sound enough for the current consequence;
- **narrows** — the move is sound only with a smaller scope, stronger guardrail, or changed premise;
- **fails** — evidence defeats the load-bearing assumption; do not promote the move;
- **unresolved** — the needed discriminating evidence is unavailable; use the owning capsule's blocker contract.

A surviving move may be tested again later when consequence, scale, context, or evidence changes.

## Human-facing form

When the pressure result matters to the human, keep it compact:

```text
MOVE — <what was about to be promoted>
PRESSURE — <the concrete case/test applied>
VERDICT — <survives | narrows | fails | unresolved>
WHY — <smallest evidence that changed or preserved the move>
NEXT — <advance, refine, reverse, or block>
```

Link directly to durable evidence rather than retelling it.

## Not this

- Challenging every idea before it has earned enough shape to test.
- Generic devil's advocacy with no decision-changing hypothesis.
- Exhaustive checklists applied regardless of consequence.
- Designing an impossible edge case merely to defeat a proposal.
- Treating “survives” as permanent truth.
- Treating trust as a substitute for evidence or observability.
- Continuing to test after the current decision is supported enough to move.
