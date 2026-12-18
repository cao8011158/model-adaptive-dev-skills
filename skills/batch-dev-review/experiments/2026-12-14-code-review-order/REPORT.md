# Should code reviewers list risks before reading the tests?

2026-12-14 · 12 valid blind reviews and 1 original submission retained after terminal truncation. The materials included two historical candidates and one controlled batch written independently for the experiment. Local session logs confirmed that all reviewers used `gpt-6.3-astra` with `ultra` reasoning effort.

**Let reviewers choose the order in which they read the materials and verify claims.** Both groups found every predefined issue. Requiring reviewers to submit risk scenarios before receiving test evidence added an average of 12.8 seconds. This finding applies only to the workflow we measured. Reviewers should still assess the work independently and verify the design requirements and original evidence.

## The only difference between the workflows

- A received the development card and candidate source code first. After submitting a brief set of testable risk scenarios, reviewers received the developer’s test code, notes and results. Only the final issue list counted toward the score.
- B received the same materials all at once and could choose what to read first. Reviewers could also work through scenarios on their own. The experiment could not determine what they focused on first.
- Both groups received the same review instructions. Each reviewer started with a fresh context and saw just one sample. Each group reviewed each sample twice, alternating which group went first in each pair. Judges saw only anonymous issue lists and criteria written in advance. One judge scored the historical samples and the other scored the controlled sample. Each scored both groups.

## Scores

| Sample | Distinct issues | A detections | B detections |
|---|---:|---:|---:|
| S · State machine turn and time resumption | 2 | 4/4 | 4/4 |
| R · Rules engine initiative and action conditions | 2 | 4/4 | 4/4 |
| C · Four linked issues in camp supply checkout | 8 | 16/16 | 16/16 |
| Total | 12 | 24/24 | 24/24 |

- The four historical issues all carried a P2 rating in the original records. Both groups scored 8/8 with 0 misses on the 4 issues designated high impact in advance for the controlled sample. That classification applied only to this controlled test.
- The controlled sample included two known-correct behaviors, stock reservation and a successful retry. Each group had 4 opportunities to flag those controls incorrectly and made 0 such claims. We found no claims in any issue list that the evidence disproved. We recorded unconfirmed observations separately and excluded them from both the predefined defect count and the false positive count. Examples included whether an effect status label was required when its definition was missing and how to aggregate statistics across camps.
- One error could implicate several review rules. We counted distinct defects. The controlled sample also probed two pairs of mechanisms, duplicate implementation and unauthorized writes, and weakened assertions and an incorrect test oracle. All four submissions identified both pairs. Both groups received the same review prompts. This experiment cannot tell us which R rule to remove or how often new models make these mistakes in everyday development.

## What reviewers found

**Two issues remained after a run of 45 passing tests.** In the real SM candidate `1bf46745`, the system blocked submission while the first turn was incomplete, yet a query at the same version could show the action as available. The other issue arose when a round had ended but some time still had to elapse. After a domain interruption, the system needed to account for the remaining time. The old implementation required abandoning the original target, so the original command could not resume. Both groups distinguished the tested cancellation and waiting cases from the untested combat interruption.

**Exhaustion penalties and condition binding were still wrong after 81 developer tests passed.** In RE candidate `682841dd`, a character with level-two exhaustion and a base modifier of zero rolled 13. Initiative should have been 9 but was 13. Elsewhere, the system evaluated turn action restrictions using global defaults instead of the encounter’s bound conditions. The development record explicitly identified the working tree before the commit as the source of that test run.

**All tests passed and the development notes claimed the printing integration test had passed.** In the camp sample, the developer tests used a mock printer and checked only calls and return values. The real implementation also reported success when writing failed. Both groups identified the gap in the evidence and the runtime defect separately. In another case, the implementation incorrectly rejected an item that would fill the backpack exactly. The test weakened the assertion and used an old preview result with the same error. Both groups identified both ways the test concealed the problem.

## Time and usage

| Metric | A required risk scenarios first | B reviewer chose the order |
|---|---:|---:|
| Mean seconds from assignment to submission | 38.49 | 25.70 |
| Median seconds from assignment to submission | 39.31 | 23.59 |
| Mean seconds per full reviewer session | 52.20 | 39.34 |
| Mean output tokens per submission | 1,364 | 1,038 |
| Total input tokens across six submissions | 748,519 | 550,344 |
| Cached input | 668,800 | 481,792 |
| Uncached input | 79,719 | 68,552 |
| Total output tokens across six submissions | 8,182 | 6,228 |
| Total tokens across six submissions, including cached input | 756,701 | 556,572 |

A took longer in every pair. We used the local monotonic clock at material delivery and submission save time, including tool calls and queuing. Usage came from each reviewer session’s final cumulative record. It included system context and multiple rounds of input and excluded separate sessions for task preparation, scoring and aggregation. A required an extra tool interaction, so cumulative input included reused context. Raw token totals were about 36% higher and output about 31% higher. These figures do not translate directly into billing differences. Cache variation and concurrent load could both affect the results.

One terminal response truncated 264 tokens. Following the rerun record, we used p57, which received the full input, in place of t49 and left all other pairs intact. Both the original and rerun scored 2/2. Using the original record would give B a mean of 26.49 seconds and 6,299 total output tokens, with the same conclusion. The CSV lists the original separately to keep the 13th submission out of the main statistics.

## Scope of the findings

This was a blind static code review with limited scope. Historical source and developer tests came from fixed commits, and we checked the SHA256 hashes of both developer logs. We reconstructed concise requirements and selected the scope around known defects, which may have helped both groups locate issues. We did not recreate the full runtime environments of the original repositories. We ran the controlled sample separately. All 6 developer tests passed, 8 independent counterexamples failed as expected and 2 positive controls passed. With only 3 independent samples and perfect scores in both groups, differences on larger tasks with fewer clues remain possible. We also did not separately measure the effect of asking reviewers to think through risks first without submitting a list.

The recommendation at the time of the experiment was as follows.

> Reviewers should use the finalized design, contracts and actual code to decide independently which behaviors and risks to verify. They can choose the order of checks. Verify which versions, scenarios and assertions the developer’s test evidence covers, and run additional checks for gaps or doubts. No separate risk list is required.
