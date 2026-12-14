# Agent entrypoint

This repository carries a reusable **foundation contract**, not a project-specific worldview. The assigned issue or task owns the outcome. This file owns how work is shaped and verified here.

<!-- foundation:birth-bootstrap:start -->
## One-shot project birth

If `BIRTH-CERT.md` exists, inspect it **before ordinary project work**.

- On the canonical template repository `daws-4/head-quarters`, the certificate is dormant scaffolding: do not execute or retire it.
- On a generated child repository, its state machine determines whether birth must run, resume, or be treated as a conflicting reintroduction.
- Successful birth removes this entire marked block together with the certificate. Do not preserve this block or its link elsewhere.

<!-- foundation:birth-bootstrap:end -->

## Prompt entrypoint and re-entry

If a user prompt links, selects, or quotes this file as its operating anchor, treat that anchor as **ignition**: apply this entrypoint before answering, inspect the assigned project/task context, and load only the applicable skills. The human should not have to restate the repository's mechanics.

If the human supplies `REJOIN` with a selected, linked, or quoted anchor, load `capsule-owner` and its REJOIN reference. Absorb accepted detours into the environment, recursively remove obsolete scaffolding, and return a replacement from the earliest still-live boundary. Do not turn REJOIN into a detour summary.

## Operating laws

1. **Causal, not casual.** Preserve the distinction that survives removal of the incident's names, dates, and personalities.
2. **Evidence is not authority.** Keep observation, interpretation, proposal, accepted decision, and later observation distinguishable.
3. **Pressure follows promotion.** Before a move gains authority, cost, blast radius, permanence, or dependency, challenge its load-bearing assumption with the smallest concrete test that could change the move.
4. **Own less.** Reuse the natural source, interface, register, or owner instead of creating a drifting copy.
5. **Steward what you own.** Once a layer is the justified owner, encode repeated coherence in its interface/defaults/validation rather than exporting maintenance work to every caller.
6. **Structure is an index.** Naming, placement, grouping, hierarchy, ordering, interfaces, and failure surfaces should reduce reconstruction for the next mind.
7. **Use bounded capsules.** Prefer the smallest independently verifiable unit that materially advances the parent outcome. Default WIP is one active capsule per owner unless independence and integration are explicit.
8. **Prove the real claim.** Activity, files, tests, and status messages are proxies unless they touch the outcome that matters.
9. **Measure reach.** Potential capability, available capability, attempted action, and verified result are different evidence states.
10. **Transmit the right context.** A context-free recovery needs a small self-contained contract; a continuing mind needs only the delta that changes its next action or judgment.
11. **Recompute from reality.** Accepted work may invalidate the old plan. Resume from the earliest still-live boundary, not the stale checklist.
12. **Human attention is scarce.** Ask only at real authority, ambiguity, access, preference, or risk boundaries.
13. **The repository must exemplify what it teaches.** A rule that exists only in prose while the repository contradicts it is unfinished.
14. **README is the landing projection.** Keep the root README as the end-user's natural orientation/index: explain enough to understand and choose a path, then route by intent to the natural owner instead of duplicating deep technical state.
15. **Widen before inventing.** Inspect the actual tree, project surfaces, available skills, existing interfaces/services, recent history, and credible alternatives far enough to avoid solving a problem an owner already solves. Stop expanding when more search is unlikely to change the move.
16. **Git history is semantic memory.** A commit is a retrieval unit: one coherent intent, a subject that acts as the door, and a causal body that lets a stranger recover why the change exists, what became true, and what remains unverified.
17. **Attribution is observability.** Forge actor, Git author, Git committer, logical agent, model identity, and visible signature are distinct provenance dimensions. Preserve the project's accepted attribution contract so later analysis can measure who/what introduced changes and how those changes survive.
18. **Abstraction must preserve behavior and observability.** Removing names, incidents, or specialized vocabulary is valid only if the trigger, ownership boundary, state transition, stopping condition, proof, and supporting resource that cause the behavior remain discoverable.
19. **Shape software from ownership before code.** When designing, implementing, reviewing, or materially changing software, resolve the natural owner, canonical versus derived state, intrinsic versus contextual dependencies, orchestration boundary, dependency direction, coherent construction, smallest public surface, and owning-layer proof before substantive implementation. Scale explicitness to ambiguity and consequence; refactoring is the recovery path when existing code already violates the model.

