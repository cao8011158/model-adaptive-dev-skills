# Evaluation criteria

Choose the criteria that fit the audit question. Write ad hoc aggregation code when needed. Statistics play no role in routine development or acceptance. No data collector is required.

## Usage frequency

Use accessible session logs to identify successful reads of a particular `SKILL.md`. Report the number of reads and the number of distinct sessions separately. Exclude path mentions, search results, automatically supplied skill listings, and failed reads. Count multiple log entries for the same call once. List unverifiable records separately and describe coverage when logs are missing. Use reads only to prioritize evaluations. There is no need to count MCP calls or track routine elapsed time, tokens, or agent loops.

## Review rules

For design and development, consult the current table in each skill's `maintenance/compatibility.md` for model applicability and `references/review-rules.md` for the checks themselves. Interpret historical records under the rules in effect at the time. See `system-design-review/references/delivery.md` for design and `batch-dev-review/references/reporting.md` for development.

- Count each combination of authoritative batch, review round, and R ID once. Multiple groups or reviewers checking the same rule in a round contribute one check to the overall count. Separate initial reviews from re-reviews. For breakdowns by the model that produced the work or the model that reviewed it, add the relevant model to the deduplication key. One round can appear under several models, so calculate the overall total independently.
- Deduplicate findings by authoritative batch and F ID. Attribute findings first discovered during review to the group that found them. Record defects first discovered after approval separately. Exclude issues corrected before review. Use the confirmation status as of the audit cutoff and attribute each finding to its first registration date and the model that produced the original work. Count a defect once for each linked R rule and once overall. Include defects without a linked rule in the total. Report pending findings and false positives separately. Standalone registrations add no review rounds, checks, or hits. A missed defect requires evidence of the original version and scope reviewed.
- Report checks performed, confirmed defects, and the latest discovery date separately. A rule scores a hit in a round only if the same group both checked it and first recorded a confirmed defect linked to it. For a hit rate, deduplicate consistently and divide rounds with hits by rounds in which the rule was checked. Dividing total defects by checks gives a different metric. Zero checks means no sample. For later confirmations, determine the hit from the group that first registered the finding. Preserve the original counting conventions for older records. List unverified sources separately. A top-level registration alone establishes neither a hit nor a miss.
- For confirmed findings without a linked rule, look for similar causes across tasks and check whether a rule already covers them. Supply examples, frequency, models, and proposals for adding or extending rules. The user decides whether to add a rule. Keep original IDs and retirement history. Never recycle IDs.
- If extensive checks over a long period on representative tasks yield no new findings, investigate issues caught early, the preventive effect of reminders, and possible misses. Show evidence before suggesting continued observation, simplification, consolidation, or retirement. No fixed count triggers an automatic change.

## Stage report format

For older reports with localized v1 or v2 values, normalize the structured fields on a parsed copy before counting. Use the review writer's `normalize_history(record, legacy)` mapping when available, with `legacy` true only for v1. Preserve the original evidence and prose. Flag unfamiliar values for verification instead of treating them as unchecked or missed.

Read single-line JSON comments line by line. Each starts with `<!-- review:v1 ` or `<!-- review:v2 ` and ends with ` -->`. Skip the corresponding prose to avoid double counting. Deduplicate across worktrees by authoritative project and batch. First read records in append order through the audit cutoff, then select the reporting window by first discovery date or review date. For unknown versions, incomplete records, duplicate IDs, or updates without a matching original finding, identify the report and line number and flag the affected data for verification. List reports without structured records separately. Missing records do not establish zero hits.

