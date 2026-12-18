# Code review rules and workflow applicability

## Current configuration

| ID | Check | Confirmed enabled models | Confirmed disabled models |
|---|---|---|---|
| R001 | Special cases for examples | — | — |
| R002 | Unjustified rejection of valid inputs | — | — |
| R003 | Duplicate implementation | — | — |
| R004 | Actions outside module authority | — | — |
| R005 | Weakened assertions that hide defects | — | — |
| R006 | Unrelated data in routine operations | — | — |
| R010 | Retired paths still in use | — | — |
| R011 | Claims of real integration based on test doubles | — | — |
| R012 | Hidden failures or disabled features | — | — |
| R013 | Incorrect test oracle | — | — |
| R014 | Internal capability missing from the public path | — | — |

## Evaluation and change history

The table above is the sole authority on which R rules apply at this stage. Match the full name of the model that produced the work. Separate multiple names with ` / ` and put `—` in empty cells. Unlisted models are unassessed. Keep their checks by default, with no assumption of proven effectiveness. Skip a check only for models explicitly listed as disabled. If no rules are active, keep the header and separator and put only `No active rules.` on the next line. See [checks and examples](../references/review-rules.md).

As of 2026-12-18, the previous decision stands. No model-specific settings have been confirmed. `skill-audit` updates the table after user confirmation.

Append decisions by rule and by the model that produced the work. Preserve the historical evidence. Apply only user-confirmed changes to the current configuration and the [changelog](../CHANGELOG.md). Record reasoning effort only as context for the evidence. When multiple models contribute, retain all necessary checks. An unknown model never inherits another model’s disabled settings.

| Evaluation date | R ID | Development model | Review model | Reasoning effort tested | Period and scope | Checks performed | Rounds with findings | Confirmed new issues | Latest finding | Evidence and limitations | User decision |
|---|---|---|---|---|---|---:|---:|---:|---|---|---|

No model-specific audits have been recorded. Mark unmeasured values as `unknown`. Separate initial review from re-review. Identify known misses, problems caught earlier and gaps in coverage. Count a new finding only once, even when verified repeatedly.

If a rule is disabled for only some models, preserve its exact wording here or link to the corresponding version so it can be restored.

## Workflow requirements and partial deactivation

Record the ID, type, task, model that actually performed the step, scope of use, date, evidence and limitations, user decision and original source location. Evaluate P requirements through controlled experiments. Exclude them from routine review statistics. No workflow requirements currently have model-specific settings. When disabling a requirement for some models, update the conditions in the everyday guidance and retain the wording and examples needed by other models. Requirements disabled for all supported models appear only in the [retirement log](retired.md).

## Historical questions still open

- On 2026-12-15, one proposed code review procedure was to send scenarios first and self-test evidence later. In the [retest with three sets of materials](../experiments/2026-12-14-review-high/REPORT.md), both models scored 24/24 in both groups. There were only 12 distinct defects. The user confirmed that reviewers should choose the order. There is no evidence this procedure was ever in force, so do not invent original wording for a retirement record.
- On the same day, the user approved removing fixed reminders from the general testing instructions, including T1 on rollback after exceptions, T2 on entry points and T4 on reproducing a failure first. The [single-task results](../experiments/2026-12-15-practice/REPORT.md) cannot establish a benefit across tasks. Each model was tested only once, and Sol improved on some tasks. Keep the approved removals. The requirement to run integration tests with real dependencies still applies. If similar coverage gaps recur, retest before deciding whether to add a workflow requirement.