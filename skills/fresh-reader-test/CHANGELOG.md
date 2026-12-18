# Fresh-reader test · Changelog

[Experiment index](experiments/INDEX.md)

## 2026-12-18 · Apply the same context requirements to initial tests and retests

Start a fresh, independent context for every agent reader in both initial tests and retests. For a retest, use a new reader who took no part in writing, revising, or earlier tests.

## 2026-12-18 · Retest with a new reader

After revisions, retest affected tasks with a new reader who took no part in earlier tests, writing, or revisions. Give agent readers an independent context that inherits nothing from the original conversation.

## 2026-12-17 · Reduce the experiment materials in the installation

The installation includes only the [experiment reports and index](experiments/INDEX.md). It excludes prompts, responses, logs, data, and experiment programs.

## 2026-12-17 · Consolidate maintenance records

Recorded when to use opt-in testing for both models. Changes in responsibility under the earlier documentation workflow remain in the historical record and add no steps to the test.

[Current applicability](maintenance/compatibility.md) · [Retirement and reinstatement](maintenance/retired.md)

## 2026-12-16 · Keep testing opt-in

Both GPT-6.3 Astra and GPT-6.2 Sol ran at High reasoning effort in the [original experiment](experiments/2026-12-16-doc/REPORT.md). Users still choose when to run a test. Removed platform-specific metadata and kept the explicit invocation requirement in the skill entry point. Users who need to prevent automatic selection can enforce that in their platform settings.

## 2026-12-16 · Scope of documentation testing

Run [fresh-reader-test](SKILL.md) only when the user explicitly requests it. Continue to follow project requirements for keeping documentation in sync and documenting source code.

On 2026-12-16, six simulated projects tested sections 5.1 and 5.2 together. Documentation coverage scores without and with guidance were GPT-6.3 Astra High 24/24 → 24/24 and GPT-6.2 Sol High 23/24 → 24/24. An ambiguous exit code accounted for the only difference.

In 5.6, revising based on reader feedback did not improve completion rates on held-out tasks compared with author self-review. All four readers found that the documentation omitted how to obtain a refund ID from a ticket number. One revision introduced an unsupported requirement. Keep testing opt-in and check factual accuracy separately. Each condition had just one draft per task. All readers were agents. The experiment involved no real users or products.

[Experiment report](experiments/2026-12-16-doc/REPORT.md)
