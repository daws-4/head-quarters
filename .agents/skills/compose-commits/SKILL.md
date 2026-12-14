---
name: compose-commits
description: >
  Organize completed working-tree changes into clean, atomic Git commits.
  Use when the user asks to commit, compose commits, prepare changes for review,
  or finish a coding task by committing its changes.
metadata:
  title: Compose commits
---

# Compose Commits

Create a clean Git history directly from the completed working-tree changes.

## Goals

- Each commit represents one coherent intent.
- Keep unrelated changes in separate commits.
- Prefer reviewable, independently understandable commits.
- Preserve all working-tree changes.
- Never rewrite existing history unless explicitly requested.
- Never use `git add -A`.

## 1. Understand the repository

Inspect:

```bash
git status --short
git diff
git diff --cached
git log -20 --pretty=format:'%s'
```

Use recent commit messages to infer the repository's existing message convention.

Do not assume Conventional Commits unless the existing history uses them.

## 2. Identify ownership of changes

Distinguish:

- changes produced by the current task
- changes that existed before the task
- unrelated user changes

Never commit unrelated or pre-existing user changes without explicit permission.

## 3. Build a commit plan

Analyze the complete diff before staging anything.

Group changes by semantic intent rather than merely by filename.

Test each proposed group: could one part be reviewed, adopted, or reverted
without the others and still deliver a useful result? If so, split it. Sharing
a directory, task, or initial import is not a dependency. Independently useful
skills or tools normally deserve separate commits; keep each one's required
resources with it.

Good boundaries include:

- schema/data model change
- backend implementation
- API contract
- UI behavior
- tests for a particular behavior
- documentation
- configuration/infrastructure
- refactor independent from behavior change

Tests should normally accompany the behavior they validate rather than live in a
generic "tests" commit.

Minimize fragmentation within one intent, not the number of commits across
independent intents. Combine changes when separation would leave an incomplete
or broken result. State the proposed boundaries briefly before staging.

## 4. Handle overlapping files

A file may belong to multiple logical commits.

When changes can safely be separated by hunk, stage only the relevant hunks.

Do not restructure working code merely to make Git history prettier.

If hunks cannot be separated safely, keep the dependent changes together.

## 5. Validate every proposed commit

Before creating each commit:

```bash
git diff --cached
git status --short
```

Verify that the staged diff:

- contains only the intended logical change
- does not contain secrets or environment files
- does not accidentally include unrelated changes
- is internally coherent

Run appropriate tests/checks when practical before committing.

## 6. Commit

Match the repository's existing message style.

Messages should explain the intent of the change, not enumerate files.
Name the specific capability or behavior in the subject. Add a body when the
purpose, resulting behavior, or reason for grouping needs explanation. Broad
labels such as "initial setup" do not explain several independent capabilities.

A commit is a retrieval unit: its subject is the door; its body explains the causal change. Where the repository uses Conventional Commits, preserve its grammar and the project attribution contract. A meaningful body answers why this change exists, what became true, and what remains unverified. Do not recycle identical procedural boilerplate across unrelated commits. A later reader should recover the intent without opening the originating chat.

## Attribution and measurable provenance

Git history should preserve not only **what** changed, but enough identity provenance to measure which human, agent, or model introduced changes and how those changes survive over time.

Before committing, read [the attribution reference](references/attribution.md) and the active `.agents/ATTRIBUTION.md`. On the canonical factory, that file owns the established UKLOK maintenance mapping. In a generated child with `policy_state: factory`, do not publish persistent project commits: complete birth and replace it with the accepted project policy first.

Keep these dimensions distinct:

- forge/OAuth actor;
- Git author;
- Git committer;
- logical agent identity;
- actual model identity when observable;
- compact subject signature.

Do not infer one from another. A shared or personal GitHub account is not proof of which agent/model produced a change.

When the project requires a visual signature, keep it in the subject where history remains glanceable, for example `type(scope): <signature> <imperative intent>`. Preserve machine-readable agent/model trailers required by the project contract as well; the visual marker is an index, not a substitute for structured provenance.

Use `scripts/commit_policy.py` as the executable validator when the repository provides it; local Git entrypoints and PR tests should reuse that owner rather than reimplementing the contract.

If the execution surface cannot set required Git author/committer metadata, do not fabricate compliance. Preserve only the accepted signature/trailer evidence the surface can truthfully write and report the capability gap according to the project policy.

Do not:

- use `--no-verify`
- use `--force`
- amend existing commits unless explicitly requested
- rebase or rewrite published history unless explicitly requested

## 7. Repeat

Continue staging and committing logical groups until all changes belonging to
the current task have been committed.

Leave unrelated changes untouched.

## 8. Verify the result

Run:

```bash
git status --short
git log --oneline -n <number-of-created-commits>
```

Report:

- commits created
- remaining uncommitted changes, if any
- tests/checks executed

Check that each resulting commit matches its planned boundary and that its
message explains its own contribution without the surrounding conversation.
