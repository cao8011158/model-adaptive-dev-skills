---
name: prefer-proven-tools
description: Use the tool's actual contract and supporting evidence to decide how to integrate an established tool when it offers a needed capability or when considering rewriting, bypassing, replacing, or second-guessing its output.
---

# Prefer proven tools

- Reuse established tools that fit the task. Follow the contract of the version in use when calling the tool and interpreting its results. Preserve the meaning of unknowns, multiple candidates, partial results, and errors. Keep necessary input validation, authorization checks, and business constraints.
- Trace valid inputs through actual calls and raw outputs to the code that consumes the results. When results differ, check the call, configuration, transformations, and consumer first. Require version-specific documentation, a reproducible counterexample, or reliable runtime evidence before overriding, replacing, or supplementing the result.
- Limit integration code to necessary adaptation, orchestration, persistence, and business logic outside the tool's responsibilities. When requirements exceed the tool's contract, address only the specific gap. Running a second calculation in routine execution also needs justification.
- In the handoff, explain which capability you used and where the result takes effect. For any added logic, identify the specific gap and the evidence used to verify it. Follow the user's or project's language requirements for deliverables.

Read the [integration and evidence guide](references/integration-and-evidence.md) when checking an integration, resolving conflicting results, or verifying a capability gap.
