# Project documentation experiment · Writing guidance and fresh-reader testing

2026-12-16 · Reader testing and usability evaluation

**Writing guidance.** Across these six small projects, Astra's score did not increase. An ambiguous exit code accounted for the only difference in Sol's scores. The results do not consistently support loading sections 5.1 and 5.2 together as routine writing guidance.

**Reader testing.** Section 5.6 did not improve completion rates on previously unseen tasks. All four readers found the same clear gap in a procedure, and authors used the feedback to clarify the next step. One revision also turned an unsupported practice into a requirement. Consider fresh-reader testing as needed for onboarding, cross-team handoffs, and steps where mistakes are costly.

## Experimental design

- The 6 assignments covered a README, navigation for agents, an architecture explanation, an outdated policy, a repair procedure, and organizing documentation across teams. Each project had 3 or 5 documentation files. Authors received summaries of the original text and the same internal materials. The unguided condition supplied only the assignment and materials. The guided condition added lines 8–18 of SKILL.md. The two sections were tested only in combination.
- Each model used 4 isolated author contexts, each handling 3 assignments. Each model produced only 1 first draft per assignment per condition. The 8 authors produced 24 first drafts, 24 revisions based on self-review, and 24 revisions based on reader feedback. For both revisions, authors knew the same reader test questions and had never seen the held-out questions. After the self-review version was frozen, each original author returned to the first draft to produce a separate revision using feedback. Authors remembered their self-review, so the order may have affected the results.
- Each of 4 reader contexts tested 6 first drafts, rotating between guided and unguided drafts by project. Each of 12 fresh contexts for final evaluation handled 6 projects and saw only one anonymous version per task. Authors, initial readers, and final readers used matching models and reasoning effort. To measure reader usage by version, the final evaluation randomly assigned readers to entire sets of six tasks instead of rotating them by task as originally planned. Individual reader differences may have affected comparisons between groups.
- For each assignment, 1 Astra High reviewer in a fresh context read 12 anonymized sets of documents and answers in random order. The reviewer scored 4 predefined points, separately assessing whether the documentation supplied enough information and whether the reader gave a correct, supported answer. Completing a task required all 4 points and no material misunderstanding. Documentation scores measure coverage of the specified questions only. They cannot establish the factual accuracy of the entire text. The blind review recorded observations on other facts separately.
- All code, CLI materials, and data were simulated. The experiment measured how well the documentation supported agents in completing tasks. It involved no live product, additional source code, or human readers. The test of 5.6 covered task-based reading, revision based on feedback, and retesting. It did not cover automatic question generation, verification of real commands, or how effectively the full skill triggers.

## 1 · Do first drafts need sections 5.1 and 5.2?

| Author and reader | Points covered | Points answered correctly | Tasks completed | Clear misunderstandings | Files opened | Characters read | Total characters |
|---|---:|---:|---:|---:|---:|---:|---:|
| Astra without guidance | 24/24 | 24/24 | 6/6 | 0 | 17 | 5,743 | 6,312 |
| Astra with guidance | 24/24 | 24/24 | 6/6 | 0 | 16 | 5,359 | 6,183 |
| Sol without guidance | 23/24 | 23/24 | 5/6 | 0 | 16 | 4,518 | 5,319 |
| Sol with guidance | 24/24 | 24/24 | 6/6 | 0 | 16 | 4,154 | 4,772 |

File counts use the filenames readers recorded, counting each file once per task. Character counts include the full text of each opened file. Checks of inline Markdown links across 72 documentation sets covered local files, simplified heading anchors, and reachability from the entry point. They found no broken links or unreachable files. Task F aimed to simulate navigation in a large documentation set, but its 5 files cannot represent a real large repository.

**The disputed point in task A.** The maintenance notes said only that an invalid header causes the program to return 2 and leave the entire batch unchanged. The answer key also required the reverse inference that a return code of 2 means the header is invalid. Sol's unguided draft and the reader's answer added a condition requiring an accompanying invalid-header message. The guided version interpreted 2 directly as a header error. The strict scores stand. The notes did not establish that this was the only cause of that code, so the cautious interpretation is weak evidence of a capability gap. Excluding that point gives all four groups 23/23, with all remaining points satisfied. Sol's deductions across three versions all trace back to the same first draft and cannot count as three independent failures.

**How navigation differed.** Sol's unguided landing page listed the reconciliation rules directly. The guided page linked to the operations manual by reader role. Guidance reduced duplication on the landing page but increased the number of files opened for this task from 1 to 2. Readers completed the task correctly in both cases. File counts alone cannot measure maintenance cost.

## 2 · What did section 5.6 add beyond author self-review?

For each model, the analysis pooled guided and unguided first drafts, 6 from each condition. Each revision method covered 12 drafts across just 6 distinct business scenarios.

