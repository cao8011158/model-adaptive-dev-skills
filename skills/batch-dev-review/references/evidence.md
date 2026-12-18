# Acceptance and evidence

## Handoff of design acceptance scenarios

Find the finalized design card or confirmed requirements through the task or handoff material. Link the corresponding completion criteria and existing supplementary scenarios, acceptance cards, or tests. Preserve relevant counterexamples and controls. Reference existing explanations directly. For gaps in coverage, specify the unverified behavior, actual dependencies, owner, and conditions for completing verification. Include the user's decision for any deferral or scope change.

## Test and review records

Save raw test output. Record each actual run once. Link the scenario, actual test selector, repository and workspace, version tested, person or agent running the test, dependencies, command, result, exit code, and log. For uncommitted work, specify the baseline and actual diff. Append evidence locations and conclusions chronologically to the [stage report](reporting.md). Keep failures, reasons for retries, and untested scope visible.

Distinguish component self-tests, real integration, targeted checks, full regression, and scale testing. One run can establish several behaviors. Identify its actual coverage. For sharded regression, retain the orchestration command, reconciliation with default test collection, and exit code and log for each shard. Verify mandatory checks outside the default suite separately. Simulated inputs establish only the component behavior exercised.

When reusing evidence, credit the original tester, retain the logs, and verify the version, actual dependencies, environment, and applicable scope. Record only new executions as additional verification. Apply the [reviewer's criteria](review.md#judgment-and-evidence) to assess sufficiency. Never report a pass without evidence. Resolve relative paths in the stage report from the report's directory. Give an accessible location for external evidence. Keep sensitive data in controlled environments.

## Temporary restrictions

- Retain original IDs for existing restrictions. For newly discovered restrictions, record location, cause, valid counterexample, contractual basis, impact, owner, and exit conditions. The lead agent tracks each ID's history in the stage report. If a restriction must be removed in this batch, block the corresponding delivery until it is resolved.
- For [incomplete dependencies](development.md#incomplete-dependencies-and-test-links), distinguish what can be verified now from the conditions required for real verification. Link follow-up tasks as authorized. Keep lasting contract rules separate from temporary gaps.
- To close a restriction, link the removal commit, final candidate, and real entry point evidence for the original valid counterexample, valid variants, and genuinely invalid controls. Update relevant acceptance cards and authorized related tasks. Retain historical failures and the grounds for closure.
