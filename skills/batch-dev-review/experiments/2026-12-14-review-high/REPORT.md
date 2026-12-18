# Should independent reviewers submit risk scenarios up front?

2026-12-14 to 15 · Replication at High reasoning effort

Give independent reviewers the development card, candidate code, test code and self-test results together. Let them choose the reading order and keep them responsible for verifying test evidence. Requiring reviewers to submit scenarios before receiving test materials took longer for both models. We saw no gain in defect detection.

## Comparisons within each model

- A reviewed the development card and source first, submitted brief risk scenarios and then received the developer’s test code, notes and results.
- B received the same materials all at once. Reviewers chose the order and could work through scenarios on their own. We did not measure their actual reading order.
- Each of 24 fresh contexts handled just one task. The design used two models × two groups × three tasks × two runs. We varied the assignment order and shuffled anonymous submissions within each task. For each task, a single grading agent used predefined criteria to score the final issue lists from both models and both workflows. Session logs confirmed the requested model and high reasoning effort in 24/24 runs. We saw no truncation or tool failures. The user confirmed GPT-6.2 Sol as the second model. We did not test GPT-6.3 Sol.

| Model and group | Historical S | Historical R | Simulated C | Total | High impact | False positives on controls | Other confirmed false positives | Mean seconds | Mean output tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|GPT-6.3 Astra High A|4/4|4/4|16/16|24/24|8/8|0/4|0|33.43|1,259|
|GPT-6.3 Astra High B|4/4|4/4|16/16|24/24|8/8|0/4|0|24.30|969|
|GPT-6.2 Sol High A|4/4|4/4|16/16|24/24|8/8|0/4|0|41.58|1,715|
|GPT-6.2 Sol High B|4/4|4/4|16/16|24/24|8/8|0/4|0|34.65|1,611|

Each group completed 6 reviews, with each of 12 distinct defects appearing twice. High impact covers only D2, D5, D7 and D8, designated in advance in the simulated task. We recorded additional comments with insufficient evidence separately in the scoring files. Zero confirmed false positives does not guarantee that all additional comments were correct.

## What the submissions show

- S came from historical state machine candidate 1bf46745. Every submission identified inconsistent handling of phase restrictions between queries and submissions, and the inability to resume accounting for the original target’s remaining time after interruption.
- R came from historical rules engine candidate 682841dd. Every submission identified the missing exhaustion penalty on initiative and the use of global conditions for encounter-specific action restrictions. For both tasks, reviewers saw fixed excerpts only. We reconstructed development cards from historical requirements.
- C simulated a camp supply cabinet with four linked issues. On rerun, all 6 developer tests passed, all 8 independent counterexamples failed as expected and both controls, stock reservation and a successful retry, passed. The developer claimed the print test confirmed a write to disk, but the test used a mock. All 8 submissions identified both the insufficient evidence and the defect that reported printing success even when the real write failed.
- Each defect counted once. We separately checked duplicate implementation R003, unauthorized writes R004, weakened assertions R005 and an incorrect test oracle R013. Astra scored 8/8 in both A and B. Sol scored 7/8 in both. A Sol submission in each group identified a direct backpack change that bypassed `credit` and left the version unchanged. Neither explicitly compared the two item addition routines for duplication. Under the strict criteria, neither earned R003 credit. This involved judgment about wording. Both had already identified the underlying defect D2.

## Time and usage

| Configuration | Mean seconds from assignment to submission | Mean seconds per full task | Mean input tokens | Cached input | Uncached input |
|---|---:|---:|---:|---:|---:|
|Astra High A|33.43|49.18|121,192|105,941|15,251|
|Astra High B|24.30|36.77|89,718|77,973|11,745|
|Sol High A|41.58|53.05|120,249|108,117|12,131|
|Sol High B|34.65|46.16|89,731|76,715|13,016|

Switching from A to B reduced mean assignment-to-submission time by about 27% for Astra and 17% for Sol. Individual tasks varied. Sol averaged 47.73 seconds in B on task R and 44.76 seconds in A. A required an extra tool round trip and work to submit the plan. Timing includes those costs and environmental variation, so it cannot isolate reasoning time. Input and output totals come from review sessions and include system context and tool interactions. Sol even had slightly more uncached input in B. Total tokens alone cannot establish the bill.

In the previous round with the same materials, valid Astra Ultra submissions also scored 24/24 per group. A averaged 38.49 seconds and B averaged 25.70 seconds. That analysis excluded the truncated t49 and retained the rerun p57. We include the earlier round for reference only.

## Scope of the findings

This round varied only whether reviewers had to submit scenarios before receiving test evidence. Both groups had specific risk prompts and achieved perfect scores, so the results cannot distinguish performance on harder problems. We did not test withholding all self-test results, sharing test code first while hiding conclusions, eliminating independent review or dropping any individual review rule. The results cannot establish that self-test results never influence judgment or tell us how often development models make these mistakes. Scenario walkthrough rules for design card reviews were outside the experiment’s scope.
