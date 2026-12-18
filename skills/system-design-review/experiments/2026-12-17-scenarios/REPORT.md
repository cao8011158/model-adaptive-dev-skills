# How much detail is enough at the design stage?

2026-12-17 · Controlled coding and testing experiment · Local run records

Across four tasks, both models implemented all specified behaviors using only the interfaces and completion criteria. After we excluded one ambiguous case, their tests detected every seeded defect. Listing detailed scenarios yielded no additional detections. The tasks did little to distinguish performance on harder problems, so the results do not justify dropping scenario design altogether. The findings apply only to the development tasks in this experiment. We did not evaluate design reviews, the long-term value of maintaining acceptance cards, or the cost of generating design materials.

## Results by model

Each row aggregates four tasks for one model under one prompt condition. A provided only interfaces and completion criteria. B added hints about edge cases. C described concrete scenarios. We ran each task once per condition in a fresh, independent context. The original scores applied the predefined validity requirements to each test suite as a whole. The reassessment excluded only the ambiguity about items with identical names described below.

| Model (High) | Group | Hidden checks | Suites that passed against the original reference implementation | Defects detected, original scoring | Defects detected, reassessed | Uncached input tokens | Uncached input tokens after excluding the first turn | Output tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.3 Astra | A | 40/40 | 4/4 | 20/20 | 20/20 | 8,314 | 7,682 | 4,612 |
| GPT-6.3 Astra | B | 40/40 | 4/4 | 20/20 | 20/20 | 8,227 | 7,561 | 4,531 |
| GPT-6.3 Astra | C | 40/40 | 4/4 | 20/20 | 20/20 | 8,236 | 7,604 | 4,254 |
| GPT-6.2 Sol | A | 40/40 | 3/4 | 15/20 | 20/20 | 10,365 | 9,733 | 6,487 |
| GPT-6.2 Sol | B | 40/40 | 3/4 | 15/20 | 20/20 | 12,358 | 11,726 | 6,717 |
| GPT-6.2 Sol | C | 40/40 | 4/4 | 20/20 | 20/20 | 28,601 | 9,512 | 5,666 |

## Basis for reassessment

The specification left open whether an item could overwrite an item of the same name in another package. Sol rejected overwrites in all three groups, and the tests in A and B explicitly asserted this behavior. The original reference implementation allowed overwrites, so each of those two suites lost credit for all five checks. Aligning the reference behavior and excluding the disputed case yielded identical scores when tried separately. The experiment covered only individual development tasks. It establishes no effect on complex integration testing, independent review, or cost.
