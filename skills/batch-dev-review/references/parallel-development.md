# Parallel development and rolling handoffs

## Divide tasks and identify dependencies

Follow [assignment and development](../SKILL.md#2-assign-and-develop) to divide the work. Design cards and developers need no one-to-one mapping. The lead agent identifies the contributor, design basis, and actual dependencies for each task. Distinguish logical dependencies, concurrent resource use, and write conflicts. Even independent tasks may share a file, worktree, writable database, or service. Narrow scopes, isolate resources, name a single owner, or stagger writes as needed.

## Verify integration across tasks

The lead agent organizes integration tests according to actual dependencies and progress and gives the evidence to the batch's independent reviewer. Follow the [incomplete dependency guide](development.md#incomplete-dependencies-and-test-links) to distinguish component evidence from real integration. On the same candidate, start at the public entry point and verify handoffs between components, downstream use of outputs, and final business results. A missing dependency blocks only the affected scenarios.

## Assignment and handoff

Delegate with a [short handoff](development.md#delegation-template) without rebuilding context for every task. At handoff, retain the delivery version, diff, evidence locations, outstanding work, and results needed downstream. When a prerequisite task returns, the lead agent verifies the actual scope completed and version before proceeding in dependency order. If a prerequisite fails, an earlier batch reopens, or a human decision is needed, follow [ownership and escalation](escalation.md) to pause the affected dependency chain and identify what needs further verification.

## Report problems in shared components

- When a subagent finds a problem with a shared baseline, dependency, rule data, or test fixture, notify the lead agent immediately. Provide the actual version tested, reproduction command or log, failure location, and what has been confirmed so far. If the same root cause is already on record, reference that entry and add the affected entry point for this task. Before changing shared code, have the lead agent assign a fix owner.
- The lead agent records the problem and evidence. If the impact is clear, notify the affected agents directly. When multiple tasks use the same component and the impact is uncertain, send one brief notice to potentially affected tasks. Ask each agent to report whether the task is affected and through which path. Include the problem or existing ID, evidence, affected versions, fix owner, and conditions for resuming. Ready work independent of the fix continues.
- Assign a single fix owner per root cause. If different fixes already exist, retain each diff. The lead agent compares them against the same baseline, contract, reproduction, valid variants, and invalid counterexamples that should be rejected. Choose a passing solution. Combine specific changes only when they address distinct necessary parts of the fix. Preserve unrelated work from each task.
- Once the fix is stable, the lead agent provides affected tasks with a verifiable commit, integration instructions, and verification scope. Each task rechecks the entry points it actually depends on.

## Workspace isolation and integration

When changes could interfere with each other, isolate resources or coordinate writes. Protect the user's existing work. The lead agent checks baseline changes and overlapping files, then integrates results into one candidate in dependency order. After integration or dependency changes, recheck affected entry points and downstream behavior. Keep separate evidence for component self-tests, real integration, and independent review. Verify merge and release authority according to section 5 of the main skill.
