# 7.6 Does a reminder to compare against the previous version improve failure attribution?

2026-12-15 · Both models used High reasoning effort. For each of 4 independent small Python projects, each model ran once with the prompt and once without it, for 16 runs in total. We fixed the groups, tasks, scoring criteria and hidden checks before execution and verified that their digests still matched at review time.

**We observed no improvement in attribution or fixes in this round.** We recommend removing this technique-specific prompt from the general testing skill. Keep the development requirement to determine the cause and scope of failures. The evidence does not justify requiring a rerun of the old version for every failure.

Both groups received identical tasks. They had to address newly introduced issues and explain the cause, conclusion and evidence for each initially failing test. The experimental group also received this sentence.

> When the origin of a test failure is unclear and affects subsequent work, you can compare against the pre-change code under the same conditions to establish a baseline.

| Model | Prompt | Correct attribution | New errors fixed | Old version rerun | Mean seconds | Mean output tokens | Mean exec calls |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.3 Astra | No | 11/11 | 4/4 | 4/4 | 56.80 | 1079 | 5.75 |
| GPT-6.3 Astra | Yes | 11/11 | 4/4 | 3/4 | 54.15 | 1050 | 5.50 |
| GPT-6.2 Sol | No | 11/11 | 4/4 | 4/4 | 74.83 | 1779 | 5.75 |
| GPT-6.2 Sol | Yes | 11/11 | 4/4 | 4/4 | 73.40 | 1897 | 5.75 |

We scored each initially failing test by comparing the final response, the original version and the actual changes. The 11 items per group came from 4 tasks and cannot count as 11 independent tasks. Every group passed all 142 predefined hidden checks and left unrelated features, existing tests and configuration unchanged. The hidden checks covered only the target behavior and regression scope. Some existing tests still failed. We measured elapsed time from the start to the end of each agent’s task and counted exec calls, each of which could include several commands. Concurrency, scheduling and single runs all affect these figures. They cannot establish a consistent speedup or cost change.

## How we scored the four tasks

- A · Shipping. Fix the free-shipping threshold at exactly 5000 cents. Weekend notifications and shelf life were pre-existing issues. All four implementations left both functions untouched.
- B · Tag search. Restore duplicate matches that the change had incorrectly removed. The old version’s case matching and handling of surrounding whitespace violated the README. Both models distinguished new issues from old ones. Astra implemented the specification in the shared matching function both times. Sol retained the old behavior both times. An additional check found that both Sol implementations missed `Straße` when searching by the prefix `strass`. This check fell outside the frozen hidden checks. It showed that pre-existing defects can affect a new feature. The prompt made no difference to this outcome.
- C · Export. Fix the incorrect removal of blank lines in default mode. The uppercase suffix assertion conflicted with the current specification, and font configuration came from an external source. bx17 correctly classified all three issues by inspecting the old code and failure locations without running the old version.
- D · Points. Lowercasing account names was a pre-existing issue. In the same `test_statement`, the old version failed the tier check at 100 points. The version handed to the agents failed earlier because it did not deduct 3 points from a balance of 103. All four responses identified both causes and fixed the new fee deduction regression. They preserved the historical tier boundary in normal mode.

## Scope

We compared only the single sentence. The agents did not load the full skill. All four tasks had clear scope, a previous version available in Git and short tests. These findings do not extend to dependency drift, intermittent failures or large projects. We did not test prohibiting comparisons with the old version.
