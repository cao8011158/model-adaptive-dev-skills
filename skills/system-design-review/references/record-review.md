# Recording reviews

With permission to record the review, the lead agent runs the writer from this skill's directory. Use the same `STAGE_REPORT.md` throughout the batch. Its parent directory must exist. Python 3.9 or later is required, with no third-party dependencies.

```sh
python scripts/record_review.py "/path/to/batch/STAGE_REPORT.md" --input review.json
```

Pass one UTF-8 JSON object per invocation. Omit `--input` to read from stdin. Use `--dry-run` to preview the entry. An append succeeds only with exit code zero and an `OK` message. Check the report before retrying. Never edit the machine records by hand. If writing fails, explain why and provide the result in the conversation. Ordinary progress notes, repair history, decisions, and extended evidence can go outside the structured entries.

Use the event date in YYYY-MM-DD format. Include the lead agent's `intervention` decision on every object. If true, supply a nonempty `reason`. Text fields must be nonempty single lines and may link to evidence. Keep field names and fixed values in English. Write free text in the project's or user's preferred language. The examples below run in sequence. Select unused IDs when combining phases in one batch.

## First report of a finding

Record corrections made during drafting, development, self-testing, and integration before review as ordinary progress. When a review or re-review first identifies a finding, include it in the discovering group's `groups[].findings`, even if confirmation is pending. Use top-level `findings` only for defects discovered after the affected scope passed independent review. Register each finding once per batch and reuse its F ID.

Use `rules` to classify a finding. Link any relevant existing R IDs across phases, regardless of which rules were active or checked this round. Use `[]` if none apply. The writer checks ID format and uniqueness. The person recording the finding verifies its classification. Set `status` to `pending`, `confirmed`, or `false_positive`. Optional `severity` accepts the project's single-line label. Set `"missed":true` only when evidence shows a confirmed defect was already present in the reviewed version and within the original scope.

## New review

Use the design writer for DR and the development writer for CR. Submit the whole round in one object. Group by scope, actual author model, reviewer, and outcome. Omit `previous` for an initial review. A new group finding inherits its author model and the round's version.

```json
{"review_id":"DR-001","date":"2026-12-18","review_type":"initial",
 "version":"A@1","intervention":false,
 "groups":[{"scope":"Import A","author":"GPT-6.3 Astra","author_effort":"high",
 "reviewer":"reader-1","reviewer_model":"GPT-6.2 Sol","reviewer_effort":"high",
 "outcome":"changes_required","checked_rules":["R008"],
 "findings":[{"id":"F001","status":"pending","rules":["R008"],
 "description":"The design does not specify whether existing data survives an import failure",
 "evidence":"Section 2 of card A omits the state after failure"}]}]}
```

- For `version`, give the card ID and revision for design, or the repository and full commit hash for code. For uncommitted changes, identify the base and where to find the diff. `author` is the model that designed, implemented, or fixed this scope. `reviewer` identifies the reviewer. For a human reviewer use `human` for `reviewer_model` and `none` for `reviewer_effort`. Both effort fields accept `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `ultra`, or `unknown`. Effort does not control which rules apply.
- `checked_rules` is required. List only R IDs actually checked by this group. Omit checks skipped, inapplicable, unsupported by evidence, or carried forward. Use `[]` when no rule was checked, including when the active table is explicitly empty. Independent review still applies. The writer validates against the [current configuration](../maintenance/compatibility.md#current-configuration). Restore a missing or damaged table before recording a round.
- Set `outcome` to `passed`, `changes_required`, or `pending`. Explain the decision in `note` or linked evidence. If evidence needed for delivery is missing, keep the outcome pending and identify the gap.

## Updating a finding

Use the F ID to correct its status or missed flag. Keep the original entry. An optional `review_id` checks the original round of a group finding. Supply `missed` explicitly when correcting that flag.

```json
{"date":"2026-12-18","intervention":false,
 "updates":[{"id":"F001","status":"confirmed",
 "evidence":"Confirmed on A@1. Section 2 of card A omits the state after failure"}]}
```

## Rechecking fixes

Give a re-review a new round ID and reference the previous round in the same phase. Recheck the existing F ID with `resolved`, `unresolved`, `recurred`, or `pending`. Rechecking does not change its confirmation status. An initial review may also recheck a previously registered standalone finding. Assign new F IDs to newly discovered problems in the group that found them.

```json
{"review_id":"DR-002","date":"2026-12-18","review_type":"re-review","previous":"DR-001",
 "version":"A@2","intervention":false,
 "groups":[{"scope":"Import A","author":"GPT-6.3 Astra","author_effort":"high",
 "reviewer":"reader-2","reviewer_model":"GPT-6.2 Sol","reviewer_effort":"high",
 "outcome":"passed","checked_rules":["R008"],
 "rechecks":[{"id":"F001","result":"resolved",
 "evidence":"A@2 defines the required state after a failed import"}]}]}
```

Design rechecks may omit `failures`.

## Reporting defects found after approval

Use the original author model and affected version. Use `unknown` if the model cannot be verified. Identify the reviewed scope and evidence. F002 below surfaced after the re-review passed. This does not count as a hit for that re-review or require opening another round.

```json
{"date":"2026-12-18","intervention":false,"author":"GPT-6.3 Astra",
 "version":"A@2",
 "findings":[{"id":"F002","status":"confirmed","rules":["R008"],
 "description":"Missing acceptance criteria for partial batch import failures",
 "evidence":"The omission was present in section 3 of card A when DR-002 passed","missed":true}]}
```

The writer appends readable Markdown and a single-line `review:v2` JSON comment. It can continue older `review:v1` and `review:v2` reports, including records with legacy localized values. Existing round and finding IDs remain valid. Historical rounds are evaluated under the rules in effect at the time. Free text cannot serve as a structured prior round or finding. Check previously allocated IDs and leave unavailable facts unknown.
