---
name: integration-ledger
description: >-
  Use when several independently reviewable capsules must converge on one
  outcome — research, decisions, operations, governance, implementation, or a
  release train. Do not use when one capsule already is the whole outcome.
metadata:
  title: Integration ledger
---

# Integration ledger

**One parent work item is the plan. Capsules are bounded children. Chat is not the register.**

The ledger exists because independently useful work still needs one place that answers: *what are we trying to make true, what pieces remain, how do their results combine, and who accepts the integrated outcome?*

## Test

Delete the product, client, repository, and tool names.

If the ledger still names:

- one outcome;
- explicit boundaries;
- independently reviewable capsules;
- dependencies only where real;
- the rule for integrating their returns;
- the authority/evidence that closes the parent;

then it is a ledger.

If it is mainly recovery notes, chronology, or every thought discovered along the way, it is a souvenir.

## Steps

1. **Outcome + boundaries**  
   State what becomes true when the parent completes and what the parent will not absorb.

2. **Capsules**  
   List the required slices as directly navigable rows/checks. Each capsule should be independently understandable and should be able to complete, block, or be superseded without invalidating unrelated siblings.

3. **Integration rule**  
   State how child returns combine. Name the integration owner and, when different, the human/role with final acceptance authority. Research completion, implementation completion, and acceptance are distinct states.

4. **Dependencies**  
   Record only real prerequisites. Do not serialize siblings because they were discovered in that order. Do not parallelize them merely because they are known. Let [capsule-owner](../capsule-owner/SKILL.md) enforce WIP and ignition.

5. **Proof per capsule**  
   Each row/link should make its completion evidence, limits, and return location discoverable without replaying chat.

6. **Update the register**  
   When a capsule opens, completes, blocks, is accepted, or is superseded, update the ledger so the parent reflects reality rather than memory.

7. **Recompute the parent**  
   After accepted child work changes the environment, do not mechanically resume the old checklist. Re-evaluate the parent from current reality: remove obsolete dependencies/capsules, rewrite questions whose premises changed, and identify the earliest unresolved boundary. The historical child record preserves provenance; the active ledger preserves what is still true and still needed.

8. **Close only at integration**  
   The parent closes when the integrated outcome meets its acceptance condition — not when the first or most impressive child finishes.

## Cross-domain examples

- **Research:** separate market sizing, customer evidence, competitive structure, and economic model; integrate only when the governing strategy question can be answered.
- **Authority design:** investigate direction, market commitments, engineering, trust, finance, and people separately; integrate into an org/authority topology only after boundary conflicts are resolved.
- **Operations:** migration, training, communication, data verification, and rollback may be separate capsules under one operational change.
- **Implementation:** schema, backend, UI, migration, and release may be separate reviewable changes under one product outcome.

## Release-train specialization

When the capsules are merge requests:

- name the **integration branch/line**;
- name the **release MR** that moves the final target;
- link every capsule MR from the ledger;
- record merge dependencies, acceptance commands, evidence, exclusions, and rollback;
- keep prototype MRs as provenance until a replacement exists;
- do not squash a multi-capsule train into an opaque mega-change merely for convenience.

Use [capsule-mr](../capsule-mr/SKILL.md) for each MR and [forge-register](../forge-register/SKILL.md) for repository registration.

## Not this

- One mega-capsule that “contains everything.”
- Opening all known siblings to look busy.
- Closing the parent because one capsule completed.
- Treating a research result as an accepted decision.
- Treating an implementation result as proof of user/business acceptance.
- Chat as the only progress register.
- Optional evidence promoted into a required workstream without a causal reason.
- Keeping obsolete child work active because it was in the original plan.
- Resuming from a pre-detour checklist after accepted results changed the governing uncertainty.

