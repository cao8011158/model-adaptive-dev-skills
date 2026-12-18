# Measurement protocol for local access

## Define the experiment

Record the commit, public entry point, parameters, relevant dependencies, result scope, state version, runtime environment, and resource limits. Verify that the added “unrelated” data really cannot affect output, rules, permissions, or dependencies. Data outside the immediate target list can still matter.

Choose data sizes that distinguish competing behaviors. Avoid turning one example's 10/100/1000 into a project-wide commitment. Prefer deterministic counts. Set explicit timeouts and budgets for expensive services, external APIs, and full analyses. Avoid repeated identical retries.

## Minimum comparison matrix

| Scenario | Vary | Hold fixed | Check |
| --- | --- | --- | --- |
| Cold build | N, K | Algorithm and configuration | Necessary full-data work, repeated builds, peak memory |
| Warm local access | Unrelated portion of N | Target, K, R, valid version | Whether scanning, copying, or serialization grows with unrelated data |
| Actual dependency or output growth | K or R | Unrelated portion of N | Whether closure and output costs are justified, allowing for more than constant time |
| Repetition and recursion | Call count, distinct subproblems | Data and version | Repeated outer scans, total lookups, unique keys, work before and after a hit |
| Relevant write | One or more actual dependencies | Other data | Maintenance work, validity updates, rebuild scope, correct new value |
| Unrelated write | Facts unrelated to the result | Actual dependencies | Unnecessary invalidation or revalidation |
| Risk boundaries | Existing rollback, concurrency, and recovery scenarios | Contract | Consistency across current state, old snapshots, candidates, and persisted facts |

Select scenarios according to the actual locality risks and explain any omissions.

## Counts and conclusions

Count work across the public call path, including the steps leading to the final cached function. Record SQL rows, in-memory entries, model constructions and parses, dependency checks, bytes hashed or serialized, entries copied, candidates, computations, and maintenance scope separately. Report cache hits and work actually avoided separately.

For one top-level operation, you can report “total calls to A / distinct inputs / hits / misses” and identify the loop or recursion behind repeated calls. Judge whether hits are harmless or problematic against expected operation counts and necessary dependencies.

For dynamic or uncertain candidates, compare target sets, unknown sources, completeness flags, reasons for exclusion, and the order of observable behavior. Final values and test totals alone are insufficient. For each optimization, check whether work shifted to mutation, commit, serialization, or the first read after invalidation.

The delivery table can include the public operation, cold or warm path or change type, N/K/R, counts for maintenance, scanning, validation, copying, serialization, and computation, result differences, elapsed time, and peak memory. Document missing measurements when counts are unavailable. Code inspection alone can identify risks but cannot supply measured scaling curves.

Report measured costs separately for cold analysis, warm paths, and full builds. Escalate out-of-scope issues and problems with core dependencies through the current development workflow. Authorization for performance work does not extend to replacing core components.
