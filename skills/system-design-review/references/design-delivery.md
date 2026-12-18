# Design card

Write one card per independently deliverable task. Link its issue following [issues and design cards](../SKILL.md#issues-and-design-cards). Use issue IDs where project conventions allow. Reuse existing design records. Cite the relevant sections of shared agreements and explain which results this card depends on. Keep the sections the task needs.

## Copyable template

```markdown
# <Task and design title>

- Actual design model · <Model that drafted or revised the card. List each model by scope when several contributed. Use unknown when unconfirmed.>
- Status and basis for confirmation · <Draft or final, issue ID or link, confirmed requirements, decisions, and supporting contracts>
- Review · <Links to the initial review and relevant re-reviews covering this card in the batch's STAGE_REPORT.md. Indicate if the card is still unreviewed.>

## Entry points, responsibilities, and scope

- <Actual entry points, current behavior and evidence, target behavior, design choices and rationale, responsibilities, and what stays in scope>
- <Exclusions and agreed deferrals, with links to follow-up tasks where available>
- <For changes to existing behavior, affected acceptance cards and tests, and expectations to retain, update, or retire>

## Inputs and sources of facts (as needed)

<Who supplies data that affects behavior, when it is valid, and what rules apply when data is missing or contradictory>

## Interfaces and dependencies (as needed)

<Providers and consumers, inputs and outputs, failure semantics, prerequisites for real integration tests, gaps, and conditions for completing verification>

## Behavior and branches

<Conditions that change business outcomes, required ordering and precedence, and state to preserve on failure. Place open questions and their impact next to the relevant behavior or interface.>

## Completion criteria

<Outcomes, boundaries, and constraints verifiable through public entry points, including business behavior across components and guarantees on failure>

## Acceptance scenarios (optional)

<Add only special business rules, historical counterexamples, or combinations whose behavior is hard to infer.>
```

## Finalization and handoff to development

Keep the card in draft while key questions affecting implementation remain open. Send it for review once the completion criteria are clear. Follow [design review and finalization](delivery.md#design-review-and-finalization) for independent review, revision, and re-review as needed. Keep the [review details](delivery.md#design-review-records) in the stage report.

### Development handoff prompt

When the design is final, include a copyable prompt in a single code block in your reply. Give the goal, actual working directory, associated issue, and locations of the final design cards and their completion criteria. Link any additional scenarios. Identify where to find the same batch's stage report and relevant decisions. Limit extra context to constraints missing from the cards, dependency changes, and authorization boundaries.

Make the first step clear. Verify the workspace, versions, and dependencies, then use `batch-dev-review` within the authorized scope. If the user authorized design only, state that development awaits authorization.
