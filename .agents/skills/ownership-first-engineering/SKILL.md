---
name: ownership-first-engineering
description: >-
  Use whenever designing, implementing, reviewing, or materially changing
  software. Resolve natural ownership, state, composition, orchestration,
  dependency direction, coherent construction, public surface, and owning-layer
  proof before substantive coding. When existing code already violates those
  invariants, route to the incremental refactoring recovery reference.
metadata:
  title: Ownership-first engineering
---

# Ownership-first engineering

Build software so the coherent architecture is the path of least resistance.

The default goal is **preventive**: resolve ownership and boundaries before code turns a convenient local choice into distributed maintenance work. Refactoring is the recovery path for code that already violates the model.

This skill translates the cross-domain laws in `own-less`, `next-mind`, and `pressure-test` into software architecture. It does not own Git, PR, deployment, or project-management mechanics.

## Construction mode

Before substantive implementation, resolve the questions that are material to the change:

1. **Behavior** — what must become observably true, and which invariant is being introduced or changed?
2. **Natural owner** — which concept naturally owns that behavior or truth? Behavior about one owner's own state belongs with that owner; coordination across owners or external systems belongs at an orchestration boundary.
3. **State** — which values are canonical inputs or durable facts, and which are derived? Prefer computing cheap derived values rather than storing another mutable truth.
4. **Composition** — what is intrinsic to the owner's lifecycle versus contextual to this request/operation? Intrinsic concerns may be owned; contextual dependencies should be supplied or coordinated at the boundary.
5. **Dependency direction** — can stable domain rules remain independent of UI, transport, storage/vendor clients, and other outward mechanics?
6. **Construction** — can the natural owner make invalid or incoherent state difficult to create through constructors, factories, types, validation, defaults, or another existing language/framework mechanism?
7. **Public surface** — what is the smallest interface callers actually need? Do not expose internal representation merely to avoid placing behavior correctly.
8. **Proof** — what test at the owning layer proves the rule, and what integration proof is needed where orchestration crosses owners?

These are decisions, not a mandatory document. If the answers are obvious and the change is cheap/reversible, resolve them and proceed. If ownership, state, or dependency direction is ambiguous enough to create lasting coupling, make the decision explicit before implementation.

## Make ownership executable

Do not finish with a rule that every caller must remember when the natural owner can encode it once.

Prefer designs where:

- repeated validation lives at the owner rather than at every caller;
- canonical state has one mutation authority;
- derived values cannot drift from their inputs;
- contextual dependencies do not become permanent fields merely for convenience;
- orchestration coordinates owners without parsing or reimplementing their private rules;
- safe defaults and failure behavior are owned at the layer that can enforce them;
- naming and placement reveal the same ownership model that the interfaces enforce.

A wrapper or abstraction is not an improvement if it preserves the same misplaced responsibility underneath.

## Review mode

Use the same lens when reviewing software. Pressure the change where architecture debt could enter:

- Is behavior living with its natural owner?
- Did the change create a second source of truth or store a value that should be derived?
- Did operation-specific context become permanent ownership?
- Is orchestration leaking into a domain owner, or is domain logic leaking into UI/transport/integration code?
- Are callers required to know a rule the owner could enforce?
- Does dependency direction keep stable rules insulated from outward mechanisms?
- Is the new abstraction reducing coupling or merely moving code?
- Does the proof touch the rule at its owning layer?

Do not reject a practical implementation for aesthetic purity. Challenge only boundaries that materially affect coherence, change cost, failure propagation, or future caller burden.

## Recovery mode

If existing code already violates these invariants and moving directly would risk behavior, read [`references/refactoring.md`](references/refactoring.md) **before editing the seam**.

Recovery should preserve intended behavior while ownership moves incrementally. Do not convert “this architecture should be cleaner” into permission for a rewrite.

## Composition

- Use [`own-less`](../own-less/SKILL.md) to test whether a new owner/surface is justified and whether a dependency is intrinsic or contextual.
- Use [`next-mind`](../next-mind/SKILL.md) so naming, placement and interfaces reveal the ownership model without incident history.
- Use [`pressure-test`](../pressure-test/SKILL.md) when an architectural choice is about to gain consequence; choose the smallest case that could change it.
- Use repository mutation adapters only when Git/forge state is actually being changed.

## Completion

The engineering change is structurally ready when:

- the changed behavior has a clear natural owner;
- canonical and derived state cannot silently diverge;
- intrinsic/contextual and domain/orchestration boundaries are coherent for the current scope;
- callers inherit the rule from the owner instead of reconstructing incident knowledge;
- dependency direction does not make stable rules depend unnecessarily on outward mechanisms;
- the smallest useful public surface is exposed;
- proof exists at the layer that owns the behavior and, where needed, across the orchestration boundary.

## Not this

- A mandate for DDD, MVC, one-class-per-file, a particular language, or a universal directory tree.
- Architecture astronautics before the behavior is understood.
- Creating types/abstractions only to reduce parameter count.
- Treating every small code edit as an architecture document.
- Moving code without moving ownership.
- A rewrite disguised as refactoring.
- A promise that all future refactoring can be eliminated; requirements and understanding legitimately evolve.
