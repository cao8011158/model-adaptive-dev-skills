---
name: batch-dev-review
description: Implement, fix, or refactor software against confirmed requirements. Coordinate tasks within a batch, developer testing, and independent code review including functional acceptance. Use this skill to take over a development batch, review existing changes, track defects across batches, or deliver authorized work. Design discussions and code explanations alone do not require this workflow.
---

# Batch development and independent review

Start at the stage that fits the task. For review-only requests, go straight to section 3 and leave fixes to a separate decision. If the user authorized only part of the work, state exactly what you completed. Follow the user's specific authorization and project constraints for pushes, merges, releases, and paid calls.

Use the language requested by the user or specified by the project for human-readable deliverables. Keep machine-readable field names and enumerated values in English.

Follow project instructions for documentation, issue tracking, and the location of development artifacts. Consult the [project setup guide](references/project-setup.md) only if you lack setup information needed for this task.

## 1. Take over and confirm scope

Read the project instructions, relevant contracts, and finalized design cards or confirmed requirements that apply to the task. Check the relevant issues for open work and pending verification. Recover progress from the relevant entries in the batch's `STAGE_REPORT.md`. See [taking over and splitting batches](references/development.md#taking-over-and-splitting-batches) to start a batch or resume earlier work. Return unresolved behavior or interfaces that affect implementation to the companion `system-design-review` skill for confirmation. Independent work with clear requirements may proceed.

## 2. Assign and develop

The lead agent considers workload, task independence, shared context, and actual dependencies when choosing whether to implement work directly, assign related design cards to one agent, or delegate in parallel.

- By default, developers in the same batch inherit the main development session. Isolate them as needed. Use the tool's default model and reasoning effort for both development and review unless the user specifies otherwise. [Reference the design card directly](references/development.md#delegation-template) when delegating. For collaboration or integration across tasks, see [parallel development and handoffs](references/parallel-development.md).
- Follow [development and self-testing](references/development.md#development-and-self-testing) to implement and verify confirmed behavior. Use the batch design and actual code changes to identify affected acceptance cards and tests. Keep them consistent with the confirmed behavior. When you find follow-up work, dependencies, or pending checks, [link the issue responsible for the follow-up](references/development.md#incomplete-dependencies-and-test-links) as authorized.
- For each task, developers report the model that produced the changes, the diff, the version tested, [self-test evidence](references/evidence.md#test-and-review-records), and outstanding checks. The lead agent verifies the batch scope, candidate, and actual dependencies and tells the independent reviewer where to find the records and evidence.

## 3. Independent code review

By default, review one fixed candidate for the whole batch after development and self-testing finish. Cover every deliverable, shared interface, and interaction between components. Use a reviewer who did not implement any part of the batch and works in a separate context. You may delegate directly to a subagent when supported. If you cannot arrange a review yet, mark it as pending independent review. See the [review guide](references/review.md) for early reviews, grouping, and handoffs.

For each scope, the reviewer checks the [current configuration](maintenance/compatibility.md#current-configuration) for the model that developed or fixed the code and applies the relevant [review rules](references/review-rules.md). In the same round, independently verify implementation, test coverage, and actual interactions against the finalized design or confirmed requirements, completion criteria, and [acceptance cards](references/acceptance.md#reusable-acceptance-cards). Reuse reliable evidence. Go to section 4 if changes are required. Keep the result pending if required evidence is missing. Upon approval, proceed to section 5.

## 4. Fixes and human intervention

Follow [ownership and escalation](references/escalation.md) to establish impact, ownership, and authority. The same agent may diagnose and fix a problem. After a fix, [re-review the affected scope](references/review.md#review-rounds-and-re-review) under the original finding ID.

Pause affected automatic fixes, merges, and dependent work and ask the user to decide if a fix exceeds authorization, requires changing confirmed requirements, contracts, or architectural decisions, or carries irreversible risk. Do the same after two consecutive failed fixes for one problem or as soon as evidence shows repeated ineffective attempts. Unrelated authorized work may continue. Never deliver with unresolved blocking defects.

## 5. Delivery

The lead agent applies the [delivery criteria](references/acceptance.md#merge-criteria) to verify that the delivery version and actual dependencies match what was reviewed and tested. Confirm authorization, blockers, and delivery status. If anything changed, repeat verification or review only where affected. Deliver according to project conventions and actual authorization. Record results and outstanding work. After an authorized merge, follow the [worktree cleanup guide](references/acceptance.md#worktree-cleanup-after-a-merge) if temporary worktrees were used.

Close issues according to actual completion and project conventions only when the user requests it or the project already explicitly authorizes it. Completing development, passing review, or resolving a pending check never closes an issue automatically.

## 6. Reporting and resumption

The review group that first discovers a problem reports it. Register a residual finding separately only if it first surfaced after the affected scope passed independent review. When authorized, the lead agent uses the [record format](references/record-review.md) and [record_review.py](scripts/record_review.py) to append entries to the batch's `STAGE_REPORT.md`.

The lead agent appends progress to the [stage report](references/reporting.md) and updates the user at each stage. Follow the [cross-session handoff](references/reporting.md#cross-session-handoff) to resume the same batch in a new session.
