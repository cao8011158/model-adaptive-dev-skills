# Stage report writing and counting accuracy

2026-12-17 · review:v1 · Python 3.12.14 on Windows. The tests used synthetic data. They involved no real project reviews or model comparisons.

## Results

| Check | Result |
|---|---|
| 30 inputs, including two worktree copies and one legacy record | 27 authoritative reports in the new format. The aggregate matched the expected result. |
| 14 rules compared separately for initial reviews and re-reviews | All 28 comparisons matched on checks performed, rounds with hits, new finding counts, and most recent discovery dates. |
| Initial review | 35 checks, 5 hits |
| Re-review | 7 checks, 1 hit |
| Deduplication by batch and F ID | 8 confirmed new findings, including 2 with no linked rule. Also 1 false positive and 1 pending finding. |
| Different models checking the same rule in the same round | Attribution remained correct when group order was reversed. The overall total counted the check once. |
| Variations in how records were written | All 8 passed separately and in combination. |
| Invalid inputs and conflicts | All 37 were rejected. Existing reports remained byte-for-byte unchanged. |
| Other edge cases | Non-ASCII paths, UTF-8 BOM, original text without a final newline, preview mode, and comment delimiter characters all passed. |

Reviewers checked R003 in 3 initial review rounds. They found 3 confirmed new issues in 2 of those rounds, for a hit rate of 2/3. They also checked R003 in 3 re-review rounds. An existing finding remaining open, being resolved, or recurring never increased the new finding count. Later confirmations retained the original discovery date and the model that produced the work. When an initial review linked one issue to multiple rules, each rule could score a hit, while the overall total counted the issue once.

## Method and limitations

We reused the expected results saved in advance for the December 16 experiment. We encoded the same facts as structured inputs, wrote temporary reports using both actual command-line scripts, and compared the results with the saved answers. Test code independent of the writers read the single-line JSON records.

The earlier experiment parsed free text and initially passed 4 of 8 variations. This time, similar wording changes appeared in free-form fields such as descriptions and evidence. Changes to groupings and levels preserved structured meaning. Dates mixed into status values, whole sentences in place of field values, and formatted IDs were rejected outright. The experiments used different input methods, so the results cannot establish any improvement in automatic recognition of legacy reports.

An independent review found that the original experiment counted only the first group's model in each round and that the writers allowed a group to carry forward another group's results. We fixed both issues and added tests for both group orders and rejection of cross-group carryover. Carrying forward results for the same scope requires a matching scope name in the previous round. The tests cover writing, parsing, and counting. They cannot establish whether review conclusions are true or prevent manual edits that bypass the scripts.
