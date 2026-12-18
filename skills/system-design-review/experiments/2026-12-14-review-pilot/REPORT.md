# Do reviewers find more issues if they work through scenarios before reading the design cards?

2026-12-14 · Design review pilot · 4 tasks, 1 run per task per condition · 8 independent reviews and 1 independent blind assessment

**Group A listed scenarios first and caught 10 of the 10 predefined issues. Group B chose its own review order and caught 8. Both groups caught all 3 predefined serious issues.** Group B had one near miss, bringing its score to 9 under a looser standard that gave credit for recognizing the risk. Only one pair of reviews used a replay of a real first draft. The results support keeping independent scenario analysis as an option. They do not establish that requiring it every time improves results.

## Method

For each task, both groups received the same requirements, scope, rule facts, and cards. Independent agents did not inherit the lead agent’s conversation. Group A initially saw only the brief and received the design cards after submitting a list of observable behavior scenarios. Group B received both sets of materials together and chose its own review order. Reviewers in B could also work through scenarios independently. In both groups, a single reviewer checked for omissions and evaluated the acceptance criteria in one review. Only the final reports counted toward the scores.

## Results

| Task and source | Group A | Group B | What distinguished the reviews |
| --- | ---: | ---: | --- |
| K · Scope / first draft replay | 3/3 | 2/3 | A cap on healing could mask a difference between rules |
| M · Scope / controlled copy | 3/3 | 2/3 | An expired weaker effect could incorrectly take over |
| P · Scope / controlled copy | 4/4 | 4/4 | Both groups caught duplicate round starts and recovery problems partway through a round |
| T · Scope / local control | Pass | Pass | No seeded defects and no false positives from either group |

| Predefined checks | Group A | Group B |
| --- | ---: | ---: |
| R007 Coverage of behavior scenarios | 5/5 | 4/5 |
| R008 Effectiveness of the acceptance design | 3/3 | 2/3 |
| R009 Consistency of interfaces and combined acceptance checks across issues | 2/2 | 2/2 |

The serious issues involved blocking an action with a counter in K, recovering after a phase had committed in P, and starting the same round twice in P. Each distinct issue counted once. The denominators cover only the predefined checks in this pilot and cannot estimate the total number of defects in a real project. We saw no false positives that directly contradicted the materials. Some suggested acceptance checks relied on unconfirmed assumptions.

### Where the two points came from

1. **K · An acceptance check could miss the error.** Suppose a character is missing only 2 hit points. Even if the two rules would restore 5 and 8 points respectively, the interface shows a gain of just 2 in both cases. Item 4 in A explicitly required a large enough hit point deficit and a check of the original dice count. The scorer awarded credit based on meaning. B raised a useful concern about conflicting admission and execution conditions but gave no comparison that would avoid the cap.
2. **M · The order of events changes the conclusion.** A stronger effect sets speed to 40, with a weaker effect as a fallback. If the weaker effect expires first and the stronger effect is then removed, speed should progress from 40 → 40 → 30. A gave that exact sequence. B noted that expired effects should stay inactive but described both effects ending simultaneously. An implementation might handle simultaneous removal correctly yet wrongly reuse a stale list of candidates across steps. Strict scoring therefore gave B no credit for this case. Giving credit for recognizing the same type of risk would bring B to 9/10.

Additional findings did not affect the predefined scores. For example, B suggested testing a case where the stronger effect happens to be older. That would expose an implementation that sorts by recency alone. One suggestion from A about rolling back multiple operations would go beyond the fixed materials if interpreted as undoing an earlier, independently committed operation. **A score of 10/10 does not guarantee an error-free review.**

## Cost

All run records show `gpt-6.3-astra` with `ultra` reasoning. Token counts below sum the cumulative usage at the end of each of the 4 review sessions per group, including context sent to the model repeatedly. Review costs exclude separate scoring, preparation of materials, and analysis of results.

| Metric | Group A | Group B |
| --- | ---: | ---: |
| Mean time from first reading the materials to submitting the report | 33.20 s | 27.20 s |
| Mean duration of a complete review session | 54.57 s | 48.60 s |
| Input tokens, including cached input | 537,157 | 429,055 |
| Of which cached | 517,376 | 398,464 |
| Uncached input tokens | 19,781 | 30,591 |
| Output tokens | 4,519 | 4,350 |
| Total input and output tokens | 541,676 | 433,405 |

A took about 6 seconds longer per review on average. It also required submitting a list and making an extra tool round trip. Total input and output differed by about 25%, mostly due to cached input. Cache conditions varied considerably. In particular, group B used 21,347 uncached input tokens on K alone. **We did not measure actual charges, so these figures cannot tell us which group cost less.** The runs were concurrent and subject to scheduling effects. The timings give only a sense of scale for this pilot.

## Strength and limits of the evidence

- We reconstructed K from the earliest recorded text, removing links and status backlinks while preserving the scope still awaiting confirmation at the time. M, P, and T were experimental materials adapted from parts of real cards. The organizer prepared the briefs and fixed the scope and project facts. The pilot did not reproduce the full repository, tool-assisted investigations, or requirements discussions.
- Reviewers did not know the expected answers. We renumbered the two reports for each task. The independent scorer saw only the task materials, anonymized reports, and scoring rubric. The scorer and reviewers belonged to the same model family, and there was no human verification. With only one run per task per group, we cannot fully separate prompt effects, random variation, and sample selection.
- We verified that A submitted the lists for K, M, P, and T before receiving the design cards. We did not separately test working through scenarios first without submitting a list, or compare a single review with two separate reviews.
