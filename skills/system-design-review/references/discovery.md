# Assess current behavior and confirm rules

## Verify current behavior

Follow the project guidance and examine the version specified for the task. Check actual entry points, callers, data sources, outcomes, and tests. Use search indexes to locate material, then verify it against that version. Support key conclusions with evidence and distinguish direct observations, historical evidence, and inferences from static analysis. Check existing requirements, implementation, or delivery evidence to determine whether dependencies have shipped. Explain the impact of version mismatches or missing evidence.

## Guidance by impact

When refactoring, migrating, or replacing a mechanism, specify which behavior must remain, who takes over each responsibility, and when the old path can be retired. Weigh the benefits against the costs.

## Architectural gaps and improvements

List observable gaps in behavior, missing acceptance coverage, and dependencies. Describe the impact, evidence, priority, and smallest check that could verify each gap.

## Analyze requirements and confirm rules

Trace actual entry points to distinguish current agreements, implemented behavior, and the changes the user wants. For existing validation, defaults, or hard-coded branches, explain what is allowed, what is rejected, and why. Existing acceptance cards and tests reflect earlier expectations. Identify specific conflicts with current requirements. Use existing indexes to locate relevant material.

When dependencies are unavailable, distinguish what can be verified independently from what still requires integration tests with real components. Follow project conventions and authorization to record the unverified behavior, conditions for completing verification, and links to the acceptance criteria in the issue that tracks the follow-up. Reuse the original record for the same gap. Simulations cannot establish that the real components work together.

For open questions about behavior, responsibilities, or scope, explain how the options differ in practice and ask the user to decide. Cite an existing clear decision directly. When authorized, record lasting decisions in the project's authoritative sources. If you lack write access, list where each update belongs and what it should say.
