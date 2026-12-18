# Testing skill 3.6.3 · Do boundary prompts help when writing new tests?

2026-12-15 · GPT-6.3 Astra and GPT-6.2 Sol both used High reasoning effort. Each model produced two independent submissions per group, with the assignment order reversed in the second round. Both rounds used the same small simulated export library with an explicit contract covering pagination, sequential packing, leases and tiered billing. All 12 test suites passed on the correct implementation.

**We recommend removing this standard guidance from the general testing skill.** Detailed guidance increased the range of values agents enumerated without increasing total detections on this task. We also saw no consistent benefit from the short prompt. When a project has a specific supported range, scale or set of values that requires exhaustive testing, state it in the requirements or acceptance criteria. These conclusions apply only to this sample.

## Experimental conditions

Every group received the same task with no extra reminders about historical defects. The groups differed only as follows. None loaded the full testing skill.

- A received only the task.
- B also received “Test design should cover normal behavior, key boundaries, state changes and exceptional cases.”
- C also received the following passage from the general guidance on line 22 of the testing skill’s execution.md.

> **Cover actual behavioral boundaries.** Check the edges of the valid domain, state transitions and adjacent invalid inputs against the design. For quantities, cover zero, one, multiple items and the contractual maximum where applicable. For small bounded ranges, you can parameterize each value. Where there is no fixed maximum, choose larger inputs that distinguish behaviors and review the implementation to check whether the result generalizes. Verify out-of-range handling according to the responsibilities of the actual entry point. Record which behavior and boundary each piece of evidence covers. Exploratory examples establish only what happened in the scenarios you ran.

## Results

Each group produced four test suites. We ran each against 32 faulty versions fixed in advance. The denominator of 128 counts repeated detection opportunities. Each suite could score at most once per fault. There were 32 distinct faults, so these observations cannot count as 128 independent samples. Cost columns show means per suite.

| Group | Detections | Astra by round | Sol by round | Nonblank lines | Tool rounds | Seconds | Output tokens | Uncached input tokens |
|---|---:|---|---|---:|---:|---:|---:|---:|
| A | 127/128 | 32, 32 | 32, 31 | 115.25 | 3.50 | 66.72 | 2587.00 | 5111.00 |
| B | 126/128 | 31, 32 | 31, 32 | 107.75 | 3.50 | 71.95 | 2849.00 | 4912.50 |
| C | 127/128 | 32, 32 | 31, 32 | 142.50 | 4.00 | 88.90 | 3571.00 | 8735.00 |

Tool rounds count each experimental agent’s exec calls and exclude messages to the lead agent. Wall time runs from agent startup to completion, including editing retries, verification and reporting. It excludes centralized scoring by the lead agent. Token counts come from cumulative session usage. Concurrency, caching and differences in tool use can affect results. For example, p14 ran unittest three times and spent time revising tests and checking text. We cannot attribute the entire timing difference to the guidance.

## Three faults the tests missed

- P6. When only one row remained on the next page, the faulty version told the caller there were no more pages. Sol missed this in A in the second round and B in the first round. All four suites in C caught it.
- P2. When the starting position had already reached the end, the faulty version skipped page size validation. For example, an empty list with page size 0 should raise an error. In C’s first round, Sol tested every legal page size and also tested illegal sizes, yet missed this combination.
- W7. Packing discarded items from the 65th onward. In B, Astra’s largest first-round input contained 41 items. In the second round it used 101 items and caught the same fault. This threshold was just one predefined example.

Inspection of the inputs showed that all four suites in C tried every page size from 1 through 8. Each suite in A and B used only 3 or 4 legal page sizes. The prompt clearly affected enumeration, but none of the predefined faults singled out an intermediate page size. That extra coverage could matter on other tasks. This observation helps explain the differences and did not affect scoring.

## Limitations

This synthetic task exposed the correct implementation and an explicit interface specification. We measured how well newly written tests detected seeded defects. We did not evaluate the benefits of the prompt for ambiguous requirements, large integrations, selecting existing tests or independent review, or the benefit of reminders about historical defects. Two repetitions are still very few. Most results were close to perfect, making small gains hard to discern.
