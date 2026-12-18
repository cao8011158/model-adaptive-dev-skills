# Independent code review

## Independent review delegation template

Both the initial review and re-review require a reviewer who did not implement any part of the batch. Give a review agent a fresh context without the development session. You may delegate directly to a subagent when supported. If delegation is unavailable, agree with the user on an independent new session or a human reviewer uninvolved in the work. If a review cannot be arranged yet, mark it as pending independent review. Self-review cannot substitute for it.

The lead agent provides accessible locations for all materials needed this round in one handoff. Link directly to design cards, [development and fix records](reporting.md#summary-of-development-refactoring-or-fixes), and specific evidence. There is no need to compile the developer's investigation, self-assessment, or predicted problems first, or to read the entire stage report.

> Review <batch tasks, responsibilities, scope, and exclusions>. Use <finalized design or user-confirmed requirements, project conventions, and contract sections>. Find the candidate at <actual development or fix model and scope for each task, acceptance cards, worktree for each repository, full baseline and review revisions, diff, and actual dependencies>. Work within <environment and permissions>. Available evidence includes <test code, self-test results, raw logs>. See <current configuration and rule locations> for additional checks. For re-review, also see <previous finding IDs, evidence, fix diff, and affected scope>. Return a conclusion for each item, findings and supporting evidence, and outstanding checks.

## Review rounds and re-review

By default, review the batch together after development and self-testing. Review a scope early if doing so materially reduces downstream rework or if the work is stable and independently deliverable. The lead agent chooses groups and reviewer counts based on size, relationships, and independence. Assign responsibility for interfaces and interactions across groups. Ensure every card in the delivery has a conclusion.

- The initial review covers the entire batch diff and actual usage paths. Complete functional acceptance in the same round. Check functionality, responsibilities, code quality, test coverage, and actual interactions against the finalized design or confirmed requirements, completion criteria, and acceptance cards. Proceed to delivery after approval. For decisions made in stages, check [input facts](development.md#reconcile-decision-stages-and-input-facts). Apply other checks according to the batch's actual needs.
- Link the re-review to the previous review and original findings. Verify the original counterexamples, variants with the same root cause, affected paths, and new risks introduced by the fix. Carry forward conclusions that still apply and identify their original round. Account for integration and dependency changes even in areas reviewed early. Review any combinations that remain uncovered.
- Bind conclusions to the actual scope, versions, and dependencies. Moving a commit alone does not trigger another round. When versions, dependencies, or scope change, assess the impact and review affected parts again. Include the decision supporting any approved scope change.

## Judgment and evidence

Reviewers choose what to read, which scenarios to reason through, how to trace calls, which counterexamples to use, and how to verify them. They may consult self-test evidence from the start. Independently assess whether actual behavior and test assertions support the delivery conclusion.

Cite existing evidence directly when its version, dependencies, environment, and coverage are trustworthy and applicable. This requires no repeat run or separate risk list. If evidence is insufficient, conditions change, or results are questionable, perform additional checks as needed within your authority. Real integration requires real evidence. Keep it pending when only test doubles were exercised. Report confirmed contract violations even when tests pass.

## Additional checks

For each scope, use the development or fix model identified in the handoff to consult the [current configuration](../maintenance/compatibility.md#current-configuration). Skip only rules explicitly disabled for that model. Read [checks and examples](review-rules.md) according to the actual impact. Retain relevant checks if the model is unknown or attribution is unclear. The reviewer model and reasoning effort do not determine which rules apply. Separate delegation is unnecessary.

For transactions, recovery, idempotency, version isolation, performance, or data scale, verify the relevant failure paths, observable state, and evidence of work performed according to the design and project requirements.

## Classification and reporting

Give each item an outcome of `passed`, `changes_required`, or `pending`, with the reviewed version, applicable scope, and evidence. Distinguish implementation defects, test problems, environmental blockers, unresolved expectations, and incomplete dependencies. A required check awaiting verification prevents approval. Identify missing permissions, materials, or dependencies and the conditions for completing verification.

Report the R IDs actually checked by each group. The list may be empty. Exclude conclusions carried forward from earlier rounds. State the trigger, expectation, actual consequence, location, and evidence. Associate each finding with zero or more rules. Use the project's severity scheme if one exists. Report issues outside the checklist too. Return re-review results under the original finding IDs. The lead agent [records and deduplicates findings](reporting.md#independent-review-summary) and follows [ownership and escalation](escalation.md) for fixes and human intervention.
