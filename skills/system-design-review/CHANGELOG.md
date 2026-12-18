# System assessment and design · Changelog

[Experiment report index](experiments/INDEX.md)

Dates identify versions. This log records maintenance decisions and supporting evidence. For day-to-day design work, see [SKILL.md](SKILL.md).

## 2026-12-18 · Independent review and the origin of findings

Retained independent review. Delegate it, use a separate session, or arrange a human reviewer who did not take part in the work. Register findings discovered during review with the group that found them. Record problems that surface only after review passes separately. Keep self-corrections made before review in ordinary work notes. Version 2 allows projects to omit severity or use their own labels. Earlier records remain readable.

## 2026-12-18 · Project setup and issue tracking

Added an on-demand [project setup guide and project instructions template](references/project-setup.md). Users can record ideas without starting design. When creating a card, link an existing issue first. If none exists, follow project conventions and authorization to create one. Design cards specify trade-offs, responsibilities, and completion criteria. Handoffs link to the relevant resources.

## 2026-12-18 · Development handoff

With the retirement of P006 in `batch-dev-review`, the batch directory no longer requires separate development cards. Developers still receive the design cards and the stage report for the same batch.

## 2026-12-18 · Recording reviews and findings

Design cards identify the model that actually produced each part of the design. The lead agent delegates to an independent reviewer who selects rules using the authoring model and the current configuration table. Reviewers remain free to choose the order in which they read cards and reason through scenarios.

Stage reports now use [review:v2](references/record-review.md). Findings can be registered independently. Reviews list only IDs actually checked and may have an empty list. Existing v1 records still support follow-up entries.

## 2026-12-17 · Smaller experiment archive

The installation now includes only [experiment reports and their index](experiments/INDEX.md). Prompts, responses, logs, data, and experiment programs are excluded.

## 2026-12-17 · Simpler design cards and handoffs

Locate the batch from the task and existing project materials, removing dependencies on a fixed directory, ticket format, or data schema. Design cards retain verifiable completion criteria and add scenarios as needed. Development owns work assignments. Interface agreements cover the interfaces, and completion criteria cover combined outcomes. Put deferrals in scope, open questions beside the relevant content, and initial review and re-review links at the top of the card. R008 still checks the effectiveness of acceptance criteria. R009 focuses on interfaces and combined behavior. Independent review and handoff remain in place.

The [scenario experiment](experiments/2026-12-17-scenarios/REPORT.md) supports listing the fixed table under P001. Combining reviews and dropping advance implementer assignments and the separate integration table were changes in responsibility. No review rule was disabled on that basis.

[Current applicability](maintenance/compatibility.md) · [Retirement and restoration](maintenance/retired.md)

## 2026-12-17 · Consistent review record format

The lead agent uses this skill's [record_review.py](scripts/record_review.py) to generate Markdown and versioned fields for analysis covering initial review, subsequent confirmation, and verification after fixes. See the [recording instructions](references/record-review.md). Existing stage reports, review rules, and criteria for human intervention remain unchanged.

## 2026-12-16 · Made prefer-proven-tools optional for design assessments

At the user's request, removed the mandatory reading step from the [assessment guide](references/discovery.md#guidance-by-impact). Retained the refactoring principles and the specialized skill. This change applies to all models on this machine. Existing controlled comparisons covered Python development tasks. They did not test design assessments separately.

## 2026-12-16 · Separated specialized rules from maintenance records

Retained the three [specialized checks](references/review-rules.md). Design reviews now record check IDs dynamically and identify the design and review models. The experiment on review order for multiple cards covered only GPT-6.3 Astra Ultra. Its conclusions apply only to the scenarios tested. See the [experiment index](experiments/INDEX.md). The [applicability record](maintenance/compatibility.md) and [retired rules](maintenance/retired.md) support maintenance. No model-specific rule exclusions are currently active. Removed platform-specific metadata from the shared directory. Users manage platform selection policies.

## 2026-12-16 · Shorter specialist guidance and development handoff

