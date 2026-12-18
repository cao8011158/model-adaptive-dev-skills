# codebase-design controlled experiment

2026-12-16 · 5 tasks × 2 models × with and without guidance, yielding 20 initial designs and 20 follow-up proposals.

**GPT-6.3 Astra High** met every scoring criterion on these tasks without guidance. The guidance showed no additional benefit and can be omitted for similar tasks for now.

**GPT-6.2 Sol High** also met every task-specific criterion and follow-up requirement without guidance. For each of two verification descriptions, one reviewer deducted a point. The difference is too small to establish that Sol lacks interface design skills or that the full guidance consistently improves verification quality.

## Method and results

The authors worked in separate contexts to produce their initial designs. Only after recording checksums for all initial designs did the experimenters send the new requirements to the original authors for incremental proposals. Both groups received identical core tasks. The guided group also received the full text of three Markdown files with the initial task. No other skills were included recursively.

For each task, two independent GPT-6.3 Astra High reviewers saw only the task, scoring criteria, and anonymous responses. They read the responses in opposite orders. Each reviewer recorded the first-round scores before seeing the follow-up requirement. Scores are the mean of the two reviewers' ratings. Each task was worth 10 points for the initial design and 8 for the follow-up.

| Model | Guidance | Initial /50 | Follow-up /40 | Total /90 | Mean output tokens | Mean seconds | Mean exec calls |
|---|---|---:|---:|---:|---:|---:|---:|
| Astra | No | 50 | 40 | 90 | 1637.2 | 88.8 | 4.4 |
| Astra | Yes | 50 | 40 | 90 | 1662.2 | 87.5 | 4.4 |
| Sol | No | 49 | 40 | 89 | 3020.8 | 95.4 | 4.4 |
| Sol | Yes | 50 | 40 | 90 | 3340.2 | 107.6 | 5.6 |

For each task, the experimenters summed the author's output tokens, execution time, and exec calls across both responses before averaging across tasks. The totals exclude time spent waiting for new requirements and time spent on review. Output tokens exclude the input cost of the extra reference material. Individual runs vary, so these figures cannot establish fixed costs or causality.

## Task-level review

- Of the 10 pairs, 8 received matching scores. Across 360 binary scoring decisions, the reviewers agreed on 358. Both disagreements concerned criterion 10 in Sol's unguided initial designs, which asked whether the proposed checks for normal and exceptional cases were testable.
- In the backpack task, unguided Sol specified that at most one concurrent transfer could succeed. Reviewer A2 pointed out that rejecting every transfer would also satisfy the assertion. A1 accepted the overall verification plan. The guided version explicitly checked the success path, unique ownership, and the combined weight of both backpacks.
- In the cache task, reviewer C2 found that the unguided design omitted the precondition for pausing a render of the old version and the criteria for verifying rollback. C1 accepted the design. The guided version specified that after a failed commit, the old content must remain readable and the failed version must stay out of the cache.
- Across all 20 follow-up responses, neither reviewer found that a proposal required breaking existing calls or abandoning the original core design. For example, in both backpack designs Astra retained the single-item entry point, added a batch entry point, and checked the entire batch against the final net weight without committing individual items separately. Equal scores still allowed differences in detail. The two designs made different choices about whether reordering the items in a batch produced the same request. The task left that choice open.

## Scope

The experiment tested written proposals under explicit constraints. It did not implement the designs or measure actual change costs. Each model ran each task once per condition, both reviewers used the same model, and scores were near the ceiling. These results cannot establish that guidance is unnecessary for every architecture task. The experiment also did not measure the actual cost of loading references on demand.

This public version retains the methods, results, and scope. It omits the original tasks, responses, and itemized scores, so readers cannot recalculate all figures from this report alone.
