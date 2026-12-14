# Refactoring recovery

Load this reference when existing software already violates the ownership-first model and changing the boundary directly could alter behavior.

The objective is **behavior-preserving ownership migration**, not cleanup for its own sake.

## 1. Characterize behavior before moving it

Identify the smallest externally or domain-observable behavior that must remain true. Use the project's existing tests first; add a focused characterization, unit, integration, or fixture test only where current proof cannot catch the regression you are about to risk.

Do not treat current internal structure as behavior that must be preserved unless a real contract depends on it.

## 2. Locate one ownership leak

Look for a concrete seam such as:

- the same parse/validation/rule repeated outside the data it governs;
- orchestration mixed with domain behavior;
- domain rules depending directly on UI, transport, persistence, or vendor clients;
- long parameter lists that reveal either a missing cohesive concept or repeated operation context;
- duplicated construction of the same valid shape;
- stored totals/statuses that can drift from canonical inputs;
- flags that compensate for an unclear owner;
- many callers remembering the same placement, validation, caching, or sequencing rule.

Diagnose the ownership problem before choosing the refactoring technique.

## 3. Choose the smallest seam that can move independently

Name the current owner/location, intended natural owner, behavior that must remain stable, caller boundary that will change, and rollback path.

Move one responsibility or coherent cluster. Do not redesign the whole subsystem because one leak exposed broader debt.

## 4. Introduce the owner-level path first

Add the method, value object, constructor/factory, context boundary, service/orchestrator, or other local mechanism that lets the natural owner express the rule.

Keep the old entrypoint temporarily when callers need a migration bridge. Prefer delegation from old to new over duplicate implementations.

## 5. Redirect callers without exporting new memory

Migrate callers toward the owner interface. If every caller must now remember a new sequencing, validation, placement, or conversion rule, the refactor has only moved maintenance work.

Distinguish during migration:

- **intrinsic** concerns that should travel with the owner;
- **contextual** dependencies that should remain operation/request inputs;
- **canonical** state that owns mutation;
- **derived** values that should be computed or deliberately cached only when cost/immutability justifies it;
- **domain behavior** from cross-owner/external orchestration.

## 6. Prove parity and the architectural move separately

Two claims need evidence:

1. **Behavioral parity** — the intended behavior still holds.
2. **Ownership improvement** — the responsibility actually moved to the natural owner and callers no longer reproduce the old rule.

A green test suite proves only what it covers. Inspect representative callers and the final dependency direction too.

## 7. Retire the obsolete path only after parity

Remove compatibility code, duplicate state, old helpers, or leaked rules only after the replacement is exercised and the relevant proof passes.

If the old path remains because a real consumer still needs it, keep the boundary explicit rather than declaring the refactor complete.

## 8. Recompute from current reality

After one seam lands, inspect the architecture again. The move may eliminate, expose, or invalidate the next planned refactor.

Do not follow a frozen phase checklist merely because an earlier incident used one.

## Stop conditions

Stop when the current seam is one of:

- **migrated** — behavior is preserved and the natural owner now encodes the rule;
- **narrowed** — only part of the ownership move is safe now; the remaining boundary is explicit;
- **blocked** — discriminating parity/authority/access evidence is missing;
- **rejected** — the proposed owner was wrong or the migration cost is not justified.

## Techniques are subordinate to ownership

Extraction, value objects, smart constructors, factories, contexts, services, adapters, memoization, strangler paths, and module splits are techniques, not phases that every refactor must traverse.

Use the smallest technique that moves the identified responsibility without inventing a second architecture.
