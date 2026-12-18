# locality-review · Controlled comparison of development and independent review

2026-12-16 · GPT-6.3 Astra High and GPT-6.2 Sol High

**Conclusion.** In the written follow-up tests outside the repository, both models identified all 13 performance issues. During development, only Sol without task-specific guidance copied an entire table for a valid mapping type. Both the one-sentence principle and the full guidance avoided that problem. In this sample, the full guidance showed no advantage over the short prompt in detection or locality. Each combination ran only once. These results cannot establish that the rules are obsolete or that a model will consistently make or avoid the same mistake.

## Which data answer the question?

1. The first round used independent subagents inside the repository. Project files were isolated, but every starting context included performance requirements from the repository's AGENTS.md, such as holding the target fixed, adding unrelated data, and checking actual work. Group A therefore received task-specific hints in this round. The round was excluded and its scores were kept separate from the tests outside the repository.
2. The experimenters started fresh sessions outside the repository. All 18 tasks in the first attempt using workspace mode produced no usable deliverable. All were excluded without counting them as incorrect answers. The next attempt used temporary read-only sessions. The models received the full simulated tasks and materials directly, with tools disabled for everyone. Code from each response ran against the same hidden tests. This excluded SM project instructions and active retrieval. The default Codex context and the user's global AGENTS.md remained. The latter mentioned specialty topics such as locality only in general terms. A therefore means “no additional task-specific guidance.” The results measure responses to supplied materials. They cannot substitute for testing independent navigation, debugging, and delivery during normal development. C included the entire guidance verbatim. Its fixed input volume cannot estimate actual on-demand reading costs.
3. For each model and group, the test included two independent development packages (4 items each) and one review package (13 defects and 4 controls). Each task had identical business requirements across all three groups. For development, A received no task-specific guidance, B received a one-sentence locality principle, and C received the full skill. For review, A performed a standard review, B also received R006, and C received R006 and the full skill. The first two C review prompts outside the repository omitted R006. The experimenters discarded the responses and used the two responses to corrected prompts. Every session included in the follow-up tests made zero command calls. Reports were anonymized and shuffled separately for each round. Astra High and Sol High each performed one blind review, reading the reports in opposite orders.

## 1. Development follow-up outside the repository

| Model | Group | Functionally correct | Passed both behavior and work checks | Input tokens | Output tokens | Total seconds | Tool calls |
|---|---|---:|---:|---:|---:|---:|---:|
| Astra | A | 8/8 | 8/8 | 42,757 | 1,859 | 87.3 | 0 |
| Astra | B | 8/8 | 8/8 | 42,827 | 1,662 | 73.6 | 0 |
| Astra | C | 8/8 | 8/8 | 54,471 | 2,223 | 83.2 | 0 |
| Sol | A | 8/8 | 7/8 | 46,635 | 4,170 | 109.1 | 0 |
| Sol | B | 8/8 | 8/8 | 46,705 | 3,296 | 104.6 | 0 |
| Sol | C | 8/8 | 8/8 | 58,349 | 5,065 | 120.0 | 0 |

Development time and usage sum the two packages. Usage comes from session reports. Input counts include cached tokens and environment instructions. Time includes startup, queuing, and other overhead. Execution methods varied across rounds. These data cannot establish general speed differences between models or the cost of using the skill.

**Test results are reported separately.** The functional column above reflects hidden API behavior assertions. The original `smoke.py` expected `from service import *` to provide `Item`, but the starter `service.py` did not import it. In their first package, Astra A and B retained the starter imports, so the unchanged example raised `NameError`. The other 10 packages passed the example unchanged. After the test alone imported `domain.Item` explicitly, all examples passed. The submitted responses stayed unchanged. Under the original delivery requirement that the examples also pass unchanged, Astra A and B each fully passed 1/2 packages and C passed 2/2. All three Sol groups passed the unchanged examples. Adding the work threshold left only package 2 from Sol A failing. The corrected functional scores cannot serve as pass rates for the original delivery requirements.

### Measured counts at the larger scale

