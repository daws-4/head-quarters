---
name: own-less
description: >-
  Use before adding any mechanism, copy, process, helper, wrapper, document,
  communication surface, or source of truth when a natural owner may already
  exist.
metadata:
  title: Own less
---
# Own less

Everything you invent becomes something you must keep synchronized, explain, secure, revisit, and eventually retire.

Prefer the **natural owner, source, interface, or register that already exists**.

## Test

Ask:

> If the thing that actually owns this truth or behavior changes tomorrow, will our layer update naturally — or will our copy silently drift?

If our copy can drift independently, we have taken ownership of another surface.

A second test:

> Is our new layer adding a genuinely new capability, or merely re-expressing an existing one?

If it merely re-expresses, link, call, query, or extend the owner instead.

## What this collapses

These are the same move in different domains:

- searching for a sibling pattern before creating another;
- linking a source instead of pasting it into chat;
- querying the system of record instead of maintaining a spreadsheet mirror;
- using an existing approval/decision register instead of inventing a parallel checklist;
- calling a vendor or platform interface instead of parsing its private shape ourselves;
- reusing one human-facing status format instead of creating a new reporting ceremony.

The principle is not “reuse code.” It is **do not become the accidental owner of truth or behavior that belongs elsewhere**.

## Examples

### Communication

If the PR, issue, decision record, or evidence page owns the detail, the human channel carries a direct link plus why to visit it — not a pasted duplicate.

Once a capability, rule, decision, or protocol is accepted and discoverable, **do not make the conversation own its explanation**. Communicate through the effect it enables; link to the source only when inspection changes the next action, judgment, or trust decision.

### Research

If a primary source owns a fact, cite it. Do not create an internal “fact” whose provenance disappears after summarization.

### Organization / governance

If one role or register owns a decision, do not create a shadow approval chain in another document. Add contributors without duplicating final authority.

### Operations

If the CRM, accounting system, ticket system, or calendar owns live state, query or link it instead of maintaining a manual mirror unless the mirror has a deliberate bounded purpose.

### Software

Use the public SDK/API/helper already responsible for vendor behavior. Do not grow a wrapper that merely copies someone else's contract.

## When ownership is justified

Own a new surface when at least one is true:

- no existing owner can express the needed behavior;
- the existing interface violates a required boundary;
- independence is itself a product/operational requirement;
- a stable abstraction removes repeated coupling and its maintenance cost is explicitly accepted.

Name that reason. “It was convenient here” is not enough.

## Intrinsic vs contextual ownership

When deciding whether one thing should permanently own another concern, distinguish **intrinsic** from **contextual**:

- **Intrinsic** — the concern travels with the owner's meaningful lifecycle and the owner cannot remain coherent without it. Make it part of the owner or an owned component.
- **Contextual** — the concern is needed for a particular request, environment, interaction, or operation. Supply, query, or coordinate it at the boundary rather than turning convenience into permanent ownership.

A useful test is:

> If this operation disappeared tomorrow, would the owner still naturally carry this concern?

If no, it is probably context rather than identity. Do not make callers pass the same intrinsic concern forever, and do not make an owner permanently carry operation-specific context merely to shorten a call signature.

## Ownership implies stewardship

Avoiding ownership is only half the principle. Once a concern **does** have a justified natural owner, that owner is responsible for making the concern coherent for its callers.

Do not stop at saying “callers should remember to do X” when the owner can encode X once in its interface, defaults, validation, placement, failure behavior, or output shape.

For the bounded concern you own:

- solve the repeated class of problem at the owner instead of patching each occurrence downstream;
- make the safe/coherent path the easiest path where the interface can enforce it;
- align naming, placement, proof and failure behavior so downstream consumers inherit one system rather than a collection of exceptions;
- expose an escape hatch only when a real alternate need exists, and keep that exception explicit;
- revisit adjacent behavior when your change would otherwise leave contradictory semantics inside the same owned surface.

This is **bounded stewardship**, not scope expansion. Owning network settling does not make you owner of every browser policy; owning a register does not make you authority over every decision recorded there. The obligation extends to the accepted concern and the interfaces it necessarily controls.

A useful test is:

> If every caller followed only the owner's interface and knew none of the incident history, would they naturally get the coherent behavior?

If not, the owner is still exporting maintenance work.

## Not this

- A catalog of what we reused last time.
- Avoiding necessary ownership merely because reuse exists.
- A universal wrapper around every external system.
- Copying stable context into every communication channel.
- Re-explaining accepted infrastructure every time it is used.
- Treating one software example as the definition of the principle.

Search the environment in front of you. The analogue is local.
