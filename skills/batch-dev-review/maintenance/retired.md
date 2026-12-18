# batch-dev-review retirement and restoration log

[Current applicability](compatibility.md) lists only active and partially disabled items. When an item is fully retired, preserve its original ID, wording, related materials, models and tasks, user decision and evidence. If restoration is authorized, append the date, reason and new location under the original ID. Preserve the original decision.

## P002 · Prescribed steps for selecting tests

The [frozen excerpts](sources/P002.md) preserve the entry point and the “Test selection and execution” instructions from `references/execution.md`. The aim was to avoid missing affected paths. The user approved removing the prescribed guidance on 2026-12-15. `batch-dev-review` recorded the decision retrospectively on 2026-12-17. The requirement was removed for GPT-6.3 Astra and GPT-6.2 Sol, both tested at High. In the [test selection experiment](../experiments/2026-12-15-selection/REPORT.md), both models detected 21/21 across all five groups when using the first 6 tests selected per task. Sol detected 20/21 in every group with the first 3. The experiment covered one repository and eight simulated changes.

Developers select tests based on the actual changes. If they frequently overlook upstream or downstream effects, restore the relevant reminders under “Development and self-testing” in `references/development.md`.

## P003 · Mandatory enumeration of test boundaries

The [frozen excerpts](sources/P003.md) preserve the entry point and the “Test selection and execution” instructions from `references/execution.md`. The aim was to prevent missed boundaries. The user approved removing the prescribed guidance on 2026-12-15. `batch-dev-review` recorded the decision retrospectively on 2026-12-17. The requirement was removed for GPT-6.3 Astra and GPT-6.2 Sol, both tested at High. In the [general boundary experiment](../experiments/2026-12-15-boundary/REPORT.md), Astra scored 64/64 and Sol 63/64 both without hints and with detailed hints. The experiment covered one small library with an explicit contract.

Retain domain constraints. If developers repeatedly miss edge cases involving counts or states, the general guidance tested in this experiment can be restored under “Development and self-testing” in `references/development.md`.

## P004 · Standard reminder to choose informative comparison cases

The [frozen excerpts](sources/P004.md) preserve the entry point and the “Scenario coverage by test level” instructions from `references/execution.md`. The aim was to reduce redundant tests that fail to distinguish outcomes. The user approved removing the prescribed guidance on 2026-12-15. `batch-dev-review` recorded the decision retrospectively on 2026-12-17. The requirement was removed for GPT-6.3 Astra and GPT-6.2 Sol, both tested at High. In the [four-task retest](../experiments/2026-12-15-contrast/REPORT.md), the reminder “Choose comparison cases that can produce different outcomes.” brought Astra from 95/96 to 96/96. Sol scored 96/96 in both groups. Scores were near the ceiling, with ties in 15 of 16 pairs.

Developers choose the comparison cases. If tests repeatedly fail to distinguish faulty implementations, retest this sentence under “Development and self-testing” in `references/development.md`. Leave the other requirements in that paragraph retired.

## P005 · Baseline comparison for failure attribution

The [frozen excerpts](sources/P005.md) preserve the entry point and the “Handling failures and retesting” instructions from `references/results.md`. The aim was to reduce confusion between new and pre-existing failures. The user approved removing the prescribed guidance on 2026-12-15. `batch-dev-review` recorded the decision retrospectively on 2026-12-17. The requirement was removed for GPT-6.3 Astra and GPT-6.2 Sol, both tested at High. In the [four-task attribution experiment](../experiments/2026-12-15-attribution/REPORT.md), both models correctly attributed 11/11 failures and fixed 4/4 issues with and without a one-sentence reminder. The experiment tested only the short reminder. It did not evaluate every detail of the original wording separately.

Developers must still establish the cause of a failure and compare against the baseline as needed. If they frequently confuse new and pre-existing defects, the step can be restored under “Establish the cause before acting” in `references/escalation.md`.

## P006 · Separate development card

On 2026-12-18, the user retired the requirement to create and maintain a separate `DEVELOPMENT_CARD.md` for every batch. Its purpose was to help the next agent quickly establish the current state without reading the entire history. The [frozen excerpts](sources/P006.md) include the template and the original references from both skills. In the [handoff experiment](../experiments/2026-12-18-handoff/REPORT.md), GPT-6.3 Astra High and GPT-6.2 Sol High each answered 4/4 correctly under each of three document structures. In all 8 tasks that supplied a separate development card, the agent still consulted the report. The experiment evaluated only reading the materials. Concurrent writing and long-term maintenance remain untested.

Continue using the batch’s stage report, tasks and original evidence. Record which model produced each part of the work. Keep historical cards available for reference. If handoffs in long batches repeatedly omit blockers or misidentify candidates or the models responsible, retest and obtain confirmation before restoring the template after “Taking over and splitting batches” in `references/development.md`. Check related entry points against the frozen excerpts.