- An object with `groups` represents one round. The `review_id` prefix is DR for design and CR for development. The `review_type` is `initial` or `re-review`. The `previous` field points to the preceding round and `version` identifies the candidate. Use YYYY-MM-DD for `date`. The `intervention` and `reason` fields capture the decision about human intervention and its basis at that time.
- Attribute each group by `scope`, the model that produced the work (`author`), `reviewer`, and `reviewer_model`. Preserve the `outcome` (`passed`, `changes_required`, or `pending`). Use `author_effort` and `reviewer_effort` only as context. In v2, count only the rules listed in `checked_rules`. An empty array means zero checks. Leave the reasons for omissions unknown. In v1, count only keys in `checks` whose value is `checked`. Exclude `not_checked`, `not_applicable`, `insufficient_evidence`, and `carried_forward`. Keep historical check counts independent of today's configuration. Include human reviews in overall checks and report human reviewers separately, outside all reviewer model groups.
- A group may include `findings`. In v2, standalone `findings` can also appear at the top level, with top-level `author` and `version` and no reviewer. Each finding has `id`, `description`, `evidence`, `status` (`confirmed`, `false_positive`, or `pending`), and `rules`. Optional fields include project-defined `severity` and a `missed` flag. An empty list of linked rules means unclassified. Apply subsequent `updates` by F ID. Use the latest status and missed flag, treating an absent flag as false. A v1 update also identifies the source round. In v2 the F ID alone can identify the finding. Retain the original date, model, scope, and rule links.
- A group's `rechecks` record the results and evidence for existing findings. Development reviews also record `failures`. A recheck result (`resolved`, `unresolved`, `recurred`, or `pending`) neither adds an F ID nor changes confirmation status. Count rules the group actually rechecked as checks in that round.

The [regression report](../experiments/2026-12-17-review-format/REPORT.md) covers format validation only. Routine audits run independently of the experiment programs.

## Identification and registration

Compare new user requirements, active instructions, maintenance records, and recurring defects across tasks to find missing, duplicate, or unnumbered guidance. First establish its purpose. User preferences, project contracts, permissions, and engineering constraints have independent grounds. A model upgrade alone cannot revoke them. When only the method of enforcing a constraint is in question, evaluate just that method.

- **R** rules require a reviewer to check for a class of defects. Assign an ID when creating the rule. Write the check in the owning skill's `references/review-rules.md`. Examples can illustrate the expectation, error, cause, and correct handling. Enable, disable, and restore examples with the rule.
- **P** requirements prescribe steps, their order, or a method. Assign an ID when applicability varies by model, effectiveness needs evaluation, or simplification or retirement is under consideration. Preserve the actual location of the instructions and their conditions of use. Keep P items out of the current R configuration table, `checked_rules`, and review statistics.
- Leave temporary task requirements unregistered. Routine deduplication, consolidating responsibilities, removing project-specific dependencies, or dropping temporary workarounds requires no new ID. Finding a defect during routine work does not automatically create a rule.

When a similar item exists, first consider recommending a link, extension, or restoration. For omissions, propose adding new guidance or registering existing guidance and wait for approval to register it. Design and development share an ID space. Check active and historical IDs in both skills. For R and P separately, take the highest historical number in that series and add one. Leave old gaps unfilled. Restore items under their original IDs. If uniqueness cannot be verified, explain the gap and defer assignment.

Update only the owning skill's instructions, `maintenance/compatibility.md`, and `CHANGELOG.md`. Use existing files regardless of where the requirement came from. Create no additional lists. Record purpose, location, applicable tasks, models, and evidence status. An unverified R rule may apply as a default safeguard. Leave unevaluated models out of both confirmed model columns. Registration alone establishes no evidence of effectiveness.

## Model applicability

For each item in scope, check the active instructions, active and partially disabled items in `maintenance/compatibility.md`, fully retired items and restoration history in `maintenance/retired.md`, and the relevant change and experiment records. Mark uncovered models or tasks as unverified. A decision to disable guidance for one model does not transfer to another. Assess mixed models separately. Keep existing safeguards if attribution is unclear.

Recommend initial validation of new, newly registered, or still unverified guidance that addresses a capability gap, even when the model is unchanged. Registration alone does not require retesting provisions with existing evidence. Respect the user's decisions. When revisiting a recommendation, identify new evidence or changed conditions.

