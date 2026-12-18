# Design review rules and workflow applicability

## Current configuration

| ID | Check | Confirmed enabled models | Confirmed disabled models |
|---|---|---|---|
| R007 | Behavioral scenario coverage | — | — |
| R008 | Effectiveness of acceptance criteria | — | — |
| R009 | Consistency of interfaces and combined behavior | — | — |

## Evaluation and change history

The table above is the sole authority on which R rules apply at this stage. Match the full name of the model that produced the work. Separate multiple names with ` / ` and put `—` in empty cells. Unlisted models are unassessed. Keep their checks by default, with no assumption of proven effectiveness. Skip a check only for models explicitly listed as disabled. If no rules are active, keep the header and separator and put only `No active rules.` on the next line. See [checks and examples](../references/review-rules.md).

As of 2026-12-18, the previous decision stands. No model-specific settings have been confirmed. `skill-audit` updates the table after user confirmation.

Append decisions by rule and by the model that produced the work. Preserve the historical evidence. Apply only user-confirmed changes to the current configuration and the [changelog](../CHANGELOG.md). Record reasoning effort only as context for the evidence. When multiple models contribute, retain all necessary checks. An unknown model never inherits another model’s disabled settings.

| Evaluation date | R ID | Design model | Review model | Reasoning effort tested | Period and scope | Checks performed | Rounds with findings | Confirmed new issues | Latest finding | Evidence and limitations | User decision |
|---|---|---|---|---|---|---:|---:|---:|---|---|---|

No model-specific audits have been recorded. Mark unmeasured values as `unknown`. Separate initial review from re-review. Identify known misses, problems caught earlier and gaps in coverage. Count a new finding only once, even when verified repeatedly.

If a rule is disabled for only some models, preserve its exact wording here or link to the corresponding version so it can be restored.

## Workflow requirements and partial deactivation

Record the ID, type, task, model that actually performed the step, scope of use, date, evidence and limitations, user decision and original source location. Evaluate P requirements through controlled experiments. Exclude them from routine review statistics. No workflow requirements currently have model-specific settings. When disabling a requirement for some models, update the conditions in the everyday guidance and retain the wording and examples needed by other models. Requirements disabled for all supported models appear only in the [retirement log](retired.md).

## Open question · Submitting a separate walkthrough checklist before design review

On 2026-12-14, the decision was to let reviewers choose the order and keep a single independent initial review. Combining the previous two reviews consolidated responsibilities. The net effect of requiring a walkthrough first remains unknown. The [pilot, multi-card and related-card experiments](../experiments/INDEX.md) tested only GPT-6.3 Astra Ultra. Submitting a checklist first also added a round trip. The experiments did not isolate a walkthrough without submission or test Sol. Continue monitoring R007 and omissions across cards. The results do not justify retiring this step for all models. See the [original decision](../CHANGELOG.md).