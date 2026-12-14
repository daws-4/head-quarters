# AI Exchange Foundation

A portable repository kernel for projects, organizations, products, investigations, and ideas that need a **solid operating floor before domain-specific machinery is added**.

This repository is intentionally small at the center. It preserves reusable causes rather than the incidents that revealed them:

- evidence and authority stay distinct;
- consequence earns pressure;
- truth has one natural owner;
- ownership implies bounded stewardship;
- software is shaped from ownership before implementation; refactoring is a behavior-preserving recovery path, not the default design process;
- structure is an index for the next mind;
- work is split into independently verifiable capsules;
- plans are recomputed from current reality;
- completion is proved against the real claim;
- repository governance is desired state, not tribal knowledge;
- lean re-entry is repository-owned: an AGENTS anchor ignites discovery and REJOIN resumes from accepted reality;
- Git history is part of the memory index: semantic commits preserve intent and causal meaning;
- project birth defines agent/model attribution separately from the forge account, including a compact signature that makes one-line history glanceable and structured provenance that remains measurable.

The repository is designed to become a GitHub **template repository**, but GitHub template copies do not carry repository rulesets/settings with them. Therefore the desired governance state is stored in-repo and applied idempotently by `bootstrap/github_repo.py`. Organization-level rulesets should replace per-repository provisioning when an organization is the natural owner.

## New-project lifecycle

A child repository created from this template starts with a **one-shot birth bootstrap**. The normal agent entrypoint detects that state before ordinary work.

The first agent collaborates with the user through discovery → exploration → definition, produces a durable `PROJECT.md` plus an independently verifiable first iteration, defines the project's agent/Git attribution policy in `.agents/ATTRIBUTION.md`, and only then retires the temporary bootstrap trigger. The canonical template itself remains in a dormant factory state so future children still inherit the mechanism.

After birth, the project keeps the foundation but owns its own identity, README, evidence, decisions, implementation, and work tracker.

The child README is not expected to preserve this template's technical tour. It becomes the project's default end-user landing surface: concise plain-language orientation, a clear starting path, and an intent-oriented index into the project's natural content owners. It should evolve when the project's user-facing reality changes while avoiding duplication of deep implementation/governance detail.

## Start here

For humans and agents:

1. Read [`AGENTS.md`](AGENTS.md); pointing an agent at that file is a lean ignition signal, not a request to replay these docs in chat.
2. Orient from the project README/`PROJECT.md`/assigned issue, then widen only enough to find existing owners, interfaces and credible alternatives.
3. Load only the applicable skill(s) from [`.agents/skills/`](.agents/skills/README.md). Software design/implementation/review loads `ownership-first-engineering`; repository adapters are added only when Git is actually being mutated.
4. Work through an issue → branch → pull request unless the repository is in its one-time bootstrap state; compose repository changes into semantic commits before review.
5. Run:
   ```bash
   python3 scripts/verify_foundation.py
   python3 scripts/pressure_test.py
   python3 -m unittest discover -s tests -v
   ```
   On Windows, use `py -3` wherever these commands say `python3`.
6. Before declaring the repository hardened, verify the remote:
   ```bash
   GH_TOKEN=... python3 bootstrap/github_repo.py --repo OWNER/REPO --check
   ```

## Three layers

### 1. Foundation kernel

`FOUNDATION.md`, `foundation/`, `AGENTS.md`, and `.agents/skills/` define the reusable reasoning and coordination layer.

### 2. Governance enforcement

`governance/`, `.github/`, `scripts/`, and `bootstrap/` make the kernel executable through validation, pull-request gates, version discipline, and GitHub ruleset desired state.

### 3. Project-owned surfaces

The project created from this template owns its project contract, product code, research, decisions, evidence, operational systems, and domain-specific workflows. Do **not** create a parallel register merely because the template exists. Extend the natural owner already present.

## Headquarters and Core

This repository is **Headquarters (HQ)**, the control plane. The project itself, meaning its code, tests and runtime configuration, lives in **Core**, the execution plane, mounted at `core/` as a Git submodule with its own history.

- **HQ directs.** It owns problem interpretation, evidence, decisions, task decomposition and integration state. It accepts Core work by pinning the exact Core commit (`git add core` plus a commit): that pin is the integration record.
- **Core executes.** It owns implementation and the proof that it works. Its own `AGENTS.md` and `README.md` inside `core/` define its loop, and it links back to HQ instead of copying HQ planning.

Clone HQ with Core included:

```bash
git clone --recurse-submodules https://github.com/daws-4/head-quarters.git
```

A clone made without submodules can fetch Core later with `git submodule update --init`.

`.gitmodules` points Core at `../core.git`, relative to HQ's own remote, so `OWNER/<hq-repo>` resolves Core to the sibling repository `OWNER/core`. To start a project from this template, create two empty repositories under the same owner (HQ with any name, Core named `core`) and move both sides there:

```bash
git clone --recurse-submodules https://github.com/daws-4/head-quarters.git my-project
cd my-project
git remote set-url origin https://github.com/OWNER/my-project.git
git submodule sync              # core/ now follows to https://github.com/OWNER/core.git
git -C core push -u origin main
```

Then point an agent at `AGENTS.md`. The clone is an unborn child, so birth defines the project before HQ's first push. If Core must live under another name, use `git submodule set-url core <url>`, which also updates `origin` inside `core/`.

## Bootstrap boundary

The first commit that seeds an empty repository is necessarily outside branch protection because the protected branch and its required workflow do not exist yet. Immediately after the one-shot project birth:

1. run the local validators;
2. apply the repository settings/ruleset with `bootstrap/github_repo.py --apply`;
3. run `--check`;
4. make all later changes through pull requests.

That bootstrap exception is one-time and explicit. It must not become an everyday bypass.

## Version

The foundation contract version is stored in [`FOUNDATION_VERSION`](FOUNDATION_VERSION). Changes to foundation/governance surfaces require a SemVer bump and a matching [`CHANGELOG.md`](CHANGELOG.md) entry.