- For R rules, use the model that actually produced the reviewed work. Review the counts for checks performed, hits, confirmed defects, and documented misses. Zero checks means no sample. Suggest collecting more records or running a controlled experiment as needed.
- For P requirements, compare task outcomes with and without the guidance for the model performing the step. Distinguish the performer from downstream users.
- For tool-oriented skills, compare performance with and without guidance by model and specific task. Check whether other skills still require reading guidance that can now be omitted.

## Archives and retesting

When a model is first used or the primary model changes or gets an upgrade, evaluate active, partially disabled, retired, and archived items in scope. Use reasoning effort only as context. Skip items the user explicitly excludes. Reuse applicable evidence that has already been verified.

Find archives through the local maintenance list and check for any bundled `archived/<name>/` directories under this skill. Deduplicate by name and version. Explain differences when versions conflict. Consult only relevant changelogs, applicability records, experiment indexes, and reports, plus frozen instructions if necessary. Treat archived `SKILL.md.disabled` and legacy `SKILL.md` files as reference material. Neither run them as installed skills nor ask whether to add them to the maintenance list. State what remains unknown when materials are missing.

If a model lacks evidence for the relevant tasks, recommend comparing performance with and without the guidance. Based on results, recommend keeping, simplifying, disabling, leaving archived, or restoring the guidance. Obtain consent before running experiments or changing activation status.

## Enabling, disabling, and restoring guidance

The user decides whether to enable, disable, retire, or restore guidance before any change. Update each skill independently and preserve the other skill's configuration.

1. For a partially disabled R rule, record full names of the models that produced the work only in the owning skill's [current configuration](#current-configuration) table. A model may appear in only one of the enabled and disabled columns. Unlisted models are unevaluated and default to enabled. Keep model lists out of checks and examples. In the evaluation section, preserve scope, date, evidence, limitations, user decision, and original location. For a partially disabled P requirement, also update the conditions in the day-to-day instructions.
2. Once all supported models are confirmed disabled, remove the item from the current table and retain shared navigation. When removing the last R rule, keep the table header and separator and write `No active rules.` on the next line. Move the original ID, owning skill, purpose, source file and heading, related entry points, exact text or frozen version, templates and examples, decisions by model, dates, experiments, replacement behavior, and restoration conditions into the retirement record. Remove routine instructions and any implicit requirements to consult them. Preserve the original meaning of historical statistics.
3. When a similar gap appears, verify the scope that applied at the time. Once restoration is approved, use the original ID and restore necessary instructions, templates, examples, and entry point references in the current structure. Update applicability and the changelog. Append the date, reason, and new location to the retirement record. Check entry points, evidence links, review recording, and readability of historical records.

## Current configuration

In the owning skill's `maintenance/compatibility.md`, use the heading `## Current configuration` and the header `| ID | Check | Confirmed enabled models | Confirmed disabled models |`. Separate multiple model names with ` / ` (a slash with a space on each side).

## Experiment goals and deliverables

- When content changes, state the limits of earlier evidence. If a specific concern about unnecessary complexity arises, consider proposing a separate experiment. Respect user preferences and project constraints.
- Explain the question, expected value, and cost before seeking approval. Start only after approval. The agent may design the method. Prefer comparable historical prompts and acceptance criteria when available. The results should distinguish how the presence or absence of the target guidance affects task quality. Eliminate or disclose confounders such as project instructions and historical memory. Compare efficiency when useful.
- For each experiment, keep only the report under the relevant skill's `experiments/` directory and update its index. State the objective, tested models and versions, task scope, control conditions, scoring criteria, key results, conclusions, and limitations. Keep original prompts, responses, logs, per-run data, experiment programs, and archives out of the skill. Update the changelog and, as needed, the evidence for applicability. Separate observed results from changes awaiting approval. Leave effects on untested tasks or models unknown.
