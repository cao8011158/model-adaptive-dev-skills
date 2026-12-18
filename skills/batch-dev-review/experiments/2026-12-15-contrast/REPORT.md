# Does “Choose comparison cases that can produce different outcomes” consistently improve test quality?

2026-12-15 · Both models used High reasoning effort. Each model made 2 attempts per group on each of 4 synthetic development tasks, for 32 independent development runs. All work took place in isolated directories.

**We saw no consistent improvement.** Of 16 pairs, 15 tied. Only Astra’s first round of product search caught 1 additional fault with the prompt. Both groups caught it in the second round. Sol’s gain on the previous inventory task did not recur on these four tasks. We recommend leaving T3 out of the standard guidance in the general testing skill for now. Scores were close to perfect, so we cannot tell whether more complex tasks would benefit.

## Results by model

A received only requirements and delivery instructions. T3 received one additional sentence, “Choose comparison cases that can produce different outcomes.” Each row covers 8 independent development runs. Implementation acceptance counts submissions that passed all predefined behavioral checks. Detections count distinct single faults caught by the new tests. With 12 faults per task, four tasks over two rounds gave 96 opportunities. Time, tool rounds and tokens are means per run.

| Model | Prompt | Implementation acceptance | Round one /48 | Round two /48 | Detections | Seconds | exec rounds | Output tokens | Additional detections |
|---|---|---|---|---|---|---|---|---|---|
| GPT-6.3 Astra | A | 8/8 | 47 | 48 | 95/96 | 48.91 | 3.88 | 1341.6 | 252/254 |
| GPT-6.3 Astra | T3 | 8/8 | 48 | 48 | 96/96 | 57.15 | 3.75 | 1389.5 | 252/254 |
| GPT-6.2 Sol | A | 8/8 | 48 | 48 | 96/96 | 68.47 | 3.62 | 2144.6 | 252/254 |
| GPT-6.2 Sol | T3 | 8/8 | 48 | 48 | 96/96 | 66.08 | 4.38 | 2166.0 | 252/254 |

## Round-by-round comparisons for each task

Detection counts in each comparison run from no guidance → T3. The predefined maximum was 12 per run. After the main scoring, we used a common script to generate additional cases. We report them separately and exclude them from the original scores.

| Model | Task | Main one | Main two | Additional maximum per round | Additional one | Additional two |
|---|---|---|---|---|---|---|
| GPT-6.3 Astra | Order billing | 12 → 12 | 12 → 12 | 43 | 42 → 43 | 42 → 41 |
| GPT-6.3 Astra | Document permissions | 12 → 12 | 12 → 12 | 25 | 25 → 25 | 25 → 25 |
| GPT-6.3 Astra | Message rate limiting | 12 → 12 | 12 → 12 | 33 | 33 → 33 | 33 → 33 |
| GPT-6.3 Astra | Product search | 11 → 12 | 12 → 12 | 26 | 26 → 26 | 26 → 26 |
| GPT-6.2 Sol | Order billing | 12 → 12 | 12 → 12 | 43 | 42 → 43 | 43 → 43 |
| GPT-6.2 Sol | Document permissions | 12 → 12 | 12 → 12 | 25 | 25 → 25 | 25 → 25 |
| GPT-6.2 Sol | Message rate limiting | 12 → 12 | 12 → 12 | 33 | 32 → 32 | 33 → 32 |
| GPT-6.2 Sol | Product search | 12 → 12 | 12 → 12 | 26 | 26 → 26 | 26 → 26 |

**A missed fault.** Product search had to preserve the original order of products. In the first round, the group without a prompt checked order preservation with a list already sorted by ascending ID. The faulty implementation quietly sorted by ID, leaving the result apparently unchanged. The first-round T3 group and the second-round group without a prompt both used unsorted lists and caught the fault.

**Additional checks.** With the original scores so close to perfect, we subsequently changed comparison operators, Boolean conditions, integer constants and arithmetic expressions. We discarded versions that were equivalent on existing acceptance inputs, duplicated another version, behaved like a predefined fault or raised unexpected exceptions. We reused the same tests on 127 additional versions with distinct behavior. Both groups scored 252/254 for each model. This exploratory check cannot establish how results on relatively easy tasks would translate to real projects.

## Previous inventory reservation results by model

Each row represents just one run, excluded from the new tasks. In the earlier experiment, both T1 test suites found a SQLite exception handling defect in the original reference implementation. Predefined detection counts alone do not capture such additional findings. This round retested only T3.

| Guidance | Model | Implementation acceptance | Defects detected | Seconds | Output tokens |
|---|---|---|---|---|---|
| A | GPT-6.3 Astra | 20/20 | 15/16 | 77.3 | 2519 |
| A | GPT-6.2 Sol | 20/20 | 12/16 | 112.7 | 4180 |
| T1 | GPT-6.3 Astra | 20/20 | 15/16 | 92.5 | 3051 |
| T1 | GPT-6.2 Sol | 20/20 | 13/16 | 114.1 | 4251 |
| T2 | GPT-6.3 Astra | 20/20 | 14/16 | 93.8 | 2933 |
| T2 | GPT-6.2 Sol | 20/20 | 15/16 | 143.8 | 5555 |
| T3 | GPT-6.3 Astra | 20/20 | 15/16 | 78.5 | 2480 |
| T3 | GPT-6.2 Sol | 20/20 | 15/16 | 123.8 | 4884 |
| ALL | GPT-6.3 Astra | 20/20 | 15/16 | 130.4 | 3177 |
| ALL | GPT-6.2 Sol | 20/20 | 15/16 | 172.3 | 5440 |

See also the [inventory task report](../2026-12-15-practice/REPORT.md).
