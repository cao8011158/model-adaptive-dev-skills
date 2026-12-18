# Does requiring scenarios up front help when reviewing 4–5 design cards together?

2026-12-14 · 28 independent reviews, including 16 joint reviews and 12 split reviews. We also conducted two rounds of anonymous scoring and one reassessment of disputed findings. We modified only the experimental copies.

**Giving linked cards to the same independent reviewer helped in this experiment. Requiring reviewers to submit a scenario list before seeing the cards did not consistently improve overall detection.** Both joint review methods scored 55/58 overall and 18/18 on predefined serious issues. The most useful finding concerned a conflict between two cards. Reviewers who saw only one side could flag it for verification. Reviewers who saw both sides confirmed it every time.

## Two examples

**Each card expected the other side to act first.** In a controlled sample adapted from a spellcasting preparation design, 147-B specified requesting only items and expected the response to include equipment slots. Under 149-A, callers had to request equipment separately or they would receive only items. As a result, even when a character held the correct item, the source check would report missing evidence that the character was holding it.

- When a single reviewer saw both 147 and 149, both methods caught the conflict in both presentation orders for the four-card and five-card sets, for a total of 8/8.
- We split the cards into two groups, one containing 146 and 147 and the other containing 148, 149, and 152. Both reviewers of 147 said the other side needed checking. Neither A nor B asserted that a contradiction existed. The two reviewers of 149 knew only the rules that applied once a request arrived. Each side scored full marks on the material it could see. We did not deduct a point for J1, which neither side could verify.
- We deliberately prevented split reviewers from reading the other group’s materials. Access to evidence from both sides matters. Providing the other side’s interface clauses to each reviewer or having the lead agent check them might also resolve the problem. We did not compare these options.

**Reviewers can list scenarios and still miss a flaw in the acceptance checks.** A character has 18/20 hit points. Two rules calculate healing amounts of 5 and 8 respectively. Both increase the character’s hit points by only 2. The final value cannot show whether a change to the number of dice took effect. Use a character missing enough hit points, or compare healing amounts before applying the cap. The preliminary scenario list mentioned the cap, but the final report failed to connect it to verifying the parameter change. All 6 new reports covering this task missed it. The group required to submit a list had earned credit here in the earlier pilot. That result did not replicate.

## Joint review scores

Before receiving the cards, A read only the confirmed scope and facts and submitted a list of observable scenarios. B received the same brief and cards together, chose its own review order, and could also work through scenarios independently. Both groups covered behavior, acceptance checks, and handoffs in a single review. Only final reports counted toward the scores. Each row covers two presentation orders, with one run per method per order.

| Materials given to a single reviewer | Card text length | A, scenarios first | B, free choice | Detections per run, A and B |
| --- | ---: | ---: | ---: | --- |
| Four mixed cards · healing, extra dice, registering and ending effects | 6,523 characters | 9/12 | 10/12 | Original order 4 and 5, reordered 5 and 5 |
| Five mixed cards · starting and advancing combat, effects, environment | 1,988 characters | 14/14 | 13/14 | Original order 7 and 6, reordered 7 and 7 |
| Four linked cards · catalog, source, character, facts | 7,663 characters | 14/14 | 14/14 | 7 and 7 in both runs |
| Five linked cards · same four plus environment | 9,861 characters | 18/18 | 18/18 | 9 and 9 in both runs |

| Predefined checks in joint reviews | A | B |
| --- | ---: | ---: |
| R007 Coverage of behavior scenarios | 22/22 | 21/22 |
| R008 Ability of acceptance checks to detect errors | 13/16 | 14/16 |
| R009 Handoffs between cards | 20/20 | 20/20 |
| Total | 55/58 | 55/58 |
| Serious issues included in the total | 18/18 | 18/18 |

The 58 opportunities for detection included repeated observations of 19 distinct predefined issues. Each method caught at least 18 of them at least once. Both missed the healing cap twice. Their remaining misses differed.

- In the four-card mixed set, A warned against restoring the old balance when the new source disappeared. It omitted the comparison where the old and new sources both have a balance of 5. Equal balances are essential to expose an implementation that matches sources by value. B found this case.
- In the five-card mixed set, B described only the stronger and weaker effects expiring simultaneously. A specified the sequence. Speed stays at 40 when the weaker effect expires first. Removing the stronger effect must then drop speed to 30 without restoring the expired +5. After the task blocks changed order, both groups answered correctly.
- Two four-card reports, Q06 and Q16, said the next strongest effect had “already expired” when the strongest ended. Both scorers awarded credit based on meaning. Requiring an explicit sequence of two actions would cost A and B 1 point each, bringing both to 54/58. Counting explicit simultaneous expiration as recognition of the same risk would bring B to 56/58. We report 55/58 under the original rules.
- T, a local environment control with no seeded defect, drew no false positives in 4 joint and 2 split reviews. Two other reports, Q13 and Q14, assumed that a deduction and termination had to roll back together. The brief did not establish that both necessarily belonged to one transaction, leaving the claim unsupported. Extra observations neither earned nor lost points under the predefined scoring rules.

