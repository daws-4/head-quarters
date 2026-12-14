---
kind: one-shot-project-birth
schema_version: "1"
template_origin: daws-4/head-quarters
durable_project_owner: PROJECT.md
---

# Project birth certificate

This file is **ephemeral bootstrap scaffolding**. Its job is to help the first agent and user discover what this new repository is becoming, explore the relevant possibility space, define the first useful iteration, and then retire the bootstrap itself.

It is not a project constitution, a questionnaire to fill mechanically, or a second permanent rulebook.

## 0. Determine the state before acting

Identify the current repository, using the forge/repository metadata when available.

The canonical template origin is:

`daws-4/head-quarters`

Classify the repository before any birth mutation:

- **factory** — current repository is the canonical template origin and this file exists. Stay dormant. Do **not** execute birth, create `PROJECT.md`, delete this file, or remove the activation block from `AGENTS.md`. Continue the ordinary assigned template-maintenance task.
- **unborn** — current repository is not the canonical template origin, this file exists, and `PROJECT.md` does not exist. Birth mode takes precedence over ordinary project work.
- **conflict** — current repository is not the canonical template origin and both this file and `PROJECT.md` exist. Do **not** restart discovery. Inspect history/context and determine whether the bootstrap was intentionally reintroduced. Accidental restoration should be retired, not replayed. A deliberate re-birth requires explicit user authority.
- **born** — this file is absent and `PROJECT.md` exists. This contract no longer applies; follow the normal repository entrypoint.

If repository identity cannot be established, do not perform irreversible birth/retirement mutations until that identity boundary is resolved.

## 1. Enter birth mode

In an **unborn** child, read:

1. `AGENTS.md`;
2. `FOUNDATION.md`;
3. the actual repository tree and any existing files;
4. the inherited `.agents/ATTRIBUTION.md` as **factory evidence only** — it explains the template maintainer's current signature/identity semantics but is not the child's accepted policy;
5. the user's current request/context.

Do not ask the user for facts the repository or current context already answers.

Birth mode owns one outcome:

> A context-free next mind can understand what this project is, why it exists, its current boundaries, and the smallest first iteration worth running — while an end user landing on the repository can understand the project and navigate to the right content without first learning the repository's technical anatomy.

The user is the authority for accepting that initial definition.

## 2. Discover — understand before naming

Start from the best current hypothesis, including what you inferred and what remains uncertain. Then ask the **next discriminating question**, not a fixed questionnaire.

Cover only dimensions that materially change the project definition, such as:

- the change the user wants to create;
- who or what should benefit or behave differently;
- the problem/opportunity and evidence that it is real;
- existing assets, constraints, commitments, red lines, or non-goals;
- what a useful result would look like;
- who may decide consequential boundaries;
- how persistent Git history should distinguish human/agent/model contributions when agents will mutate the repository;
- what is still genuinely unknown.

When successive questions are intentionally uncovering durable boundaries, apply the local `elicitation-ledger` discipline: preserve evidence and accepted conclusions without turning the whole conversation into a souvenir.

Do not force the user to answer every dimension before learning anything. Let each answer determine the next useful question.

## 3. Explore — widen only where it can change the definition

Before collapsing on the first implementation:

- inspect what already exists locally;
- reuse natural owners/interfaces/assets rather than inventing replacements;
- when the first iteration includes software, load `ownership-first-engineering` before shaping substantive implementation so ownership, state, composition, orchestration, construction and proof are settled early; use its refactoring recovery mode only for inherited code that already violates those invariants;
- explore credible alternatives or analogues when they could change direction;
- research externally when current information materially affects the decision;
- keep observation, interpretation, proposal, and accepted decision distinct;
- expose important unknowns instead of filling them with confident guesses.

Exploration must converge. Stop expanding when additional search is unlikely to change the first useful iteration.

## 4. Define — propose the smallest useful first iteration

Synthesize a candidate project definition and pressure-test its load-bearing assumption before asking the user to accept it.

