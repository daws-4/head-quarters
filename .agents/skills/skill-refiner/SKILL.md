---
name: skill-refiner
description: Refine a new skill draft or an existing skill by improving its instructions, discovery, and resource architecture around observable outcomes. Use when asked to upgrade, reorganize, simplify, or diagnose an ineffective skill; ordinary execution of the skill's domain task does not require refinement.
metadata:
  title: Skill refiner
---

# Skill Refiner

Make the skill more likely to produce its intended result with less unnecessary context and maintenance. Refine the mechanism that causes good work; a shorter file or a richer directory tree is not itself an improvement.

## Establish what must work

Read the target skill and inspect its resource tree, invocation metadata, and relevant local conventions. Follow links and inspect resource callers before moving or removing anything. For a new draft, work from the intended requests and available domain evidence. Ask for the target or outcome only when it cannot be inferred.

Identify the requests the skill should handle, what successful work would visibly produce, and the nearby requests it should leave alone. Distinguish observed failures from suspected weaknesses. Existing working behavior, non-obvious domain constraints, and explicit user choices form the baseline to preserve.

Connect each proposed change to a decision or outcome: missed discovery, wrong mode selection, buried requirements, repeated manual mechanics, conflicting instructions, or unnecessary context. If the current structure already serves the task, retain it. A review request calls for findings; a refinement request calls for implementing justified changes within the authorized scope.

## Extract the cause

For each instruction worth changing, ask what makes it useful beyond the incident that produced it.

- Retain the least abstract guidance that reliably causes the outcome. A concrete domain invariant may matter more than a broad principle.
- Remove an incident's names and dates mentally. If the rule loses its meaning, recover the underlying decision criterion or omit it. Keep exact identifiers when execution actually depends on them.
- When instructions govern the same decision and share a success condition, consolidate them at their common owner. Preserve distinctions that change behavior.
- Replace generic advice, duplicated policies, and accumulated exceptions with the relevant constraint, trigger, or stopping condition. Do not turn one failure into a universal prohibition.
- Give judgment room where approaches are interchangeable; specify mechanics where deviation would cause a concrete failure.

Extend the target's existing vocabulary and interfaces. Do not transplant the source skills' prose or create a parallel workflow merely to make the refinement visible.

## Choose the smallest useful architecture

Choose components independently according to their job. These are options, not a maturity ladder or required directory layout.

| Need | Placement | Decision criterion |
| --- | --- | --- |
| Accurate selection | `name` and `description` in frontmatter | Name the capability and activation context; add a boundary only to prevent likely misrouting. |
| Shared purpose and decisions | `SKILL.md` body | Keep the common workflow, essential constraints, and completion criteria available on every invocation. A single file may be sufficient. |
| Substantial conditional detail | `references/` | Separate modes, schemas, or procedures only when some tasks can skip them. Link each resource where the decision to read it occurs. |
| Repeated or fragile mechanics | `scripts/` | Reuse existing tools first. Add executable logic when determinism or avoided repetition justifies maintaining it. |
| Material used in the output | `assets/` | Store templates, images, or starter files that will be copied or adapted, rather than read as instructions. |
| UI or invocation settings | `agents/openai.yaml` | Keep metadata aligned with discovery and preserve existing policy and dependency fields. |

Keep each fact in one maintained place. Moving prose to a reference provides no context benefit if every invocation still loads it. Keep essential constraints in the entrypoint; route substantial conditional detail with a clear reading trigger. Avoid empty directories, decorative examples, and auxiliary documentation with no consumer.

Split into separate skills only when capabilities need independent discovery and outcomes; use internal routing for modes of one capability. Renames, splits, and cross-skill consolidation require checking affected links and invocation surfaces and staying within the user's requested scope.

## Run a coherence pass for structural refinements

A skill change can be locally correct and still leave the system teaching contradictory behavior.

When the refinement changes a **cross-domain structural rule** — for example ownership, placement, discovery, evidence shape, delegation, or handoff — inspect the surfaces through which that rule is encountered:

1. **Discovery** — skill frontmatter, the local skill index and the repo entrypoint that routes agents to it.
2. **Callers** — skills, references, templates, scripts or protocols that explicitly depend on the changed rule.
3. **Adjacent owners** — nearby skills that govern another side of the same decision. Do not duplicate the new prose; align the boundary and link to the natural owner.
4. **Examples and defaults** — representative structures or mechanics that would visibly contradict the refined rule if left unchanged.
5. **Return path** — the issue/ledger that owns any consequence too broad for the current capsule.

Fix contradictions that are necessary for the refined skill to be truthfully discoverable and usable. Do **not** turn this into permission for an unbounded repository cleanup. When the new lens reveals several independently reviewable consequences, register them under an integration ledger and keep the current skill refinement small.

A useful completion test is:

> If a new agent followed the repository's normal discovery path and never saw the incident that triggered this refinement, would the surrounding system lead it toward the same behavior?

If the answer is no, the refinement is still exporting rediscovery work.

## Apply and verify

Make the smallest coherent change that addresses the diagnosis. Preserve unrelated content, supported metadata, invocation policy, dependencies, and operational permissions. For new skills, use normal automatic discovery unless the user requests otherwise. Refining instructions does not authorize running their live side effects.

Use the available skill-creator tooling for initialization, UI metadata, and structural validation rather than maintaining copies. Consult its format reference when changing UI settings. The refined skill should remain usable without loading the skills that inspired its design, unless a real workflow dependency requires them.

Check both structure and behavior in proportion to the change:

- Validate frontmatter and naming with the available validator. Check resource links, moved-file callers, and unfinished scaffolding. Run any added or changed scripts against representative safe inputs.
- Walk a representative request through discovery, routing, execution guidance, and completion. Include a relevant boundary or alternate mode when the change affects one. Check whether the agent can find the needed constraint before acting and recognize a successful result. For a structural core refinement, start that walkthrough from the normal repository entrypoint rather than opening the edited skill directly.
- For a material behavioral claim, exercise the relevant workflow in a safe fixture when feasible and compare with the baseline. Distinguish an actual run from a walkthrough; structural validation alone does not establish better outcomes.

Stop when the demonstrated weakness is addressed, required behavior is preserved, and remaining complexity has a concrete purpose. Further changes should follow new evidence, not a desire to fill out the architecture.

Return the skill's location, the consequential changes and why they help, and what was actually verified. State untested behavior or remaining uncertainty without claiming measured improvement from editorial changes alone.
