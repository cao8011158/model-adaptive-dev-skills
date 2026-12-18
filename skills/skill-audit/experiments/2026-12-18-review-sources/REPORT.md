# Defect attribution and compatibility with historical records

2026-12-18 · Windows · Python 3.12.14 · Regression tests with synthetic data. We tested both recording scripts and the audit counting conventions. We did not score model capabilities.

## Where findings originated

For design and development separately, we held the rule, review scope, and defect constant and varied when the defect first came to light. We used the actual writers to append records to temporary stage reports. We independently read the single-line JSON, counted findings by original review group, first registration, and later confirmation, and compared each result with the expected value. All examples of discoveries after approval included evidence of the original version and scope.

| Review and time of first discovery | Checks performed | Confirmed defects | Rounds with hits | Confirmed misses |
|---|---:|---:|---:|---:|
| Design R008, during review | 1 | 1 | 1 | 0 |
| Design R008, after approval | 1 | 1 | 0 | 1 |
| Development R003, during review | 1 | 1 | 1 | 0 |
| Development R003, after approval | 1 | 1 | 0 | 1 |

Corrections during ordinary self-testing generated no review statistics. A defect recorded separately after approval counted as zero misses until marked as missed. Adding evidence and confirming the miss still added no hit. New findings during re-review belonged to the re-review group. Rechecking an existing finding left the defect count unchanged.

## Old and new records

- In one batch, v1 recorded design and code reviews, then v2 appended confirmations, re-reviews, and defects found after approval. Expected and actual results matched at 4 checks, 3 confirmed defects, 2 hits, and 1 miss. The original text remained byte-for-byte intact.
- Deduplicating 125 historical test files by content yielded 47 distinct files. The writers could append to 42 valid v1 examples and 1 plain-text file. They rejected 2 files with unknown versions and 2 with invalid carryovers, leaving all four unchanged. We also verified appends using two sets of v2 examples from before this change.
- All 8 JSON examples across both skills passed in sequence. Checks behaved as expected for deduplication across models within a round, empty check lists, disabling and restoring rules, confirming pending findings within a group, identifying human reviewers, using or omitting project-specific severity levels, rejecting duplicate rechecks in a round, and requiring an intervention decision and reason after two consecutive failures.

## Limitations

These tests cover format and counting. The scripts cannot infer actual discovery times, evidence quality, context isolation, or repair risk from the fields. The lead agent still determines attribution at first registration and whether human intervention is needed based on the facts. Leave the source unknown when older records lack it. The counting code served only the tests and plays no role in routine work.
