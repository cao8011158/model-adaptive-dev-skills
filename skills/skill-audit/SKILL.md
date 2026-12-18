---
name: skill-audit
description: Use only when the user explicitly requests a skill audit. Assess whether guidance still adds value, identify duplication and gaps, and recommend retesting or changes for specific models. Routine development, completing a task, and ordinary code reviews do not trigger an audit.
---

# Skill audit

Help the user decide which guidance to keep, simplify, add, or retire. Stay within the requested scope. If the user hasn't specified the skills or time period, ask. Suggest starting with the skills already under maintenance and the records since their last relevant audit. On first use, explain the available options. The user can choose all visible skills (including third-party skills) or a subset, and any date range.

## Local scope

Find the list of maintained skills in the maintenance directory the user specifies or in `skill-maintenance/README.md` alongside the skill installation root. Confirm the location if unclear. For installed skills missing from the list, ask in one pass which to maintain and which to ignore. Update the personal list according to the user's answers. Leave undecided skills unlisted. A one-time audit leaves long-term maintenance decisions unchanged.

Honor the user's scope and exclusions. When a model is first used or the primary model changes or gets an upgrade, consider both active guidance and relevant archives within scope. Consult archives only for evaluation. Leave them unloaded during routine work. A change in reasoning effort alone does not trigger retesting.

## Evidence

- To identify unnecessary complexity or gaps, apply the [six questions](references/principles.md#six-questions) to the instructions in effect and their actual impact. Consult project conventions, source code, or tests only when a conclusion depends on project facts.
- When auditing reviews and workflows, compare the instructions with maintenance records to find [unregistered or unverified R and P items](references/evaluation.md#identification-and-registration). Use [review statistics](references/evaluation.md#review-rules) to identify recurring defects and rules with no hits over an extended period.
- To assess [model applicability](references/evaluation.md#model-applicability), check the tasks and existing evidence, including [archives and retesting](references/evaluation.md#archives-and-retesting). Use [usage frequency](references/evaluation.md#usage-frequency) only to prioritize evaluations.

## Deliverables and permissions

Use the language requested by the user or specified by the project for human-facing deliverables. Describe the scope, verifiable findings, evidence locations, limitations, and recommendations. Distinguish hypotheses that need testing, confirmed problems, and decisions for the user. If evidence is insufficient, consider recommending further observation.

Save dated audit records locally in `skill-maintenance/AUDIT_HISTORY/`. Include the reporting period, models, findings, evidence, items to monitor, and user decisions. Keep separate records for multiple audits on the same day. For read-only requests, deliver the results in the conversation only. Keep personal records local and cite only shareable evidence in public materials.

You may update verified statistics, fix maintenance links with a single unambiguous target and no effect on behavior, and save materials from approved experiments. Obtain the user's consent separately for adding provisions, registering existing provisions, changing active behavior, starting experiments, disabling guidance, or restoring it. Proceed within any explicit authorization already granted. Record authorized changes in the relevant `CHANGELOG.md`.