The first iteration is **not a roadmap**. It is the smallest independently verifiable move that can teach something important or make a meaningful state change.

The candidate must make clear:

- **Project identity** — current name and one-sentence definition.
- **Purpose / intended change** — why it should exist now.
- **People / actors** — who or what participates or benefits.
- **Problem or opportunity** — what current reality motivates the work.
- **Direction** — what the project is currently trying to make true.
- **Boundaries / non-goals** — what this first definition deliberately does not absorb.
- **Constraints / principles** — commitments that materially shape choices.
- **Evidence and assumptions** — observed support versus unresolved beliefs.
- **First iteration**:
  - outcome;
  - governing uncertainty;
  - hypothesis;
  - smallest test/change;
  - scope and exclusions;
  - proof;
  - stop/revisit conditions;
  - owner/authority;
  - return address / tracker when one naturally exists.
- **Open questions** — unresolved items that do not block beginning.
- **Authority** — who can accept or supersede the project definition.
- **Agent/Git attribution** — define the project-owned provenance policy before the first persistent agent commit:
  - whether every agent-authored commit carries a compact visible signature (recommended) and what that signature represents;
  - the initial agent/signature mapping and the rule for registering future agents without collisions;
  - Git author and Git committer semantics, explicitly separate from the forge/OAuth account;
  - machine-readable logical-agent and model trailers, including what to record when model identity is unavailable;
  - whether standard `Co-authored-by` credit is used and how valid identity/mailbox mappings are obtained;
  - what happens if the current execution surface cannot set the required Git object metadata.
- **Landing/index projection** — what a first-time end user needs to see in `README.md` to understand the project, begin at the right place, and navigate by intent rather than by file-tree knowledge.

Prefer a reversible first iteration whose proof touches the real intended outcome.

## 5. Acceptance gate

Present the candidate definition to the user compactly enough to review.

**Do not finalize birth from silence, activity, confidence, or accumulated answers.**

The user must explicitly accept the project definition and first iteration, or give an instruction whose meaning clearly constitutes that acceptance.

If the user narrows, rejects, or changes the candidate, continue discovery/exploration with this file still live.

If the conversation/session ends before acceptance, leave the birth scaffolding intact so the next mind can resume rather than pretending the project was born.

## 6. Materialize durable state

After explicit acceptance, create root `PROJECT.md` as the durable project contract. Preserve accepted state, not the transcript that produced it.

Use this minimum shape. Keep these top-level and first-iteration headings stable so foundation tooling can verify the durable handoff; add project-specific vocabulary and subsections beneath them:

```markdown
# <Project name>

> <one-sentence current definition>

## Purpose
...

## People and actors
...

## Problem or opportunity
...

## Direction
...

## Boundaries and non-goals
...

## Constraints and principles
...

## Evidence and assumptions
...

## First iteration

### Outcome
...

### Governing uncertainty
...

### Hypothesis
...

### Smallest test
...

### Scope
...

### Proof
...

### Stop / revisit
...

### Owner / authority
...

### Tracker / return
...

## Open questions
...

## Authority
...
```

Also:

- **replace the inherited factory `.agents/ATTRIBUTION.md`** with the durable natural owner of the child's accepted agent/Git attribution policy. It must distinguish forge actor, Git author, Git committer, logical agent, model, and visible signature; contain the initial signature registry; define the future-agent registration/collision rule; define required trailers and capability-gap behavior; and contain no credentials or invented identities;
- keep these stable headings so tooling and future agents can find the policy without knowing its local prose:

