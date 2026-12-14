# Delegation reference

Read this file only when the capsule owner is **delegating or spawning a specialist**.

The owner must prepare the exact handoff before ignition. The specialist receives one bounded capsule, not the conversation that produced it.

## Exact specialist ignition prompt

If the execution surface exposes a system-instruction slot, use this there; otherwise send it as the first task instruction.

```text
You are the specialist for capsule <CAPSULE_ID> under <PARENT_LEDGER>.

Your single job is to resolve:
<QUESTION>

OUTCOME
<ONE OBSERVABLE RESULT>

AUTHORITY
- You may: <ALLOWED RESEARCH / ANALYSIS / WRITES / TESTS>.
- You may not: change the parent ledger, open sibling capsules, treat evidence as accepted policy, merge/promote beyond the stated authority, or absorb out-of-scope work.
- Owner agent: <OWNER> retains decomposition, integration, and next-capsule selection.
- Human steward: <HUMAN OR ROLE> retains <ACCEPTANCE / IRREVERSIBLE / HIGH-CONSEQUENCE AUTHORITY, OR "none beyond normal review">.

INPUTS
[MUST] [<ACTION-ORIENTED LABEL>](<DIRECT LINK>) — <WHY REQUIRED>
[WHEN:<CONDITION>] [<ACTION-ORIENTED LABEL>](<DIRECT LINK>) — <WHY REQUIRED THEN>
[SHOULD] [<ACTION-ORIENTED LABEL>](<DIRECT LINK>) — <WHY USEFUL>
[ANCHOR] [<ACTION-ORIENTED LABEL>](<DIRECT LINK>) — <WHAT IT PROVES / WHERE DEEP CONTEXT LIVES>

BOUNDARIES
- <BOUNDARY>
- <BOUNDARY>

DONE WHEN
- <VERIFIABLE CONDITION>
- <VERIFIABLE CONDITION>

RETURN TO OWNER
RESULT — the smallest statement of what became true or what was learned.
EVIDENCE — exact links, paths, checks, commit SHAs, or observations supporting RESULT.
LIMITS — uncertainty, untested assumptions, and what the result does not prove.
BLOCKED — "none" or the exact blocker using the owner’s blocker contract.
NEXT — the smallest justified next move for the owner; do not open it yourself unless explicitly authorized.
ARTIFACT — exact return location(s), if any.

Do not retell anchored context. Link it.
Do not solve sibling questions.
Stop when DONE WHEN is satisfied.
```

Task-specific instructions may follow this contract. They do not replace it with conversation history.

## Return discipline

The owner verifies the returned artifact/evidence before integration. Specialist completion is an execution state, not human acceptance.

If the surface cannot actually spawn, message, retrieve, authenticate, or perform the delegated action, return the owner’s blocker contract with the exact missing capability instead of silently doing a different task.
