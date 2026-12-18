# Development and self-testing guide

## Taking over and splitting batches

Start with the scope and authority the user confirmed. Keep the batch ID, workspace, and existing stage report. The design handoff prompt points to the relevant material. You can continue in the current session. When resuming, read only the historical sections and original evidence relevant to the next step. Recover the state of an older batch from its records, preserving history, finding IDs, failed fix counts, and restrictions still in force.

Look first in locations specified by the task or project. If there is no convention yet, see [development artifacts](project-setup.md#development-artifacts). Keep existing batches in their original locations. Verify the current workspace, baseline, actual diff, uncommitted user work, dependencies, and permissions. Choose a branch and isolation strategy according to project requirements. Protect unrelated changes and evidence of failures.

Use the [acceptance evidence](evidence.md#handoff-of-design-acceptance-scenarios) to link the finalized design card or confirmed requirements. If unresolved behavior affects implementation, return it to the companion `system-design-review` skill for confirmation. Find the entry by name in its actual installation directory. Authorized work outside the affected scope may continue. When taking over a task that supplies a missing dependency, check its issue for [pending verification](#incomplete-dependencies-and-test-links).

## Delegation template

Use this template only when delegating. Developers read the finalized design or confirmed requirements and relevant contracts directly. Provide accessible links for information already documented.

> Take responsibility for <task and scope this round>. Follow <finalized design card or confirmed requirements> at <task, handoff, or decision link>. See <location> for the workspace, versions, and permissions. Changes to dependencies and coordination this round include <differences only>. Report the model that produced the work, the scope it covered, changes, version actually tested, self-test evidence, pending verification, and blockers.

Leave responsibilities, interfaces, and completion criteria on the design card. Point to the exact location of any gaps or conflicts. When handing off a diagnosis, include known reproduction steps, evidence of the root cause, impact, and behavior to preserve. Follow the [cross-session handoff](reporting.md#cross-session-handoff) when changing sessions.

## Development and self-testing

Check real entry points, consumers, and behavior to preserve. Prefer existing shared logic when it satisfies the contract. Identify [additional acceptance checks](#analyze-changes-and-select-additional-checks) as needed. For decisions made in stages or inputs shared across modules, verify [who owns each fact](#reconcile-decision-stages-and-input-facts). If the impact grows, update the affected tasks and acceptance scope. [Report problems in shared components](parallel-development.md#report-problems-in-shared-components) promptly.

Verify the actual changes against acceptance criteria and project requirements. Where a behavioral regression test fits, retain assertions that distinguish the broken behavior from the fix. Follow project requirements for wording or formatting changes alone. Base test expectations on confirmed behavior. Never weaken assertions to hide defects.

Restrictions in production code need a basis in rules, contracts, permissions, or data invariants. If examples or incomplete dependencies cause valid inputs to be rejected, fix the source of the rejection. Verify the original counterexample, other valid variants, and inputs that genuinely require rejection. Track existing [temporary restrictions](evidence.md#temporary-restrictions) under their original IDs.

Maintain [affected acceptance cards and tests](acceptance.md#reusable-acceptance-cards) during development. Developers return the round's results and [execution evidence](evidence.md#test-and-review-records). The lead agent verifies actual changes and self-test coverage before appending the stage report entry.

## Analyze changes and select additional checks

Verify dependencies and impact using the actual candidate's source, diff, and delivery evidence. Link existing acceptance criteria directly.

- For structural refactoring, caller migration, dependency replacement, or retirement of old mechanisms, use [refactoring and acceptance](refactoring.md) to identify behavior to preserve, new owners, exit conditions, and verification.
- Keep the work done by local operations proportional to the relevant data. Avoid scanning, copying, or parsing unrelated data and repeating calculations. Preserve correct behavior.

## Reconcile decision stages and input facts

For inputs shared across modules or decisions made in stages, compare the confirmed interface with real calls. Identify who supplies and consumes the data, when it is valid, and which convention governs missing or conflicting facts. Limit conclusions to verified paths and link the evidence in the stage report.

## Incomplete dependencies and test links

For a missing capability, describe the blocked behavior, what you can still verify, and the conditions for completing verification. Return unresolved interfaces to design. Simulations establish only what they exercised. Leave scenarios that require real dependencies pending. The user decides whether to expand scope, change expectations, or defer work.

Supplement or correct issues as requested by the user. Link follow-up work to the responsible issue according to project conventions and authorization. Keep one record for each gap. For pending integration tests across systems, describe the behavior to verify and the conditions for real verification in the issue for the unfinished system. Link the acceptance criteria and original batch. Reference that pending item in the stage report and relevant acceptance scenarios.

Once the dependency is ready, verify the actual candidate from the public entry point through downstream use of the result. As authorized, add the version, evidence links, and conclusion to the corresponding issue, acceptance scenarios, and batch records. Mark the check complete when it passes. If it fails or remains blocked, keep the gap and next step visible. Preserve original records and reciprocal links across batches.

## Project documentation

For substantive changes to a README, architecture description, module contract, or user guide, check authoritative sources, update affected entry points, and verify the changes. If a test with an unfamiliar reader would help, the user can explicitly invoke `$fresh-reader-test`.