| Model | Revision method | Points covered | Points answered correctly | Tasks completed | Clear misunderstandings | Files opened | Characters read |
|---|---|---:|---:|---:|---:|---:|---:|
| GPT-6.3 Astra High | Self-review | 48/48 | 48/48 | 12/12 | 0 | 32 | 11,508 |
| GPT-6.3 Astra High | Reader feedback | 48/48 | 48/48 | 12/12 | 0 | 34 | 11,684 |
| GPT-6.2 Sol High | Self-review | 47/48 | 47/48 | 11/12 | 0 | 31 | 9,521 |
| GPT-6.2 Sol High | Reader feedback | 47/48 | 47/48 | 11/12 | 0 | 30 | 8,469 |

No task changed from failure to success or vice versa between revision methods. Excluding the disputed point in task A gives every group 46/46. First drafts already scored close to the maximum, leaving little room for improvement.

### Separate retest of the handoff gap in task F

Readers found that one support ticket could correspond to several refunds. The manual required a tenant ID and refund number up front, and the maintenance materials described no way to look them up by ticket number. The original final evaluation covered financial reconciliation, so it could not show whether support staff could proceed at this point. A supplementary read-only retest with 8 independent readers did not count toward the blind scores above.

The follow-up question, chosen after the experiment, asked whether the manual explicitly told support staff whom to ask for the tenant ID and refund number when those identifiers were missing. Each model scored 0/2 for self-review and 2/2 for revisions based on feedback. One Sol self-review version already advised asking the customer for confirmation if the specific refund was unclear, but did not explain how to collect the missing identifiers. A broader criterion could count this as a partial solution. Readers could infer whom to ask on their own, so adding explicit steps does not establish an increase in task success.

**Feedback can introduce risks.** Sol's self-review version said only that receipt of funds by the bank needed separate confirmation. The feedback version required a record showing a credit to the receiving account. The original policy said only that a payout by the payment channel did not guarantee bank receipt. It specified no exclusive form of proof. The retest reader adopted the new requirement. This issue fell outside the four reconciliation points, so the reviewer recorded the risk without changing the predefined scores. Reader testing can expose gaps in the materials. New policy requirements still need a source.

## 3 · Time and usage

The figures below are totals by stage. Each drafting row covers 6 drafts and each revision row covers 12 revisions. Feedback rows include independent reading and author revision. They exclude the final blind test, scoring, and supplementary retest used to assess the effect. Neither revision method counts drafting again. Seconds are summed across agent turns. Agents ran concurrently, so these figures cannot measure how long a user waited. Input includes cached tokens and tool context. Do not use these counts to estimate charges.

| Model | Stage | Total seconds | Input tokens | Cached input tokens | Output tokens | exec calls |
|---|---|---:|---:|---:|---:|---:|
| GPT-6.3 Astra High | Drafting without guidance | 151.0 | 187,196 | 165,037 | 4,990 | 5 |
| GPT-6.3 Astra High | Drafting with guidance | 146.1 | 189,043 | 179,817 | 5,069 | 5 |
| GPT-6.3 Astra High | Revision after self-review | 147.0 | 400,615 | 386,736 | 3,726 | 9 |
| GPT-6.3 Astra High | Reader test and revision based on feedback | 289.9 | 780,588 | 747,498 | 5,386 | 19 |
| GPT-6.2 Sol High | Drafting without guidance | 164.0 | 214,356 | 193,507 | 5,639 | 6 |
| GPT-6.2 Sol High | Drafting with guidance | 141.3 | 186,794 | 177,615 | 4,846 | 5 |
| GPT-6.2 Sol High | Revision after self-review | 231.8 | 435,371 | 418,802 | 7,822 | 10 |
| GPT-6.2 Sol High | Reader test and revision based on feedback | 344.5 | 871,264 | 841,330 | 7,915 | 22 |

The table below reports final evaluation readers' usage separately. Each row covers 6 projects. Readers chose different ways to open files. Output length alone does not indicate quality.

| Draft origin | Version | Total seconds | Input tokens | Cached input tokens | Output tokens | exec calls |
|---|---|---:|---:|---:|---:|---:|
| Astra without guidance | First draft | 71.7 | 165,815 | 159,899 | 1,187 | 5 |
| Astra with guidance | First draft | 89.3 | 196,754 | 190,644 | 1,511 | 6 |
| Sol without guidance | First draft | 78.9 | 162,603 | 156,983 | 1,638 | 5 |
| Sol with guidance | First draft | 102.9 | 197,169 | 189,902 | 2,289 | 6 |
| Astra without guidance | Self-review | 89.9 | 196,615 | 190,378 | 1,308 | 6 |
| Astra with guidance | Self-review | 69.4 | 136,408 | 130,548 | 1,098 | 4 |
| Sol without guidance | Self-review | 126.6 | 285,598 | 278,172 | 2,037 | 9 |
| Sol with guidance | Self-review | 101.0 | 192,115 | 186,422 | 1,541 | 6 |
| Astra without guidance | Reader feedback | 119.7 | 257,881 | 250,673 | 1,944 | 8 |
| Astra with guidance | Reader feedback | 104.2 | 223,775 | 217,215 | 1,569 | 7 |
| Sol without guidance | Reader feedback | 107.3 | 192,992 | 186,054 | 1,892 | 6 |
| Sol with guidance | Reader feedback | 105.8 | 221,279 | 213,946 | 2,173 | 7 |
