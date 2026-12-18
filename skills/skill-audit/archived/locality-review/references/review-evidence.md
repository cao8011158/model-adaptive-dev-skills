# Evidence for reviewing local access

## 7. Required review evidence

For changes affecting local access, complete these checks before declaring success. Mark items without evidence as “unverified.” Passing functional tests alone cannot establish locality.

1. **Trace the entire path.** For each affected public entry point, including MCP wrappers, list the call chain through shared helpers, actual file reads or SQL, parsing, and response serialization. If a shared helper changes, check every consumer, including those beyond the interface that first failed.
2. **Separate internal work from external output.** Record bytes and rows read, volumes parsed and copied, and final serialized response bytes. Small responses can hide large internal reads, and record limits do not bound bytes. Statistics, status, and version checks should read summaries. Read full evidence only on explicit request and within bounds. Reading everything and then dropping fields does not qualify as local access.
3. **Measure cold and warm paths.** Exercise the first call and repeated calls at the same version through the real public entry point. Keep reads and wrappers under test intact without mocking them. The presence of a cache, a high hit rate, or a successful service call is insufficient evidence.
4. **Add unrelated data.** Fix the request target and its dependency closure. Increase unrelated records and large metadata, then compare read, parse, and output volumes. Explain necessary growth and its bounds. Prefer assertions on deterministic counts and use timing as supplementary evidence. Arbitrary timing thresholds can mask scans.
5. **Verify interface boundaries.** Check byte budgets, oversized individual records, pagination and truncation notices, and continuation semantics separately for lists, details, relationships, and status. Inspect actual responses after framework wrapping. Preserve results, reasons for UNKNOWN, and completeness information without silent loss.
6. **Preserve consistency.** Check version transitions, old views, recovery and migration, cache invalidation, and failure paths. Retain full validation required only during publication or recovery and document where its scope differs from ordinary queries.

### Additional requirements for database queries by known ID

Run `EXPLAIN` on the actual statements issued by the real public call using an available comparable engine, indexes, and representative data. For read-only queries that are safe to execute, also run `PROFILE` or the engine's equivalent for actual execution plans, row counts, and read counts. `EXPLAIN` provides estimates only. Never present it as evidence of execution. Profiling writes, production systems, or expensive queries must respect the project's transaction and safety boundaries. Measurements do not authorize side effects.

Check that the plan first uses an index or constraint to locate the target by the supplied ID and then follows only the edges the request requires. Explain or fix each full table or label scan, global aggregation, Cartesian product, and repeated scan per target. Record actual rows per operator, database reads and hits, application fetch and parse volumes, and final response bytes and records separately. A small `RETURN` or `LIMIT` cannot establish that internal work stays local.

Hold the target and its actual dependency closure fixed, add many unrelated nodes, edges, and large properties, and compare plans and internal counts. When needed, also vary the relevant closure to show that costs grow reasonably with actual dependencies and output. Traversing genuine dependencies need not take constant time. If a comparable engine is unavailable or execution is unsafe, mark the actual plan and execution counts as “unverified.” Include static inferences about the plan and alternative tests. Leave database locality unconfirmed.

Use the same evidence table in development and independent review reports. Include the public interface, commit, data scale, actual database plan, operators and read counts, cold and warm read bytes and records, response bytes, unrelated-data comparisons, semantic checks, and untested items. Turn reproduced issues into targeted project regressions. Passing on a small synthetic data set cannot establish success at real scale. Give a specific reason for each inapplicable item.

## 8. Measurement and delivery

Follow the [measurement protocol](measurement.md). Start with a fixed target and dependency closure, then separately increase unrelated data, relevant data, and repeated calls. Compare cold and warm paths, changed and unchanged state, and failures. Prioritize end-to-end counts, supplemented by time and memory. Report measurement overhead, environmental blockers, and scope limits separately.

Verify both behavior and resource costs. Use the previous implementation as a differential baseline only where its behavior is correct. For known errors, rely on the contract and independent counterexamples. Keep normal controls for candidates, UNKNOWN, isolation, and authorization. Success on synthetic data cannot establish success at real scale. Exceeding a time limit alone cannot prove an algorithm error or a defect in an external dependency.

Provide the full commit ID and public call chain, confirmed root cause, cold and warm work counts in a table, a dependency maintenance table, where and how the code changed, tests actually run, and untested boundaries. When using `batch-dev-review`, include this evidence in every development summary and each review round. Reporting only a higher cache hit rate is insufficient.

See [Sources and scope](provenance.md) for the original basis. This skill's general rules neither replace project contracts nor establish that any project meets these requirements.
