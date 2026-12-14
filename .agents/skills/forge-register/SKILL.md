---
name: forge-register
description: >-
  Use when starting implementation, pushing to default, or skipping review —
  the next change needs an issue, a branch, and an MR. Do not use for
  read-only inspection or a comment on an existing thread.
metadata:
  title: Forge register
---

# Forge register

The repository's forge is the integration house. The default branch is not a scratch pad.

## Test

Could a stranger name the change, find its issue, and review a branch without asking which box it was typed on? If the only proof is a direct push to default, the forge did not run.

## Work item as executable brief

Write the issue as though created immediately after the user's request. Keep **outcome, essential input, bounded scope and verifiable result** in it. Move shared collaboration mechanics into linked protocol/skill files; put unique execution identifiers and status into the manifest. Avoid replaying the conversation's discovery history or listing unrelated systems the implementer must not touch.

## Steps

1. Open or reuse a work item / issue that states the **outcome** and **boundary**. Done when the URL exists before the first implementation commit.
2. Branch from the agreed integration line (often a release branch, never silent default). Done when `git status -sb` shows that branch, not `main`/`master` with untracked surgery.
3. Open a review request (MR/PR) that links the issue (`Closes`, `Part of`, or `Related`), titled in the repository convention, assigned to yourself, with the repo/group owner or designated human as reviewer. Use forge-native operations when a generic review tool cannot set required metadata. Done when the review URL is in the issue thread and it carries the required title, assignee, and reviewer.
4. Record progress on the issue (checklist, comment with MR link). Done when the ledger, not chat, shows the state.
5. Merge only after review. Publishing or mirroring happens after the house accepts the change. Done when default moves through a reviewed MR/PR, not a direct push.

## Not this

- Direct push to default “because it is faster.”
- A chat message as the only plan.
- Closing the parent issue because one capsule merged.
- A review request with missing required assignee/reviewer metadata or a title that violates the repository convention.
- Copying one project's filenames, stack, or release vocabulary into another product.

