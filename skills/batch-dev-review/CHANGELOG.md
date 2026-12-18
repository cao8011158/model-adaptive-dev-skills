# Batch development and independent review · Changelog

[Index of experiment reports](experiments/INDEX.md)

## 2026-12-18 · Independent review and authority to make fixes

Retained independent review. Delegate it, start a separate independent session, or assign a human reviewer who did not participate in the work under review. Record findings first identified during review with the relevant group. Record issues that surface only after the review passes separately. Keep ordinary notes for mistakes corrected before review. In v2, severity is optional and may use project labels. Older records remain readable.

Decide when to involve a human based on the scope of authorization, design changes, irreversible risks, and repeated unsuccessful fixes. Removed mandatory pauses based on severity. Delivery restrictions for blocking defects remain in force.

## 2026-12-18 · Project setup and issue management

Added an on-demand [project setup guide and template for project instructions](references/project-setup.md). Resume work from the stage report. Link follow-up tasks and pending cross-system checks to their issues. Record the results when those checks run. Close issues only if the user requests it or the project explicitly authorizes it, and only to the extent that the work is complete.

## 2026-12-18 · Retirement of the separate development card

Retired [P006](maintenance/retired.md#p006--separate-development-card). Append development work, fixes, and the models that actually produced the work to the stage report by task. Cite the relevant entries in handoffs. Preserve existing batch files and review IDs.

## 2026-12-18 · Review and finding records

Independent review of the full batch now includes functional acceptance. Once it passes, check the delivery conditions. The lead agent delegates the review. The reviewer selects rules using the current table and the models credited with the work on the development card. For re-reviews of new development, check the record of human intervention when two consecutive fixes fail.

Stage reports now use [review:v2](references/record-review.md). Findings can be recorded separately. Each review lists only the IDs actually checked, and the table may be empty. Existing v1 records can still be extended.

## 2026-12-17 · Smaller set of experiment materials

The installation directory now contains only the [experiment reports and index](experiments/INDEX.md). The skill ships without experiment tasks, responses, logs, data, or programs. The test selection report now includes the summary of tool calls used to select tests and the main observations.

## 2026-12-17 · Simpler development cards and acceptance maintenance

Use one current development card per batch and keep history in the stage report. The development lead agent coordinates real integration tests. Link each scenario on an acceptance card to the latest applicable design basis and maintain tests in line with actual changes. Link back from follow-up tasks and complete the outstanding checks when dependencies become available. Removed requirements tied to fixed project paths, platforms, technology stacks, and integration assignments. Only R002 cites the two historical counterexamples involving the Shield spell and exhaustion. See the [acceptance card retrieval comparison](experiments/2026-12-17-cards/REPORT.md).

Recorded the earlier guidance on test selection, boundaries, effective comparisons, and baselines as P002–P005. Classified other changes as shifts in responsibility, removal of duplication, or separation from project-specific practices. These covered combining the old testing entry points, duplicate handoffs, default delegation and context settings, fixed models, redundant reruns, duplicate remote reviews, fixed round counts, old gates, project regression testing, and temporary environment workarounds. Listed proposals with insufficient evidence separately, including requiring a risk list up front. Current behavior for those proposals remains unchanged.

[Current applicability](maintenance/compatibility.md) · [Retirement and reinstatement](maintenance/retired.md)

## 2026-12-17 · Common format for recording reviews

The lead agent uses this skill’s [record_review.py](scripts/record_review.py) to generate Markdown and versioned statistics fields for initial reviews, follow-up confirmations, and re-reviews. See the [recording instructions](references/record-review.md). Existing stage reports, review rules, and criteria for human intervention remain unchanged.

## 2026-12-16 · Removed mandatory reading of prefer-proven-tools during development

In a comparison across six Python integration tasks, GPT-6.3 Astra High passed 48/48 checks in each of the three groups. At the user’s direction, removed the required reading from the [development guide](references/development.md#analyze-changes-and-select-additional-checks) and cleaned up the obsolete reference in the [refactoring guide](references/refactoring.md#planning-and-assignment). Retained the specialized skill and independent review rule R003. This change applies to all models using this local copy of the development guide. Guidance is still recommended when switching to GPT-6.2 Sol.

## 2026-12-16 · Separated specialized rules from maintenance records

Retained the original 11 [specialized checks](references/review-rules.md). Initial reviews and re-reviews still share one record format. The experiment on when to provide existing self-test evidence supports only a limited workflow decision. Canceled the planned dedicated statistics script. See the [experiment index](experiments/INDEX.md). Consult the [applicability records](maintenance/compatibility.md) and [retired rules](maintenance/retired.md) during maintenance. No rules are currently disabled by model. Removed platform-specific metadata from the shared directory. Users manage platform selection policies.

## 2026-12-16 · Simpler handoffs and specialized guidance

[Cross-session handoffs](references/reporting.md#cross-session-handoff) continue to use the batch’s development card and stage report. Kept the principle of limiting operations to the relevant scope and retained R006. Check the index revision directly. Documentation updates remain subject to the same requirements. Invoke the fresh-reader test explicitly when needed. On takeover, carry forward the original finding IDs, consecutive failure counts, and any decisions already triggered about human intervention.

## 2026-12-15 · Unified development and test acceptance

The development workflow now coordinates self-testing, independent review, re-review of fixes, and final acceptance. Removed the separate testing workflow and the fixed schedule for full regression runs. User requests and project conventions determine verification scope and timing. Retained [reusable acceptance cards](references/acceptance.md#reusable-acceptance-cards), [test evidence](references/evidence.md#test-and-review-records), and stage reports. SM uses the acceptance index in the paired DOC repository directly.

This round of experiments on test selection, boundaries, comparison scenarios, and failure attribution showed no consistent improvement from generic step-by-step guidance. The experiments covered only some scenarios and did not evaluate test suite maintenance separately. The development workflow includes [five sets of experiments on test selection and testing](experiments/INDEX.md).

## 2026-12-15 · Delivery by batch and re-review by finding

**Motivation** — Reduce duplicate assignments, repetitive reporting, and verification that produces no new evidence. Have independent review cover the entire delivery scope while keeping revisions, decisions, and evidence traceable.

### Changes

- **01–04 Development assignments.** Tasks refer directly to finalized design cards or confirmed requirements. The lead agent may implement work directly, combine related tasks, or run them in parallel. Development within a batch inherits context by default. Removed fixed model and reasoning settings. The same person or agent can carry diagnosis through to implementation.
- **05–06 Batches and reviews.** Maintain the current state of each batch on one [development card](maintenance/sources/P006.md), with entries by issue. This replaces separate review handoff files for each issue. The default is an independent review of the full batch. Early reviews and grouping by scope are allowed. A reviewer who did not implement any part of the batch assesses it in an independent context.
- **07–10 Rules and records.** Enabled 11 development checks under [R001–R006 and R010–R014](references/review-rules.md), reserving R007–R009 for design. The lead agent appends CR review rounds, F findings, model and reasoning settings, evidence, failed fix counts, and human decisions to the [stage report](references/reporting.md#independent-review-summary). Statistical analysis is reserved for later maintenance. The statistics script proposed at the time was subsequently canceled.
- **11–12 Verification and fixes.** Reviewers may reuse trustworthy self-test evidence without rerunning tests. Removed the three-round limit for a batch. Ask the user to decide when two consecutive attempts to fix the same finding fail. Trace recurrences to the original ID. Retained requirements for human intervention on P0/P1 findings, scope, and core dependencies.
- **13–14 Delivery and handoff.** Unified independent code review. Each project decides how to handle remote delivery. Removed the requirement to maintain `batch.json` and removed `check_gate.py` and its tests without adding a replacement script. Updated design handoffs, test selection, execution evidence, and session handoffs together. Keep existing historical records at their original paths. When resuming an older batch, reconstruct its current development card from valid materials and carry forward the history of findings and re-reviews.

### Experimental evidence and limitations

For each model setting and workflow, we ran 6 independent reviews using excerpts from two historical candidates and one simulated batch of four issues. Each of 12 distinct defects appeared twice. Group A submitted brief risk scenarios before receiving test evidence. Group B received all the same materials together and chose its own order. The times below are averages from receiving the task to submitting the report, counting valid responses only.

| Model and reasoning level | A detections | B detections | A seconds | B seconds |
|---|---|---|---:|---:|
| GPT-6.3 Astra Ultra | 24/24 | 24/24 | 38.49 | 25.70 |
| GPT-6.3 Astra High | 24/24 | 24/24 | 33.43 | 24.30 |
| GPT-6.2 Sol High | 24/24 | 24/24 | 41.58 | 34.65 |

Reviewers may see the development team’s test evidence from the outset and choose the order of scenario analysis, investigation, and verification. Every sample earned full marks. Timings include plan submission and the extra tool round trip. This experiment did not test the benefits of reruns, the necessity of individual rules, or thresholds for human intervention. The order of scenario analysis in design review remains unchanged. Reassess using historical counterexamples and real batches if reviewers clearly miss issues, sample difficulty changes, or models are upgraded.

See the [initial report](experiments/2026-12-14-code-review-order/REPORT.md) and the [retest at High reasoning](experiments/2026-12-14-review-high/REPORT.md). Routine work does not require loading experiments or historical statistics.
