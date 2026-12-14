# Foundation Contract

**Foundation version:** read from [`FOUNDATION_VERSION`](FOUNDATION_VERSION).

This contract is the reusable floor. It is intentionally independent of any one product, company philosophy, software stack, agent vendor, or historical incident.

## Epistemic state

Do not collapse these into one status:

1. **Evidence** — what was observed and where.
2. **Interpretation** — what the evidence may mean.
3. **Proposal** — what someone recommends.
4. **Accepted decision** — what an authorized steward chose.
5. **Observation after action** — what reality did next.

Acceptance changes governance state; it does not magically turn inference into observation.

## Core invariants

### Causal artifacts

An artifact should preserve a reusable cause, a fact that would otherwise be lost, or a decision at its natural owner. Repetition and expense do not make an incident a principle.

### Promotion pressure

Pressure is applied when consequence increases, not to every raw thought. Test the weakest load-bearing assumption with the smallest observation capable of changing the move. The verdict is one of: `survives`, `narrows`, `fails`, `unresolved`.

### Natural ownership

A truth or behavior should have one natural owner. Link, query, call, or extend that owner instead of maintaining a shadow copy.

### Bounded stewardship

Once ownership is justified, the owner must make the coherent path natural for callers through interfaces, defaults, validation, placement, proof, and failure behavior. Stewardship remains bounded to the accepted concern.

### Ownership-first engineering

When work creates, reviews, or materially changes software, architecture is resolved **before substantive implementation** wherever the decision is material. Start from the behavior that must become true, then identify its natural owner; distinguish canonical state from values that should be derived; distinguish what is intrinsic to an owner's lifecycle from context needed only for one operation; keep cross-owner/external coordination at an orchestration boundary; keep dependencies pointing toward stable domain rules; make invalid or incoherent states difficult to construct; expose the smallest public surface callers need; and prove behavior at the layer that owns it.

This is an implementation lens, not a paperwork ritual. Obvious low-risk changes may resolve the questions implicitly. Ambiguous or consequential boundaries should be made explicit before code hardens them. When existing code already violates these invariants, use behavior-preserving incremental refactoring as a **recovery mode**: characterize current behavior, move one ownership seam, preserve compatibility while callers migrate, prove parity, retire the obsolete path, then recompute from current reality. Refactoring is not the center of gravity; reducing avoidable future refactoring is.

### Structure as index

A reader should gain orientation before opening detailed content. Correlated things should communicate belonging; different owners/lifetimes should remain separable. Structure should remove questions, not create decorative hierarchy.

### Relevant space before invention

Before creating a new mechanism, inspect enough of the actual environment to know whether the need is already owned: repository structure, project surfaces, available skills, existing interfaces/services, recent relevant history, and credible alternatives. This is bounded exploration, not exhaustive research; stop when additional search is unlikely to change the move.

### Behavior-preserving abstraction

Removing incident names, chronology, branding, or domain vocabulary is not enough to preserve a principle. The abstraction must retain the **causal mechanism** that produces the behavior: its discovery/trigger, owner, state transition, stopping condition, proof, and any conditional resource required to execute it.

A shorter summary that keeps the label but removes those mechanics is semantic loss, not successful distillation. The same applies to **observability hooks**: removing identity/provenance signals that make long-term measurement possible is loss even when today's action still executes correctly.

### README as landing projection

The root `README.md` is the repository's default human landing surface. It should project the project's current identity and make the next useful path obvious without requiring the reader to understand the file tree, governance machinery, or implementation internals first.

README is an **index/projection, not a shadow source of truth**. Keep concise orientation and entry guidance there, then link by reader intent to the natural owner of deeper content. When the project's identity, user-visible capabilities, primary entry paths, content topology, or current focus materially changes, reconcile that projection so the landing surface does not drift from reality.

### Verifiable capsules

A capsule is the smallest independently verifiable unit that advances a parent outcome. It names outcome, authority, inputs, boundaries, done condition, proof, blockers, and return address.

### Integration from current reality

When several capsules converge, one parent ledger owns the integrated outcome. Dependencies are recorded only where real. After accepted work, recompute the parent rather than mechanically resuming an obsolete plan.

### Measured reach

Capability catalogs and permissions are not proof of successful execution. Distinguish potential, available, attempted, and verified reach.

### Effective movement

Prefer the smallest reversible move that produces decision-changing evidence. Stop expanding when the current consequence is sufficiently supported.

### Context right-sizing

