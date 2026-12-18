# Functional acceptance and delivery criteria

Map each acceptance criterion to observable actions and results that can establish it. Distinguish what unit, integration, end-to-end, and scale tests can each demonstrate.

## When to verify

- During development, the lead agent organizes self-tests and necessary integration tests with real dependencies according to user requests, project conventions, and acceptance criteria. Record applicable checks and [test evidence](evidence.md#test-and-review-records) for the round.
- Once a feature is complete, verify the entire path from the public entry point to the actual outcome. For each scenario requiring real integration, record evidence of the handoff or observable public behavior.
- For deliveries involving scale, migration between environments, or recovery, verify the actual scale, data consistency, resource targets, or recovery objectives according to project conventions. Respect authorization for uploads, external requests, and paid operations.

## Limits of the evidence

Distinguish static checks, builds, and runtime results. Identify real and simulated dependencies, versions, actual coverage, and gaps. Component self-tests cannot establish that real components work together.

## Reusable acceptance cards

When adding or changing lasting public behavior, create or update acceptance cards during development and update the corresponding tests. Use the project's existing locations and register changes in the index if one exists. Keep temporary batch conditions within the batch. Link the relevant sources and acceptance cards from the stage report.

Check affected acceptance scenarios and tests against the batch design and actual changes. Determine which expectations to keep, update, or retire. Change cards and tests together, retaining applicable regression coverage. Preserve the original basis and describe any disagreement until the conflict is resolved.

For each scenario, give the public entry point, prerequisites, trigger, observable expectation, and test location or selector. Link to the section of the confirmed design card that most recently established or changed the expectation. Cite confirmed requirements if there is no design card. Scenarios on one card can have different sources. Keep the original design link for changes limited to test organization, fixtures, or implementation fixes that restore earlier behavior. Keep change history and current execution logs in the stage report.

During [batch review](review.md#review-rounds-and-re-review), the independent reviewer verifies functionality, coverage, and real interactions against the finalized design or confirmed requirements, acceptance cards, and batch completion criteria. After approval, proceed directly to delivery while honoring all explicit project regression and delivery requirements. If real dependencies are unavailable, [link the follow-up task](development.md#incomplete-dependencies-and-test-links) for verification across batches.

For dependency upgrades across repositories, protocol version changes, or changes to bound data, verify affected upstream and downstream behavior according to project conventions.

During development, check relevant tasks and [temporary restriction records](evidence.md#temporary-restrictions) for existing limits and incomplete dependencies touched by this work. Once the necessary components and real integration are ready, remove obsolete checks within this batch's acceptance scope at their source. On the final candidate, exercise the original valid counterexample, other valid variants, and genuinely invalid controls through the real entry point. Use the removal record and acceptance evidence to close the original ID and update the acceptance card. Keep the original IDs, owners, and missing evidence for restrictions belonging to other batches. Leave affected behavior incomplete or pending verification. Record lasting rules and interface commitments in contracts. Track current implementation gaps in batch records and existing project systems.

## Merge criteria

Before delivery, the lead agent checks that the actual version, scope, and dependencies match what was reviewed and tested. If anything changed, repeat verification or review according to impact. Check delivery permissions and status. Confirm that required acceptance checks passed and no blockers or pending decisions remain. Follow the [escalation guide](escalation.md) if an earlier dependency reopens, scope changes, or a core dependency changes. Keep required checks pending until they pass.

Merge according to the project workflow and verify the result only if this round includes a merge, authorization covers it, and project conditions are met. Never bypass protections, force-push, or delete branches on your own initiative. Without merge authorization, complete the authorized delivery and state the actual status.

## Worktree cleanup after a merge

If the project uses temporary worktrees, verify which ones the batch used, where the work is saved, and whether anyone still uses them after the merge. Clean up only worktrees that are no longer needed and whose work is safely saved, subject to authorization and project conventions. Protect unsaved changes, other tasks' directories, and branches. Record the outcome and reasons for anything left in place.
