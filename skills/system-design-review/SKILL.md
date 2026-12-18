---
name: system-design-review
description: Assess system architecture, plan development batches, write design cards, coordinate across systems, and arrange independent design review and finalization.
---

# System assessment and design

Work on the systems, scenarios, and versions the user specifies. Stay within the user's authorization when updating design records, contracts, issues, or code and when running repository-wide regression tests. Use the language requested by the user or specified by the project for human-readable deliverables. Keep machine-readable field names and enum values in English.

Follow the project's instructions for documentation, issue tracking, and the location of development artifacts. Consult the [project setup guide](references/project-setup.md) only when information needed for the current task is missing.

## Verify current behavior

When discussing an idea on its own, go straight to the trade-offs. When the discussion depends on project facts, [verify the requested version and the evidence](references/discovery.md#verify-current-behavior). A broader assessment can also identify [architectural gaps and improvements](references/discovery.md#architectural-gaps-and-improvements). When comparing options for the project, reuse verified facts and explain the impact and trade-offs. You can deliver the assessment at this point.

## Issues and design cards

An issue records the problem, initial ideas, known constraints and dependencies, and links to essential references. Discussion alone does not trigger issue creation. The user can ask to record an idea or correct an issue at any time, even before a solution or acceptance criteria are settled. Design work can start separately.

When the user asks to record an idea or start a design card, look for an existing issue to link first. If none matches, create one according to project conventions and the user's authorization. A design card details the requirements, scope, design trade-offs, responsibilities, interfaces, and completion criteria. Developers decide how to implement it.

## Turn discussion outcomes into design cards for the batch

1. Before writing cards for this batch, read the [batch recording guidance](references/delivery.md#record-the-batch-from-the-start-of-design-discussions). When authorized to write records, capture existing conclusions, supporting evidence, and open questions in the batch's `STAGE_REPORT.md`. Append development, review, fixes, and delivery to the same stage report.
2. Follow the [rules and scope guidance](references/discovery.md#analyze-requirements-and-confirm-rules) to confirm goals, boundaries, and actual dependencies. When changing existing behavior, identify affected acceptance cards and tests. Specify which expectations to retain, change, or retire. Keep affected cards in draft while key questions that affect implementation remain open.
3. The lead agent coordinates shared rules and interfaces following the [guidance on writing design cards](references/delivery.md#writing-design-cards). Write one [design card](references/design-delivery.md) per independently deliverable task. Give verifiable completion criteria and add scenarios where needed.

## Design review and finalization

- **Initial review** · Follow the [review and finalization guidance](references/delivery.md#design-review-and-finalization) for every card proposed for finalization. Prefer reviewing related cards together. A reviewer who took no part in drafting the group checks its requirements and design in a separate context. You may delegate directly to a subagent when supported. Keep the cards in draft until independent review is complete. The reviewer consults the [current configuration](maintenance/compatibility.md#current-configuration) for the model that actually produced each card and applies the relevant [specialized checks](references/review-rules.md).
- **Revision and finalization** · The lead agent agrees on a response with the user before revising and arranges independent re-review only for affected material. Record each new finding with the review group that discovered it. Record a finding separately only if it surfaced after the relevant scope passed independent review. When authorized, the lead agent follows the [design review records guide](references/delivery.md#design-review-records) and runs [record_review.py](scripts/record_review.py) to append to the batch's `STAGE_REPORT.md`. Finalize once the user has confirmed scope and key behavior and the design has passed independent review.

## Design delivery and development handoff

Once the batch's design cards are final, include a [copyable development handoff prompt](references/design-delivery.md#development-handoff-prompt) with the final designs.

Use `system-design-review` for design and `batch-dev-review` for development. Locate resources in the other skill by its name in the actual installation directory. Resolve links within a skill relative to the document containing them.