For recovery, provide the smallest self-contained contract. For continuity, provide the delta. Do not replay context merely because it was expensive to establish.

### Lean re-entry

The repository should expose small, discoverable interfaces that let a new or returning mind enter the right operating mode without asking the human to replay mechanics. Linking/anchoring the agent entrypoint is ignition; an anchored `REJOIN` is the continuity interface for recomputing parent work after detours. The repository owns the machinery behind those small triggers.

### Git history as semantic index

Git history is part of the repository's durable memory surface, not only transport for file states. A commit should represent one coherent intent that can be reviewed or reverted independently when useful. Its subject is a retrieval door; its body should preserve the causal reason, what became true, and material limits or unverified state so a later mind can recover intent without the originating chat.

### Attribution as observability

History must remain attributable even when the same forge account authenticates changes from several humans, agents, or models. Keep **forge actor, Git author, Git committer, logical agent, model identity, and compact visible signature** as separate provenance dimensions.

The canonical factory uses its accepted UKLOK/AIPAL attribution mapping to maintain the template. A generated child receives that mapping only as bootstrap evidence: project birth must replace it with local attribution semantics and a signature registry in `.agents/ATTRIBUTION.md` before the first persistent project commit.

The visible signature is a low-cognition index for scanning history; machine-readable trailers preserve dimensions needed for later analysis. Neither replaces Git-object author/committer metadata.

The rule should be executable at the earliest useful boundary rather than remembered only by agents. One repository-owned commit validator is reused by local Git entrypoints and the required PR test surface; failures route back to the attribution/commit owners instead of reproducing the contract in every caller.

If the execution surface cannot write a required identity field, report the capability gap and follow the project's accepted fallback/blocking rule. Never infer agent/model identity from the authenticated account or fabricate metadata to make history look compliant.

### Explicit authority

Research quality, execution success, confidence, and tool access do not grant decision authority. Consequential authority must be explicit and revisitable.

### Ephemeral initialization

A reusable template may carry scaffolding that helps a new project discover its local identity. That scaffolding must have an explicit activation condition, conflict state, human acceptance gate, durable handoff, and retirement condition.

Once durable project ownership exists, initialization triggers and agent-facing references to the retired scaffold must disappear. The child README simultaneously becomes the maintained user-facing landing/index for that durable state. Reintroducing initialization into an already-defined project is a new consequential act, not an automatic replay.

### Identity-bound automation exceptions

Automation may have a machine-generated interaction shape that differs from the human/agent contract, but convenience is not authority. Any exception must be proven from trusted event identity plus its expected execution boundary, and then scoped to the smallest mechanical mutation that needs different treatment.

A branch name, title, label, or body marker alone is never sufficient proof of automation identity. If trusted automation changes outside its declared mechanical surface, the ordinary governance contract applies.

### Self-coherence

The system must embody its own rules. Every structural inconsistency ends as `implemented`, `justified`, or `routed to a separate natural owner`; “found during audit” is not a terminal state.

### Desired-state idempotency

Governance and bootstrap mechanics are expressed as desired state. Applying them repeatedly must converge without multiplying rules, files, or sources of truth.

## Minimal work loop

1. Orient from the project's landing/contract/task, then widen the relevant space enough to find existing owners and avoid premature invention.
2. Locate the natural owner and current outcome.
3. For software work, apply ownership-first engineering before substantive implementation: settle material state/composition/orchestration/construction/public-surface/proof boundaries, or enter incremental recovery when existing code violates them.
4. State the smallest capsule that materially advances it.
5. Separate evidence, interpretation, proposal, authority, and later observation.
6. Pressure-test only when the move is being promoted.
7. Execute the smallest reversible step that can produce useful evidence.
8. Verify the real claim.
9. Integrate the return into current reality.
10. Persist proof at the natural owner and, for repository mutations, compose semantic Git history.
11. Advance automatically when authorized and unblocked; otherwise publish the exact blocker.

## Change rule

The foundation may evolve. It must not silently drift.

A foundation change requires:

- a causal reason;
- pressure against at least one representative failure case;
- a SemVer change in `FOUNDATION_VERSION`;
- a matching `CHANGELOG.md` entry;
- the foundation CI gate;
- human review under the repository ruleset.

The one-shot transition from template-child scaffolding to an accepted local `PROJECT.md` is a lifecycle transition, not a foundation semantic change; deleting the bootstrap trigger and its marked `AGENTS.md` activation block does not itself require a foundation version bump.

Project-specific policy belongs outside the foundation unless the distinction survives removal of the project's proper nouns.
