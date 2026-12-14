---
name: capsule-mr
description: >-
  Use when opening or reviewing a merge/pull request that is one slice of a
  larger outcome — the review must be independently understandable, mergeable,
  and reversible. Do not use for the parent ledger issue itself.
metadata:
  title: Capsule MR
---

# Capsule review (MR/PR)

One intent, one review, evidence on the ticket.

## Test

Could this MR/PR merge, revert, or stall without breaking unrelated capsules? If the description needs the author’s laptop or private chat to mean anything, it is not a capsule.

## Steps

1. Link the ledger (`Part of #n` or the forge equivalent). Name only real **dependencies**. Done when a reviewer can open the parent and required predecessor evidence without asking.
2. Write **Outcome** in domain language (what is now true), then **Changes** (what the diff did). Done when deleting filenames still leaves a true sentence.
3. Write **Acceptance** as commands plus what passed (not “tested locally”). Done when a stranger can re-run the list on a fresh checkout.
4. Write **Boundaries** — what this MR does not add, claim, or waive. Done when out-of-scope work has a later capsule or an explicit deferral on the ledger.
5. Write **Rollback** — revert vs data left behind. Done when merge does not imply silent destroy of local state.
6. Target the ledger's **integration line**, not default, unless this review request is the release/integration move itself. Keep that final review draft until required capsules are in. Done when the target ref matches the ledger.

## Not this

- Restating the diff in a new section order.
- Claiming the whole parent outcome done because this capsule is green.
- Hiding inherited risk (say it; do not waive it here).
- Collapsing a multi-capsule train into one opaque default-branch change.

