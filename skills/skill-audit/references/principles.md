# Skill design principles

## Six questions

1. Do any permanent instructions compensate for limitations of older models?
2. Did a one-off mistake become a permanent procedure?
3. Does the skill require repeated work that adds no value?
4. Does the skill prescribe how to solve problems in excessive detail?
5. Does it disrupt an efficient workflow the model could organize itself, adding unnecessary agent loops, time, or token use?
6. Does it repeat general knowledge or skills the current model already has?

Use these questions to find guidance worth evaluating. Explain the specific impact and evidence, and suggest validation where useful. You needn't report on each question individually. A concern alone does not trigger registration, deactivation, or deletion.

## Responsibilities and information

- State requirements, goals, constraints, acceptance criteria, and deliverables clearly. Prioritize information the model cannot obtain on its own.
- Explain in each skill's entry point when to consult each resource. Read details as needed. User preferences, project contracts, and the actual environment each carry independent weight. Keep general guidance free of assumptions about repositories, platforms, machine performance, branching strategies, or delivery processes.
- Skills may run independently. Keep necessary repetition, but check whether the repeated instructions conflict, mislead readers, or cause duplicate work.

## Independent judgment and collaboration

- The model's existing research, coding, testing, and review abilities may suffice. Detailed procedures can interrupt effective workflows and add investigation, tool round trips, and context usage. Explain what any mandatory method protects.
- When delegating, weigh task independence, time saved by working in parallel, and the need for independent judgment. Account for coordination, duplicate investigation, information lost at handoff, and errors that may spread. Preserve useful context during routine development. For independent reviews, supply requirements, scope, version, and supporting evidence while keeping the author's expectations from influencing the conclusion.
- Decide separately whether reviews require independent judgment and how many rounds are needed. Reviewing related changes together once they are complete helps reveal actual call paths and combined behavior. Base grouping and re-review scope on risk, coupling, and the actual changes.

## Evidence and maintenance

- A one-off mistake is insufficient grounds for a permanent procedure. Investigate recurring defects across tasks, starting with whether existing safeguards cover them.
- Guidance added for older models may be obsolete. Distinguish checks actually performed, issues caught early, missed defects, and a lack of relevant tasks. Business constraints and acceptance criteria still apply after a specific reminder is retired.
- Use frequency to prioritize evaluations. To assess whether a model already has a capability, favor comparable real tasks and historical counterexamples. Conclusions from an experiment on a single step apply only within the tested scope.
- Use existing materials to preserve the rationale for changes, evidence, applicable versions, and conditions for reassessment. Routine work need not maintain separate running totals.
