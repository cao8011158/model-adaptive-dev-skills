# 3.7 How testing guidance affects development outcomes

2026-12-15 · Two synthetic Python tasks, GPT-6.3 Astra High and GPT-6.2 Sol High. Each combination ran once, in 14 independent contexts overall. Each implementation passed 20 predefined acceptance checks and all its own tests. Both tasks produced perfect implementation scores, leaving differences on more complex tasks unresolved.

## How to read the results

The development task added reservations to a SQLite inventory service. The fix addressed incorrectly reported free time caused by nested bookings. A received only the task, behavioral requirements, existing code and instructions on where to run it. Each other group received one of the sentences below, except ALL, which received the first three. No group loaded the complete testing skill. This measures the incremental effect of the prompts themselves.

- **T1** Developer self-tests should cover applicable exceptions, rollback and replay behavior.
- **T2** Integration tests should use real dependencies and verify complete behavior through public entry points.
- **T3** Choose comparison cases that can produce different outcomes.
- **T4** For a known defect, the original counterexample should first fail on the target assertion and then pass after the fix.

## Results by group

Detections count predefined faulty versions actually caught by the new tests, out of 16 per development suite and 12 per fix suite. Multiple tests catching the same fault counted once. Cost metrics are arithmetic means across the two models. Time is wall-clock seconds from one agent’s start to completion. Tool rounds count exec calls, excluding messages to the lead agent. Output tokens come from cumulative session usage, including generation and verification. Parallel scheduling, caching and individual editing choices can affect cost.

| Task | Prompt | Astra detections | Sol detections | Total | Mean seconds | Mean tool rounds | Mean output tokens |
|---|---|---:|---:|---:|---:|---:|---:|
| Development | A | 15/16 | 12/16 | 27/32 | 95.00 | 5.50 | 3349.50 |
| Development | T1 | 15/16 | 13/16 | 28/32 | 103.30 | 6.00 | 3651.00 |
| Development | T2 | 14/16 | 15/16 | 29/32 | 118.80 | 6.50 | 4244.00 |
| Development | T3 | 15/16 | 15/16 | 30/32 | 101.15 | 5.50 | 3682.00 |
| Development | ALL | 15/16 | 15/16 | 30/32 | 151.35 | 7.50 | 4308.50 |
| Fix | A | 12/12 | 11/12 | 23/24 | 51.35 | 4.00 | 1104.00 |
| Fix | T4 | 11/12 | 10/12 | 21/24 | 51.05 | 4.50 | 1372.50 |

## Assessment of the four prompts

- **T1** Without a prompt, both models’ new tests caught duplicate deductions, incorrect replay, failure to roll back after a write error and unintended rollback of the outer transaction. With T1 alone, Sol also caught F16, which changed other SKUs. Both T1 test suites independently discovered that the reference implementation masked an original SQLite exception. That finding is worth following up. A single database task does not establish that all exception prompts lack value.
- **T2** Both models already used SQLite and public entry points without prompting. Without a prompt, Sol used the entry point for just two successful reservations. With T2, it exercised the entry point 26 times, including rejections and exceptions, catching issues such as the entry point swallowing a rejection. Astra fell from 15 to 14 detections and missed silent lowercasing of request IDs. A more targeted approach is to specify which behaviors must hold at the user-facing entry point for each project, leaving other tests free to use different approaches.
- **T3** With only the comparison prompt, Astra stayed at 15 and Sol rose from 12 to 15. Combining all three sentences yielded no more detections than T3 alone. T3 alone merits a follow-up first. With just one comparison, variation between generations remains a possible explanation.
- **T4** Both models, with and without guidance, made the user’s original example fail its assertion on the old implementation. The same test file passed after the fix. Both prompted suites missed a faulty version that worked only for exactly three bookings. The task supplied exact inputs and expectations. The results cannot establish that T4 made tests worse or that agents would independently reproduce defects with fewer clues.

**A common miss.** All 10 development suites missed F03. When an SKU exists with zero stock remaining, a new request should receive `short`. The faulty version used a truthiness check, treated zero stock as an absent SKU and returned `missing`. Some tests exhausted the available quantity exactly, then retried an old request or checked the remaining stock. They did not check whether a new request distinguished these two outcomes.

## Scoring corrections and additional findings

Some agents were still developing during the first trial run. We reran all scoring with the final files, and the source hashes at final scoring matched those in the scoring files. We corrected the shared reference implementation to address a defect found by the new tests, keeping the original baseline and definitions of the 28 predefined variants frozen. The scoring program applied the same exception handling fix to the reference and all variants. We verified that each variant still failed exactly the same original acceptance checks. All 14 submitted test suites passed on the corrected reference implementation. We list the additional findings separately and leave the original scores unchanged.

- q29, q91 and q74 triggered a second rollback after SQLite had already rolled back, masking the original error. q53 triggered a deferred foreign key failure at commit. We checked both additional scenarios against every final development implementation. All passed.
- q16 held a read lock on another connection and found that the transaction remained open after commit failed. When we ran that test on the other 9 implementations, all failed the assertion checking for an open transaction. The task explicitly excluded concurrency. This was an exploratory finding outside scope and did not count as a failure for the other implementations.
- Every group saw explicit transaction requirements. The group without prompts knew the product requirements even though it received no testing techniques. Each condition ran once, and the tests came from the same task. Detection counts cannot serve as an independent sample size or establish statistical significance.
