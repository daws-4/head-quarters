# Foundation skills

These `SKILL.md` files are **task-specific**, discoverable in this repository under the native `.agents/skills/` convention. Load only what the capsule needs; [AGENTS.md](../../AGENTS.md) is the concise always-on entrypoint.

## Cross-domain core

These skills express durable coordination/reasoning principles. They should work across research, strategy, decisions, governance, operations and implementation.

| Need | Skill |
| --- | --- |
| Own a bounded capsule, integrate its return, and rejoin parent work from accepted reality | [capsule-owner](capsule-owner/SKILL.md) |
| Preserve iterative Q&A as replayable evidence while the source context is still live | [elicitation-ledger](elicitation-ledger/SKILL.md) |
| Make work findable, actionable and provable for a context-free next mind | [next-mind](next-mind/SKILL.md) |
| Preserve causal evidence without turning expensive moments into permanent doctrine | [principles-not-souvenirs](principles-not-souvenirs/SKILL.md) |
| Pressure-test a consequential move before it gains more authority, cost, blast radius, or irreversibility | [pressure-test](pressure-test/SKILL.md) |
| Reuse the natural owner/source/interface instead of creating a parallel copy | [own-less](own-less/SKILL.md) |
| Coordinate several independent capsules toward one integrated outcome | [integration-ledger](integration-ledger/SKILL.md) |

## How the core composes

The cross-domain core is **one operating layer viewed from different questions**, not a set of unrelated checklists:

- `next-mind` asks what the receiving mind can infer and do from the structure it sees;
- `own-less` asks which layer should own a repeated concern and whether that owner is exporting maintenance work;
- `principles-not-souvenirs` asks whether the artifact preserves a durable cause or only the incident that produced it;
- `pressure-test` asks which load-bearing assumption must earn promotion before a move gains authority, cost, blast radius, or irreversibility;
- `capsule-owner` and `integration-ledger` bound where the change belongs and how it returns.

Apply these while constructing the work, not only when writing the handoff. A file can be individually clear and still be misplaced; an abstraction can be reusable and still export the same wiring decision to every caller.

When refining a **core structural principle**, load [skill-refiner](skill-refiner/SKILL.md) and run its coherence pass across the skill's discovery surfaces, callers, adjacent skills and representative examples. Fix contradictions that belong to the current capsule. If the lens exposes broader repository debt, register a separate integration outcome rather than either ignoring it or expanding the skill change without review.

The skill system should exemplify its own rules: one natural owner per instruction, direct discovery paths, correlated resources grouped together, and no second catalog that readers must reconcile.

## Engineering core

This is a conditional domain core: load it whenever the work designs, implements, reviews, or materially changes software. It translates the cross-domain ownership/stewardship laws into executable architecture **before code hardens the wrong boundary**.

| Need | Skill |
| --- | --- |
| Shape software from natural ownership, coherent state/boundaries, and owning-layer proof; recover incrementally when existing code violates them | [ownership-first-engineering](ownership-first-engineering/SKILL.md) |

Refactoring is a conditional recovery mode inside this skill, not the default identity of engineering work. Forge/Git mechanics remain separate adapters below.

## Skill architecture

| Need | Skill |
| --- | --- |
| Refine or diagnose a skill around observable outcomes, discovery, context cost and maintainability | [skill-refiner](skill-refiner/SKILL.md) |

Load `skill-refiner` only when changing or diagnosing a skill; ordinary execution of another skill does not require it.

## Forge-specific adapters

These remain intentionally specialized. Load them only when the capsule actually changes repository state.

| Need | Skill |
| --- | --- |
| Register implementation through issue → branch → review | [forge-register](forge-register/SKILL.md) |
| Build one independently reviewable merge-request slice | [capsule-mr](capsule-mr/SKILL.md) |
| Compose completed changes into meaningful Git history | [compose-commits](compose-commits/SKILL.md) |

**Application rule:** start from the cross-domain principle that governs the work. For software, add `ownership-first-engineering` before shaping implementation; add forge adapters only for the repository execution surface. Do not force research, organizational decisions, or operational work to imitate software or release-train ceremony merely because some principles were discovered there.

**Conversation trigger:** when the human selects/anchors a prior message and sends `REJOIN`, use `capsule-owner` to unwind accepted detours and return a replacement message from current reality. The human should not have to restate the machinery.

**Provenance:** The portable core/adapter split is source-derived; repository-specific adoption and refinements are tracked in [`PROVENANCE.md`](../../PROVENANCE.md).

**Portability:** `.agents/skills/` is the single local copy; do not add a second `.cursor/skills/` or `skills/` catalog with duplicate `SKILL.md` content.