Final designs still include the [development handoff prompt](references/design-delivery.md#development-handoff-prompt). Verify the index version before querying the graph. Removed references to discontinued design and locality guidance. Follow tool instructions and project requirements for queries and maintenance. The design skill owns the handoff prompt.

## 2026-12-15 · Direct use of the project acceptance index

The [assessment process](references/discovery.md#verify-current-behavior) now uses the DOC acceptance index paired with the current SM worktree directly. The handoff of design cards and acceptance scenarios stays the same.

## 2026-12-14 · Development handoff after design finalization

Added the [development handoff prompt](references/design-delivery.md#development-handoff-prompt) to the [required deliverables for final designs](SKILL.md#design-delivery-and-development-handoff). Include it directly with the finalized design. The user decides whether to use it.

## 2026-12-14 · Drafting design cards, independent review, and recordkeeping

### Changes

- **Drafting** · The earlier guidance defaulted to assigning cards in parallel once the handoff was clear. Several cards may simply capture the same discussion, and repeated handoffs can lose information. The lead agent now chooses to draft alone, delegate part of the work, or draft in parallel based on workload, task independence, and shared context.
- **Review** · The earlier process reviewed scenarios before writing acceptance criteria and reviewed acceptance again before finalization. Now authors complete the cards first. An independent agent who did not help draft them covers scenarios, acceptance, and applicable handoffs between cards in a single initial review. Reviewers choose the order of reasoning and reading. They need not submit a separate scenario list.
- **Grouping and handoff** · Review every card proposed for finalization. Prefer joint review for related cards. Reviewers working across groups need both sides of each interface. The lead agent hands over confirmed requirements, scope, authoritative sources, and versions under review without suggesting conclusions in advance. Consult the user before revising. Limit re-review to affected material.
- **Records** · Following the [design review records guide](references/delivery.md#design-review-records), the lead agent appends each round's conclusions to the batch's `STAGE_REPORT.md`. R007 covers behavioral scenarios, R008 the effectiveness of acceptance criteria, and R009 consistency across issues. Review rounds and individual findings have separate IDs. Cards simply reference the relevant records. Historical reports remain unchanged.

### Experimental evidence

Both rounds used `gpt-6.3-astra` with `ultra` reasoning effort. Independent reviewers worked from identical task materials in each comparison. Group A received the requirements and scope first, then submitted a scenario list before reading the cards. Group B received the brief and cards together and chose its own review process. Only the final responses were scored, with identities concealed.

| Experiment | Scenario list first | Reviewer chooses the process | Observations |
| --- | --- | --- | --- |
| [Round 1 pilot](experiments/2026-12-14-review-pilot/REPORT.md) · 4 tasks, 8 reviews | 10/10 | 8/10 | Both groups found 3/3 serious issues. Group B had one near miss. |
| [Round 2 multi-card experiment](experiments/2026-12-14-review-batches/REPORT.md) · 16 joint reviews, 12 separate reviews | 55/58 | 55/58 | This row counts joint reviews only. Both groups found 18/18 serious issues. Mean times from receiving materials to submission were 47.68 seconds and 37.26 seconds, respectively. |

The advantage of submitting a scenario list first in round 1 did not consistently recur in round 2's joint reviews. Those joint reviews involved 19 predefined problems. The 58 opportunities to find them included repeated observations. Group A required one extra tool round trip and used about 24.1% more tokens in total, including repeated cached input. Actual costs were not measured.

In the [linked-card sample](experiments/2026-12-14-review-linked/REPORT.md), both groups maintained 14/14 on the original four cards after a fifth was added. The requester and provider of equipment facts each waited for the other. Reviewers who saw both sides confirmed the conflict in all eight cases. Reviewers working separately with materials for just one side could only raise a question. These results support showing reviewers both sides of an interface. They do not establish a maximum number of cards.

### Limitations and when to retest

Only one set of materials came from a historical first draft. The rest were controlled rewrites or comparisons. The linked-card group reached the scoring ceiling. The experiment did not cover unrestricted repository exploration or complete project tasks. Neither round directly compared one review with two or tested an instruction to reason through scenarios first without submitting a list. Combining reviews was a workflow choice to reduce repeated handoffs. Track missed findings in real projects to evaluate it.

When models change, design size shifts substantially, or development and acceptance repeatedly uncover design omissions, use R007–R009 to reconstruct what the original review covered. Consult the [historical experiment reports](experiments/INDEX.md) and retest with new counterexamples.