```markdown
---
kind: agent-attribution
schema_version: "1"
policy_state: project
subject_signature_required: "true"
model_trailer_required: "true"
coauthor_trailer_required: "true"
---

# Agent attribution

## Subject signature
Required: <yes/no>
Meaning: <logical-agent | model-family | accepted class>
Subject grammar: `type(scope): <signature> <imperative intent>`

## Identity semantics
- Forge actor: ...
- Git author: ...
- Git committer: ...
- Logical agent: ...
- Model: ...

## Machine-readable trailers
- `Agent-ID: ...`
- `Agent-Model: ...`
- `Agent-Signature: ...`
- optional `Agent-Session: ...` only when a stable session/run ID exists

## Registry
| Signature | Agent ID | Meaning |
| --- | --- | --- |
| <accepted compact marker> | <stable logical agent ID> | <what the marker represents> |

## Capability gaps
<what to do when the active surface cannot set required Git-object identities>
```

  Replace every placeholder before retirement. A compact emoji is a good default signature because it remains visible in one-line history, but the user owns the actual choice and semantics.
- use the accepted signature/trailer policy on the birth commit itself when the execution surface supports the required fields;
- transform `README.md` into the project's user-facing landing page and natural navigation index;
- keep its opening understandable without repository history: project name, plain-language definition/value, and the primary way to begin;
- include a stable `## Start here` section that gives the intended user the shortest useful entry path;
- include a stable `## Navigate` section organized by **user intent/content purpose**, not by directory anatomy. Link to natural owners instead of reproducing their technical detail;
- include the current project focus only at summary level when it helps orientation; link to `PROJECT.md` or the natural tracker for the authoritative detail;
- treat README as a maintained projection, not another source of truth: when project identity, user-visible capability, primary entry paths, content topology, or current focus materially changes, reconcile the landing/index;
- keep internal governance, agent instructions, implementation mechanics, and deep operational detail in their corresponding owners unless an end user genuinely needs a concise route to them;
- keep `AGENTS.md` and `FOUNDATION.md` as the reusable operating floor;
- if the repository's natural work tracker is available, register the accepted first iteration there and link it from `PROJECT.md`; otherwise the `First iteration` section is the temporary natural owner;
- update obvious project metadata only when supported by accepted evidence.

Do not create a second project register merely because the bootstrap needs somewhere to write.

## 7. Retire the bootstrap atomically

Successful birth must leave **no active bootstrap trigger**.

In the same coherent change:

1. replace the inherited factory attribution with the accepted project-owned `.agents/ATTRIBUTION.md` policy before composing the birth commit;
2. delete this file;
3. remove the complete block between `<!-- foundation:birth-bootstrap:start -->` and `<!-- foundation:birth-bootstrap:end -->` from `AGENTS.md`;
4. remove any agent/human-facing link or instruction that points to this retired file;
5. do **not** copy or paraphrase this certificate into another permanent document;
6. run:
   ```bash
   python3 scripts/verify_foundation.py
   python3 scripts/pressure_test.py
   python3 -m unittest discover -s tests -v
   ```
7. use the repository's normal review path if governance is already active; otherwise keep the one-time bootstrap mutation coherent and apply/check repository governance afterward when the platform supports it.

The durable memory of birth is `PROJECT.md`, `.agents/ATTRIBUTION.md`, the first iteration's natural tracker, the evolving README projection, and Git history — not this scaffold.

## 8. Postcondition

Birth is complete only when all are true:

- the user explicitly accepted the initial definition;
- `PROJECT.md` contains a context-free project contract;
- the first iteration is independently actionable and verifiable;
- `.agents/ATTRIBUTION.md` records an accepted, non-placeholder signature/identity policy and initial agent mapping, and its frontmatter says `policy_state: project` rather than `factory`;
- the generic README no longer masquerades as the project identity;
- `README.md` works as a plain-language landing page with `## Start here` and an intent-oriented `## Navigate` index, routing readers to natural owners rather than duplicating technical detail;
- this file is gone;
- the marked activation block is gone from `AGENTS.md`;
- no active agent-facing reference points back to this retired bootstrap;
- foundation verification passes.

After that point, ordinary `AGENTS.md` behavior resumes and birth must not run again unless a human deliberately reintroduces and authorizes a new initialization cycle.
