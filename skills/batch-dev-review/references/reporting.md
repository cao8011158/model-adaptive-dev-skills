# Stage reports and development handoffs

## Reporting model

The lead agent maintains a single `STAGE_REPORT.md` in the authorized batch directory. Append facts, assessments, decisions, and evidence chronologically from design through delivery. Reference the relevant issues, design, and acceptance criteria in progress entries. Recover the current state from relevant entries. There is no need for a status summary at the top or for copying every development, self-test, review, and fix update to the issue. If writing is unauthorized or the file is unavailable, provide the report in the conversation and state that it was not saved. Follow the user's preferred presentation.

## When to report

At takeover, state the goal, baseline, scope, and known blockers. Report meaningful progress according to user preferences. At the end of each development, self-test, batch review including functional acceptance, fix, or delivery stage, the lead agent verifies results and saves the record before sending conclusions and links to the user. Flag decisions promptly. Continue under existing authorization. Make the final response self-contained, covering actual delivery, evidence and its limits, failures, restrictions, and pending decisions.

## Summary of development, refactoring, or fixes

Record the batch timing, tasks, contributors and actual models, purpose of the changes, key files and behaviors involved, capabilities preserved, candidate, and commit status. Link the actual diff, dependencies, test scope, results, and unverified items to [acceptance criteria and raw logs](evidence.md#test-and-review-records). Identify the actual development or fix model for each task and changed scope. Preserve attribution for unchanged portions. Use `unknown` when attribution cannot be confirmed. Never substitute the lead agent's or reviewer's model. Identify the source if the contributor's report is the only evidence. Use the template below for fixes.

## Independent review summary

Reviewers return conclusions and evidence. After verification, the lead agent uses the [recording script](../scripts/record_review.py) and [input format](record-review.md) to append the batch's `CR-XXX` record. Write a combined round once, grouping by scope, actual development or fix model, and reviewer. Design reviews use DR. F IDs are shared across the entire batch. Include only rules actually checked in each group's `checked_rules`. An empty list is valid. Describe gaps in required delivery evidence in the conclusion. Avoid guessing why an item is missing.

Keep development, self-test, and integration corrections made before review in ordinary progress entries and test evidence. Exclude them from review findings. Record problems first found in initial review or re-review in the discovering group's `groups[].findings`. Retain that source even for pending findings. Reserve top-level `findings` for residual problems first discovered after the corresponding scope passed independent review. Register each problem once per batch. Reuse the original F ID thereafter.

Give a re-review its own round ID, link the previous round, and list only the affected scope. Use `updates` for later confirmation and `rechecks` for verification of existing findings. Keep the original F ID for unresolved or recurring problems. Each round, the lead agent applies the [human intervention rules](escalation.md#track-failed-fixes-by-finding) to determine and record the consecutive failed fix count, intervention decision, and reason. Classify new problems caused by a fix according to when they were first discovered.

Explain the triggering scenario, expected behavior, actual impact, existing or additional verification, pending checks, and subsequent decisions in the text or linked evidence. Use the next section for regular fix records as well.

## Development fix record

```markdown
## Development fixes

- Time · <date and time>
- Related review · <review ID if available>
- Fix version · <actual version or baseline and fix diff>
- Development model · <model version and reasoning effort>

| Problem or existing ID | Fix | Self-test result |
|---|---|---|
| <problem description or original F ID> | <actual change> | <result> |

- Test evidence · <log link>
- Next step · <re-review or other decision>
```

## Checks before saving and delivery

Record acceptance coverage, remaining blockers, authorized delivery scope, and actual completion. Retain baseline failures under identical conditions, reasons for changes, sources of authorization, and raw logs. Protect secrets and user data. Clean up only temporary artifacts from this batch that are no longer needed and whose contents are safely saved.

## Cross-session handoff

Provide the current task, candidate worktree, version, and next step. Link relevant entries in `STAGE_REPORT.md` and raw evidence as needed. Identify incomplete dependencies, restriction IDs, open questions, and authorization boundaries.

On takeover, check that the workspace, actual version, and diff still match what was tested. Identify what earlier evidence still covers. Retain original finding IDs, consecutive failed fix counts, and any human intervention decisions already triggered.

## Scope of statistics

During routine work, record only the facts and decisions that arise naturally in this batch. Reserve statistics scripts for later analysis of skill performance, rule effectiveness, and possible updates as needed. The review recording script only validates and saves records. Routine work requires no statistics scripts, historical statistics reports, or cumulative totals across batches. Statistics never trigger workflow decisions or automatic updates.
