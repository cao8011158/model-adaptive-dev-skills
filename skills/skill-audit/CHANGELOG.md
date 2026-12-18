# Skill audit changelog

## 2026-12-18 · Registering existing rules and retesting archived guidance

Use the [six questions](references/principles.md#six-questions) to identify guidance worth evaluating. Follow the [registration and evidence criteria](references/evaluation.md#identification-and-registration) to find unregistered R and P items and distinguish default safeguards from verified effects on a model. Audits for new models cover local and bundled archives. Changing reasoning effort alone does not trigger retesting. Registration, experiments, and restoration each require separate authorization. See the [behavioral test report](experiments/2026-12-18-audit-decisions/REPORT.md).

## 2026-12-18 · Review hits and defects found after approval

Attribute hits to the group that first found the defect and the checks it actually performed. Distinguish corrections before review from defects first discovered after approval. Report human reviews separately and preserve the original counting conventions for both historical formats. See the [mixed-format regression report](experiments/2026-12-18-review-sources/REPORT.md).

## 2026-12-18 · Review and finding records

Count R checks performed and confirmed F findings separately by batch. Deduplicate within each model group. Read v1 and v2 records together. Maintain model lists for partially disabled R rules only in the owning skill's applicability table.

## 2026-12-17 · Smaller experiment packages

The installation includes only [experiment reports and their index](experiments/INDEX.md). It excludes prompts, responses, logs, data, and experiment programs. Follow this convention for future experiments. The scripts that record routine reviews are unaffected.

## 2026-12-17 · Consistent criteria for audits and restoration

Check each skill's current applicability and retirement history. Evaluate R rules using checks actually performed and P requirements using controlled experiments. Added guidance for classifying historical records, enabling or disabling guidance by model, and restoring examples with their rules. Existing review metrics are unchanged.

[Current applicability](maintenance/compatibility.md) · [Retirement and restoration](maintenance/retired.md)

## 2026-12-17 · Review statistics from structured records

Added [instructions for reading review:v1](references/evaluation.md#stage-report-format) while preserving the limits of evidence from older records. The [writing and counting regression](experiments/2026-12-17-review-format/REPORT.md) used synthetic data. Write code to aggregate statistics as needed during routine audits.