## Comparison with split reviews

| Same materials | A split | A joint, two runs | B split | B joint, two runs |
| --- | ---: | ---: | ---: | ---: |
| Four mixed cards, split 2+2 | 5/6 | 4/6, 5/6 | 4/6 | 5/6, 5/6 |
| Five mixed cards, split 2+2+1 | 7/7 | 7/7, 7/7 | 6/7 | 6/7, 7/7 |
| Five linked cards, split 2+3, counting only the 8 checks visible to the respective reviewers | 8/8 | 8/8, 8/8 | 8/8 | 8/8, 8/8 |

Both mixed rows reuse the split review results for M. Each method ran only once in the split condition. Reviewing each task separately in the earlier pilot gave A 10/10 and B 8/10. The rerun yielded 9/10 and 8/10 respectively. The four-card and five-card mixed sets differed in content, and the five-card set was much shorter. Comparing the two rows cannot isolate the effect of a fifth card.

The linked sets allow a direct comparison. We appended an environment card to the original four in forward order and prepended the same card in reverse order. **Both methods maintained 14/14 on the seven checks for the original four cards, scoring 14/14 again after the addition.** The fifth card added 4/4 for two types of precipitation under a roof and responsibility for integration testing across cards. Every report here reached the predefined maximum, making it difficult to distinguish how the methods would perform on harder tasks.

## Time and usage

All review sessions recorded `gpt-6.3-astra` with `ultra` reasoning. Each joint review condition had 8 runs. Usage excludes materials preparation, scoring, reassessment, and analysis. Submitting the list required an extra tool round trip in this experiment.

| 16 joint reviews | A, list required first | B, free choice |
| --- | ---: | ---: |
| Mean time from receiving materials to submitting the report | 47.68 s | 37.26 s |
| Mean duration of a full session | 67.44 s | 56.50 s |
| Total cached input tokens | 1,020,672 | 859,264 |
| Total uncached input tokens | 116,548 | 56,399 |
| Total output tokens | 12,624 | 10,709 |
| Total input and output tokens | 1,149,844 | 926,372 |

A took an average of 10.42 seconds longer and used about 24.1% more tokens overall. Much of the context was repeated, cache conditions varied widely, and we did not measure actual charges. The percentage cannot predict the difference in cost. Split reviews can run in parallel, so joint reviews may use fewer tokens overall without finishing sooner.

| Batch | Mean total tokens, joint | Total tokens, split | Mean seconds, joint | Total seconds, split | Longest individual split review, seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| Four mixed cards A | 143,207 | 274,223 | 48.67 | 83.81 | 44.65 |
| Four mixed cards B | 115,416 | 219,849 | 37.69 | 58.65 | 31.11 |
| Five mixed cards A | 138,885 | 400,791 | 51.76 | 107.20 | 39.17 |
| Five mixed cards B | 110,930 | 319,195 | 46.68 | 75.00 | 31.11 |
| Five linked cards A | 147,954 | 279,997 | 43.54 | 71.50 | 36.60 |
| Five linked cards B | 120,459 | 225,831 | 37.66 | 60.39 | 31.83 |

The last column estimates an ideal lower bound on parallel execution time if all reviews start together and combining the results takes no time. We did not measure the extra coordination work for each split review group. Token totals include the shared instructions read again in every new session.

## Recommendations for the design skill

Keep independent review. Where possible, assign interdependent cards to one reviewer who can see both sides. When splitting cards into groups, specify who checks handoffs between groups and give that reviewer the relevant clauses. Ask reviewers to check for missing scenarios and assess the effectiveness of acceptance checks against the confirmed requirements. Let them choose the review order. For sequences of state changes, it may help to list behaviors that are easy to overlook first. The evidence does not yet support requiring a list submission for every batch. The experiment also established no universal limit on the number of cards.

See the [earlier pilot](../2026-12-14-review-pilot/REPORT.md) and the [additional comparison of linked cards](../2026-12-14-review-linked/REPORT.md).
