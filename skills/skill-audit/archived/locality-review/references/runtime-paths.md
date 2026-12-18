# Trace actual costs and choose a fix

## 1. Define the request and identify data owners

- Record the target commit, public operation, required result, target count, actual dependency closure, and applicable state, time, and permission boundaries. Record N (full data set), K (relevant inputs), and R (output size) separately. Accepting a single ID does not establish locality.
- Identify who owns the authoritative facts, existing runtime representations, derived fields, and indexes. List actual consumers. Prefer the existing instance or component for single-instance results and an existing aggregate or domain component for cross-instance relationships. Follow project contracts when choosing a concrete structure.
- Distinguish three roles. Caches reuse results, indexes locate relevant records, and a Snapshot fixes a consistent view. A dictionary lookup by ID usually avoids traversing every instance. Account separately for copying the whole table or validating every entry. Calling all these operations “global lookups” obscures their costs.
- Reuse existing caches, versions, or candidate indexes when they suffice. If consumers still take the old global path, address that path directly. A second set of long-lived state can conceal the problem.

## 2. Trace actual costs

Follow public entry points to the actual reads and writes. Check direct and indirect calls, higher-level wrappers, per-target loops, and recursive reentry. Count the following separately.

- Database statements, rows fetched, in-memory records and dependencies enumerated, search candidates, and candidates filtered.
- Sorting, hashing, serialization and deserialization, schema and model construction, and repeated validation.
- Parsing, projections, derived computations, whole-table copies, `deepcopy` calls, allocation volume, and retained memory.
- Total cache lookups, distinct keys or inputs, hits and misses, and work still performed before and after a hit.
- Maintenance on mutation, invalidation fan-out, work rebuilt on the next read, and background or commit-stage costs.

For recursive chains, record both distinct subproblems and repeated visits. A high hit rate can hide repeated scans of N cached entries by the caller. Adding the inclusive times of nested functions double-counts work. Start with lightweight counters, then use time-limited profiling for specific risks.

## 3. Identify repeated work before choosing a remedy

| Observed problem | Preferred first step |
| --- | --- |
| Repeatedly searching an entire table or project for one ID or target | Use an existing directory or relationship index. If missing, establish an authorized query path that reflects the actual relationships |
| Repeating full validation for each target | List existing invariants, distinguish local admission from a full audit, and preserve coverage of the actual dependency closure and validity checks |
| Loops or recursion repeatedly prepare identical inputs or locate the same subproblem | Explain reentry and when inputs can change, then prepare once per consistent stage or maintain candidate or reverse relationships |
| Expensive computations repeat on identical inputs | Reuse results where the benefit warrants it and validity can be maintained. There is no need to cache every getter |
| Fields, indexes, or caches exist but consumers still scan or copy everything | Update real consumers and outer wrappers. Adding a field or changing a low-level helper alone cannot fix the path |
| An unrelated write triggers a global rebuild | Correct maintenance scope and dependency invalidation. Count the combined cost of the write and the next read |

Before replacing an integrity audit with local checks, list every protected invariant and show how write constraints, local admission, and the necessary dependency closure continue to cover it. Treat unknown effects and dynamic dependencies conservatively. Simply removing validation calls is insufficient. Include the cost of building and maintaining the index itself.

## 4. Verify six paths separately

| Path | Questions to answer |
| --- | --- |
| First or cold load and full build | Does the actual goal require processing all data? How many times does that happen? What are the time, memory, and scope limits? |
| Valid hit | Does the operation only locate the target and check necessary identity and validity, or does it first scan dependencies, prepare all data, or copy the index? |
| Rebuild after a relevant change | Do maintenance and invalidation cover all actual dependencies? What gets rebuilt? |
| Reuse after an unrelated change | Is invalidation unnecessary? If coarse invalidation is allowed, what justifies it and what does it cost? |
| Reuse across targets in a batch or during recursion | Are common inputs prepared repeatedly? Is there a candidate index by target or dependency in addition to any result cache? |
| Rollback, recovery, old views, and eviction | Can the code produce false hits, present old values as current, mutate old views in place, or retain data without a bound? |

Full exports, initial whole-graph analysis, initialization, recovery and migration audits, and genuine aggregates across all records can reasonably require O(N) work. A local request can also have a large dependency closure. Explain each necessary cost. O(1) is not a universal requirement, and a necessary initial full pass does not justify a full pass on every local operation.

## 5. Preserve semantics when indexing local access

Before proposing a change, determine whether the gap lies in result caching, locating candidates, maintaining validity, or connecting consumers to the right path.

In systems involving relationship resolution, callbacks, aliases, or dynamic dispatch, filter candidates conservatively. Without sufficient evidence for exclusion, retain a target as an unknown candidate or use the existing safe fallback. Keep “possibly A or B” distinct from “source unknown.” Never gain speed or pass tests by skipping targets solely because names differ, forcing a `complete` flag, removing unknown relationships, or converting every result to UNKNOWN.

Preserve observable evaluation order, reentry and recursion, negative caching, exceptions, and candidate and snapshot boundaries. Index only results that existing semantics allow you to reuse safely. If the cache can change during traversal, explain when to update the index or fall back. After optimization, verify that callers access the relevant index entries without copying or rebuilding the entire table at the entry point.

Use [Patterns and counterexamples](patterns.md) to select the smallest sufficient change. Avoid rewriting the entire resolver or dropping validation to pass a performance test.

## 6. Check validity when caching results or maintaining derived data

Read [Maintain validity](validity.md) only when the change involves caches, maintained indexes, versions, a Snapshot, or derived fields. List owners, all relevant write entry points, invalidation scope, and failure recovery. Check for stale indexes even when the main goal is to reduce scanning. A targeted query alone does not warrant a new state management architecture.
