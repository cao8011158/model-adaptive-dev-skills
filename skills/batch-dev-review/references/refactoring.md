# Refactoring and acceptance

If unresolved goals or trade-offs affect public behavior, responsibilities, scope, or interfaces, return them to `system-design-review` for confirmation.

## Planning and assignment

- Verify the baseline through real public entry points and actual consumers. Include behavior to preserve, failure paths, new owners of responsibilities, and migration scope in the batch acceptance criteria. Link existing design scenarios, acceptance cards, or tests.
- For a phased replacement, specify where the new mechanism takes effect, which responsibilities the old path retains, and its exit conditions. Sequence batches according to calls and dependencies. For changes to the scope of work, follow the relevant specialist references in the development skill.

## Implementation and failure handling

- When something fails, first determine whether it involves a retained responsibility, a consumer still migrating, or an old path due for retirement in this batch. For a path due for retirement, first investigate why it still runs. For a retained responsibility, check the designated new owner.
- Determine the scope of the fix from actual calls and contracts. If an old path must temporarily retain a confirmed contractual responsibility, document the reason, boundaries, and exit conditions. Register existing checks that block valid behavior because of implementation gaps as [temporary restrictions](evidence.md#temporary-restrictions) and plan their removal. For lasting responsibilities and public behavior described in project documentation, update the relevant documents according to project authorities and the development skill.

## Acceptance criteria for retirement

- Move existing business assertions into tests of the new path. Handle assertions about old implementation details according to the current contract. Retain dedicated tests for data migrations the project still supports.
- Trace actual consumers. Determine where the new result takes effect and whether anything still calls or starts the old mechanism or uses it to double-check, filter, or override results. Check default entry points, test collection, shared fixtures, and service startup where affected. When retiring old rejection conditions, verify valid variants and rejections the contract still requires.
- At the retirement milestone, reconcile default test collection and run the corresponding regression tests according to project requirements. For paths and backends declared retired, verify zero calls and zero starts using call and startup records.
- Record retired paths, retained responsibilities and their owners, temporary remnants, and follow-up work. For phased migrations, report exactly which portions are complete.