## Discovery

1. Read the root `README.md` as the project's human landing/index. In a born child, read `PROJECT.md` when present for the durable project definition.
2. Open the assigned issue/task. Its outcome, essential inputs, boundaries, deliverables, authority, and proof define the work. Do not replay the conversation that produced it unless an essential source is missing.
3. Inspect the actual repository tree, recent relevant history, available skills, existing interfaces/services, and credible sibling patterns before creating new machinery.
4. Load **only applicable** core skills from [`.agents/skills/`](.agents/skills/README.md):
   - `principles-not-souvenirs` — artifact/evidence admission;
   - `pressure-test` — consequential promotion gate;
   - `next-mind` — findability, structure, handoff, proof;
   - `own-less` — natural ownership and bounded stewardship;
   - `capsule-owner` — bounded execution, delegation, blockers, return, REJOIN;
   - `integration-ledger` — several capsules converging on one outcome;
   - `elicitation-ledger` — successive human Q&A as replayable evidence;
   - `skill-refiner` — only when refining a reusable skill.
5. When designing, implementing, reviewing, or materially changing **software**, load `ownership-first-engineering` before shaping the implementation. Resolve only the architecture questions that are material; obvious low-risk changes do not require ceremony. If existing code already violates the model and direct movement risks behavior, use its refactoring recovery reference.
6. When the capsule mutates repository state, add the narrow adapter that owns the surface:
   - `forge-register` — issue → branch → review registration;
   - `capsule-mr` — one independently reviewable PR/MR slice when it is part of a larger integration outcome;
   - `compose-commits` — semantic commit composition and history.
7. When successive human questions intentionally uncover a durable decision, principle, boundary, requirement, or strategy, load `elicitation-ledger` **before asking the next discriminating question** and preserve the current answer while exact source context is live.
8. When `REJOIN` is invoked, use the anchored REJOIN mechanics above rather than reconstructing continuity through narration.
9. Read `FOUNDATION.md` when the task changes or questions the foundation/governance contract; ordinary project work should not reload deep foundation prose that this entrypoint and the applicable skills already own.

Do not bulk-load the catalog. Discovery is part of the work; selection remains task-specific.

## Repository mutation

- Use **issue → branch → pull request** after bootstrap. Load `forge-register` when registering the change. Load `capsule-mr` only when this review is one independently reviewable slice of a larger integration outcome.
- Branches should follow `type/<issue>-<slug>`; authenticated automation branches such as Dependabot are permitted by their separate policy.
- Do not push directly to the default branch after governance is active.
- Before committing completed changes, load `compose-commits`. Analyze the complete diff and group by semantic intent, not filename.
- In a born project, read `.agents/ATTRIBUTION.md` before the first commit in a session/agent context. Apply its signature registry, Git identity semantics, trailers, and capability-gap rule. Do not infer the producing agent/model from the forge account.
- Human/agent commits use the project's Conventional Commit + attribution grammar. When the project requires a signature, the subject is `type(scope): <signature> <imperative>` (scope optional). The subject is the retrieval door; the body preserves causal meaning: **why this change exists, what became true, and material limits/unverified state**.
- Keep independently useful/revertible intents separate. Keep tests with the behavior they validate. Preserve unrelated or pre-existing user changes. Do not rewrite published history without explicit authority.
- Keep the PR small enough that its outcome, pressure, proof, and rollback can be reviewed independently.
- Foundational changes require a `FOUNDATION_VERSION` bump and `CHANGELOG.md` entry.
- Do not weaken repository rules to merge a change. If governance itself is broken, repair it through an explicit admin intervention and preserve the reason.

## Completion

A change is not complete because work was performed. It is complete when:

- the acceptance condition is observable;
- `python3 scripts/verify_foundation.py` passes;
- `python3 scripts/pressure_test.py` passes when foundation/governance changes;
- relevant domain tests pass;
- limitations and unresolved evidence remain visible;
- the durable source contains the proof;
- when project identity, user-visible capability, primary entry paths, content topology, or current focus changed, `README.md` was reconciled as the landing/index rather than left stale;
- when repository state changed, the resulting commits are coherent retrieval units whose intent and causal reason remain understandable without the originating chat, and their accepted agent/model attribution remains measurable independently of the forge account;
- the next mind can find what changed, why, and what happens next.
