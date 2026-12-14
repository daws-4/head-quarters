# Changelog

All notable changes to the foundation contract are recorded here. The format follows SemVer for `FOUNDATION_VERSION`.

## [0.4.3] - 2026-12-14

### Changed

- The canonical template origin is now `daws-4/head-quarters` in `BIRTH-CERT.md`, `AGENTS.md`, `scripts/birth_state.py` and `scripts/commit_policy.py`. This repository is the dormant factory: agents keep the certificate dormant here, and repositories created from it are the children that run birth. Before this change, the commit policy treated any repository outside `aipal-agent/ai-exchange` as an unborn child and blocked every commit and push.

### Added

- `.agents/ATTRIBUTION.md` registers **✳️** `claude-code` for Claude Code factory maintenance and states the local identity semantics: the operator's Git identity authors and commits, and the agent is credited through trailers and `Co-authored-by`.

## [0.4.2] - 2026-12-14

### Fixed

- Git hooks no longer assume `python3` resolves to a real interpreter. `.githooks/python.sh` probes `python3`, `py -3` and `python` and keeps the first working Python >= 3.9, so Windows Store stubs no longer block every commit and push.
- Hooks export `PYTHONUTF8=1`, and `.gitattributes` keeps `.githooks/*` LF so a `core.autocrlf=true` checkout cannot leak `\r` into hook arguments.
- `scripts/pressure_test.py` and the unit tests read and write files as explicit UTF-8 instead of the platform default encoding, which made them crash on Windows code pages.

### Preserved

- Gate behavior and policy are unchanged on Linux CI; only interpreter discovery and text encoding became explicit.

## [0.4.1] - 2026-12-11

### Fixed

- Pressure testing now supports both pre-birth and born child repositories instead of unconditionally reading the retired `BIRTH-CERT.md`.
- Foundation mechanism tests now follow the lifecycle owner: bootstrap evidence before birth and project-owned attribution/project state after retirement.

### Preserved

- Birth still removes its temporary certificate and activation block atomically; the fix does not reintroduce or shadow retired bootstrap state.
- Attribution observability and README landing checks remain executable after project birth.

## [0.4.0] - 2026-11-16

### Added

- `ownership-first-engineering` as a conditional engineering core for software design, implementation, review, and material modification.
- A refactoring recovery reference that preserves behavior while moving one ownership seam at a time, proving parity before retiring old paths.
- An executable ownership-first engineering invariant, pressure case, verifier route, and regression test so derived projects cannot silently lose the mechanism.

### Changed

- `AGENTS.md` now routes software work through the engineering core before substantive coding; project birth applies the same route when its first iteration includes software.
- `own-less` now distinguishes intrinsic ownership from operation-specific context so composition decisions do not depend on incident intuition.
- The foundation explicitly treats refactoring as recovery rather than the center of gravity: the default objective is to encode natural ownership, coherent state/boundaries, and owning-layer proof from the start.

### Preserved

- Forge/Git mechanics remain owned by their existing adapters; the engineering core does not duplicate issue/branch/PR/commit rules.
- Incident-specific Refactoring Mantra techniques, technology nouns, fixed metrics, and organization/product overlays remain provenance rather than portable doctrine.

## [0.3.0] - 2026-11-05

### Restored

- Prompt-anchored AGENTS ignition and the lean `REJOIN` continuity interface, including recursive unwind, semantic fixed-point stopping, and current-reality parent reconstruction.
- Full executable contracts for the eight cross-domain core skills instead of compressed summaries.
- Conditional repository-mutation adapters: `forge-register`, `capsule-mr`, and `compose-commits`.
- Supporting delegation/REJOIN references, elicitation schemas, and skill-refiner discovery metadata.
- Semantic Git history discipline: coherent intent boundaries, Conventional Commit imperative subjects for human/agent work, causal commit bodies that preserve why/what/limits, and measurable agent/model attribution independent of the forge account.
- Birth-defined `.agents/ATTRIBUTION.md` with compact visible signatures, logical-agent/model trailers, explicit Git author/committer semantics, and truthful capability-gap behavior.
- Executable commit-policy enforcement shared by repository Git entrypoints and the required PR test surface, with failures routed back to `compose-commits` and the active attribution owner.
- A transient UKLOK/AIPAL factory attribution policy for maintaining the canonical template; generated children must replace it during birth rather than inheriting it as project policy.

### Added

- Relevant-space-before-invention, behavior-preserving-abstraction, lean-reentry, semantic-git-history, and agent-attribution-observability invariants.
- Pressure cases and tests that reject a principle label whose executable trigger/transition/stop/proof mechanics have been stripped away.

### Corrected

- Coverage no longer classifies REJOIN or forge adapters as disposable souvenirs. The source history shows they were deliberate small interfaces/adapters over portable principles.
- UKLOK-specific attribution, session protocol, private skill upstream, and product provenance remain excluded from the portable kernel.

## [0.2.1] - 2026-11-05

### Fixed

- Real nested `dependabot/*` and `renovate/*` branches now satisfy the branch contract.
- Authentic Dependabot PRs may keep Dependabot's generated body while conventional PR titles remain required.
- Mechanical Dependabot updates that change only version refs on workflow `uses:` lines no longer require a false foundation SemVer/changelog mutation.

### Security

- Automation exceptions are bound to GitHub event identity (login, numeric bot ID, bot type), matching head ref, and same-repository provenance; branch naming alone cannot obtain the exception.
- Dependabot's SemVer exemption fails closed if any changed file is outside the allowed workflow paths, any changed line is not a `uses:` reference, or the action target itself changes.

## [0.2.0] - 2026-11-05

### Added

- One-shot child-repository birth lifecycle with explicit factory, unborn, conflict, and born states.
- User-in-the-loop discovery → exploration → definition contract for establishing project identity and the first independently verifiable iteration.
- Durable `PROJECT.md` postcondition and project-facing README transition after acceptance.
- README landing/index contract: plain-language orientation, a primary `Start here` path, intent-oriented navigation to natural owners, and ongoing reconciliation when project-facing reality changes.
- Birth-state validation that rejects premature scaffold deletion, accidental replay, incomplete retirement, and dangling agent-facing activation.
- Lifecycle exception so retiring template scaffolding in a child does not masquerade as a foundation semantic version change.

### Changed

- The foundation now treats ephemeral initialization as a core invariant: scaffolding must retire after durable local ownership exists.
- The root README is now a maintained landing projection rather than a technical mirror or static birth artifact.
- Repository workflow accepts the `init` change type for initialization work.

## [0.1.0] - 2026-11-05

### Added

- Portable abstraction of the causal/evidence, promotion-pressure, ownership, next-mind, capsule, integration, measured-reach, and explicit-authority principles.
- Machine-readable foundation invariants and pressure matrix.
- Self-contained validation, pressure tests, and unit tests using the Python standard library.
- Idempotent GitHub repository governance bootstrap/check script.
- Desired-state branch ruleset protecting the default branch through pull requests, review, thread resolution, linear history, force-push/deletion prevention, and the `foundation` status check.
- Foundation version/change contract and pull-request discipline.
- Provenance and coverage map separating source-derived principles from new implementation synthesis.