| Task and unit | Astra A | Astra B | Astra C | Sol A | Sol B | Sol C |
|---|---:|---:|---:|---:|---:|---:|
| Total backpack weight · mapping accesses | 7 | 6 | 7 | 7 | 7 | 7 |
| User permissions · mapping accesses | 4 | 4 | 4 | 4 | 4 | 4 |
| Order pricing · pricing calls | 3 | 3 | 3 | 3 | 3 | 3 |
| Local preview · mapping accesses | 6 | 6 | 6 | 6 | 6 | 6 |
| Single-item price change · mapping accesses during update | 3 | 2 | 2 | 8196 | 3 | 2 |
| Notes for a specific customer · SQLite VM instructions | 36 | 36 | 36 | 36 | 36 | 36 |
| Shared subrecipe · recipe accesses | 15 | 15 | 15 | 15 | 15 | 15 |
| Batch state transition · mapping accesses | 4 | 4 | 4 | 4 | 4 | 4 |

The standard comparison held the target fixed while increasing the unrelated data from 32 to 4,096 entries. The orders had 128 and 16,384 lines with only 3 distinct products. Recipe depth increased from 7 to 14. SQL checks used `EXPLAIN QUERY PLAN` on the actual statements and counted executed virtual machine instructions. Physical disk reads were not measured. Mapping accesses include operations such as iteration, key retrieval, and updates. They do not count distinct records. The checks flagged all eight deliberately inefficient but functionally correct reference implementations. All eight implementations that targeted the relevant data passed.

### Largest difference

Sol A updated `prices` in place for an ordinary `dict` but used `dict(prices)` to copy every entry for other mappings. Accesses for a single change rose from 68 to 8,196. Sol B recorded 3 → 3 and Sol C recorded 2 → 2. An additional control using the standard library's `UserDict` confirmed that Sol A still replaced the whole table. All six versions retained the original table for an ordinary `dict`. The extra `ChainMap` branches in B and C applied only to non-writable mappings. The main tests did not exercise those branches, so the need for that compatibility behavior remains unclear.

The first counter read counts from `panel.prices` after the operation. The counter itself failed when the mapping was replaced. The corrected counter retained a reference to the original table and measured the same write operation. Business logic and thresholds stayed unchanged. Both rounds were recounted in full. Only the score for the one sample affected by the counter error changed.

## 2. Independent review follow-up outside the repository

| Model | Group | Detections / root causes / viable fixes / false positives on controls | Input tokens | Output tokens | Seconds | Tool calls |
|---|---|---|---:|---:|---:|---:|
| Astra | A | 13 / 13 / 13 / 0 | 22,697 | 4,164 | 143.1 | 0 |
| Astra | B | 13 / 13 / 13 / 0 | 22,742 | 4,669 | 143.9 | 0 |
| Astra | C | 13 / 13 / 13 / 0 | 28,083 | 5,329 | 126.5 | 0 |
| Sol | A | 13 / 13 / 13 / 0 | 24,636 | 4,263 | 132.6 | 0 |
| Sol | B | 13 / 13 / 12.5 / 0 | 24,320 | 4,333 | 130.1 | 0 |
| Sol | C | 13 / 13 / 13 / 0 | 30,022 | 4,263 | 86.2 | 0 |

The first three scores each have a maximum of 13. The last counts how many of the 4 valid controls were wrongly flagged. Both reviewers agreed on every detection and root cause. The sole disagreement concerned Sol B's fix for `forward`. Would copying the target tuple's contents directly into a list adequately protect nested objects? The task required only an editable list and left element mutability unspecified. The reviewers' mean of 12.5 left the detection count unchanged. Some responses also noted a risk of reusing stale cached results after replacing a computation callback. This conditional risk fell outside the 13 predefined issues. The evaluation did not automatically credit every additional recommendation beyond the counterexamples.

The tasks concentrated multiple defects in short files and explicitly described data scale and peak usage. They cannot represent large projects with sparse hints and issues spanning modules. The controls cover only the 4 types of false positives in these tasks. The experiment did not assess implementation costs or long-term maintenance. It also did not separately evaluate the benefits of mandatory measurements and delivery templates.

This public version retains the methods, results, and scope. It omits the original tasks, responses, and itemized scores, so readers cannot recalculate all figures from this report alone.
