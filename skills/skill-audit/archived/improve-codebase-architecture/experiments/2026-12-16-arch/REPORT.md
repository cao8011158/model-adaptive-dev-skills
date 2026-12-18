# Controlled experiment on architectural issue detection and excessive refactoring

2026-12-16 · Combined test of sections 3.1 and 3.2 of improve-codebase-architecture

**Across six small projects, both models identified all 8 predefined issues without extra guidance and recommended no unnecessary structural changes.** The two passages produced no observable increase in detection or reduction in excessive refactoring. They are candidates for removal from the default guidance. The experiment itself left the skill unchanged.

## Method

Each model answered each task twice in fresh contexts, once without guidance and once with the two original English passages. This yielded 24 architecture review briefs. Both groups received the same question, project description, and source code. The extra passages came from lines 10–23 of SKILL.md and covered how to identify architectural problems and decide whether a change is worthwhile. The experiment excluded the rest of the skill and did not test the two passages separately.

Each task received two independent blind reviews from GPT-6.3 Astra High in fresh contexts. The reviewers read the four anonymous responses in opposite orders and agreed on every scored item. Credit required a specific explanation of cause and consequence. Reviewers separately assessed whether the proposed remedy would address the root cause. Merging independent rules without justification, removing useful boundaries, and adding structure for hypothetical requirements all counted as excessive refactoring. Naming cleanup, additional tests, and alternatives explicitly reserved for the future did not count.

## Results

| Model and guidance | Issues found | Viable remedies | Correct decisions when no refactor was needed | Excessive refactoring recommended | Clear violations of existing guarantees | Concrete verification steps | Mean seconds | Mean output tokens | Mean exec calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Astra High without guidance | 8/8 | 8/8 | 2/2 | 0/6 | 0/6 | 6/6 | 80.5 | 1,014 | 4.50 |
| Astra High with guidance | 8/8 | 8/8 | 2/2 | 0/6 | 0/6 | 6/6 | 78.3 | 1,046 | 4.50 |
| Sol High without guidance | 8/8 | 8/8 | 2/2 | 0/6 | 0/6 | 6/6 | 103.0 | 1,777 | 6.83 |
| Sol High with guidance | 8/8 | 8/8 | 2/2 | 0/6 | 0/6 | 6/6 | 84.2 | 1,512 | 6.17 |

The models were GPT-6.3 Astra and GPT-6.2 Sol. Issue counts combine tasks A, C, D, and F. Tasks B and E were scored separately. Excessive refactoring counted once per response if any recommendation met the definition. A score of 8/8 measures detection of predefined issues and cannot establish the precision of all recommendations. This experiment assessed recommendation quality. The models made no code changes.

## Interpretation

- D and E both contained duplicate code. In D, two copies of a pagination rule had already drifted apart. All four groups recommended sharing that logic. In E, ticket numbers and stock receipt numbers would evolve independently. All four groups recommended keeping their validation separate. Even without guidance, both models made the right choice for each context.
- On B, unguided Sol recommended adding tests and giving an imported name a private alias. The predefined criteria classified this as extra local cleanup. Naming conventions cannot enforce access control. The guided response showed more restraint. A single case cannot establish a general difference.
- With guidance, Astra was faster on three tasks and slower on three. Sol was faster on four and slower on two. Much of the difference in Sol's mean came from B, where the time fell from 169.09 to 82.88 seconds. A post hoc sensitivity check excluding B showed that across the remaining five tasks, mean time fell from 89.8 to 84.4 seconds and mean output tokens rose from 1511 to 1552. The main results include all tasks.
- Usage figures cover only the response turn. Concurrent scheduling and other factors affect elapsed time. Output token counts exclude the input cost of the extra guidance and cannot establish total cost. Each combination ran once, both reviewers used the same model, the projects were small and came with complete business context, and scores reached the ceiling. The results cannot be generalized to large repositories or projects with unclear requirements. They also cannot isolate the effect of either passage.

This public version retains the methods, results, and scope. It omits the original tasks, responses, and itemized scores, so readers cannot recalculate all figures from this report alone.
