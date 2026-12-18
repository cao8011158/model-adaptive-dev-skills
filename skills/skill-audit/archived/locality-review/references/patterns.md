# Common patterns and boundaries to preserve

| Symptom | Where to look or what to change first | Conditions to preserve |
| --- | --- | --- |
| Reading one ID starts by iterating over every instance | Check for an existing ID directory or a targeted indexed query | Match the session, tenant, version, and current authorization |
| Validating one local action starts with a full world audit | Separate full integrity audits from local admission checks on affected entities | List the original invariants and retain coverage of cascading changes, illegal inputs, and the actual dependency closure |
| Every target reads or prepares the same configuration again | Prepare it once while state is consistent and pass it down the call chain | Avoid stale inputs if state changes between targets |
| Recursion scans the full data set for every subproblem | Use known relationships to locate candidates and reuse preparation or solved subproblems within the same stage | Preserve recursion, reentry, dynamic changes, and unknown sources. Names alone cannot justify exclusion |
| A total is cached, but every read still walks all dependency versions | Have relevant writes maintain the total's validity, propagate changes through all reverse dependencies, and locate the field on read | Cover indirect writes, parent dependencies, and rollback. Never increment or decrement a stale value |
| Each element sorts or serializes the full data set to build a cache key | Maintain input identity and version at trusted mutation boundaries and reuse common inputs within a stage | Without trusted versions, an old hash alone is insufficient. Keep boundary validation and report fallbacks accurately |
| Reading one relationship deep-copies the entire index | Have the owner maintain a read-only index, query relevant buckets, and preserve old versions on writes under the existing protocol | Protect nested objects too. Shared mutable references must never compromise snapshots |
| Routine movement invalidates every capability association | Maintain affected associations according to each object's or subtree's actual contribution | Position changes can affect occlusion, ancestors, or relationships across scopes. Consider effects beyond the object's own capabilities |
| Moving a character revalidates the inventory model | Tie versions to actual inventory and equipment dependencies and reuse validated models | If location changes access, still check current access. Cache content and permissions separately |
| A local spatial query copies or serializes the entire map | Share the parsed base topology and query local dynamic indexes at the correct version | Full pathfinding or full-map output may legitimately need broad dependencies |
| Every function parameter traverses all project call sites even on inference cache hits | Count distinct inferences and repeated lookups separately. Organize candidates by verifiable links to targets | Preserve aliases, bound methods, callbacks, unknown candidates, reentry, and order. Avoid hard filters based on names |
| A new cache field exists, but business logic still uses the old helper | Trace from the public entry point to confirm actual consumers have switched and reuse common inputs within each stage | Preserve validation, failure, and authorization semantics |
| Reads are faster, but every write scans all data to rebuild every cache | Include maintenance and invalidation fan-out in the same operation's counts | Global rule changes can legitimately affect all data. Explain the actual dependencies |

## Counterexamples

- A single dictionary lookup such as `objects[id]` does not iterate over every object. There is no need to introduce a second set of instances to eliminate it.
- An initial build of a complete source graph can reasonably traverse all source files. This does not justify rescanning every call site for each parameter.
- Exporting every result requires copying and serialization proportional to output size. Preparing a local query's cache key should usually avoid serializing the full data set again.
- A change to global rules, the schema, or all actual dependencies can justify full invalidation. Measure that separately from unrelated fields advancing the same version. Fine-grained invalidation is optional where coarser invalidation is justified.
- A valid dependency closure or a bucket of unknown candidates can still be large. Report the cost and limitations. Never silently drop candidates to meet a fixed threshold.
- You need not cache every simple getter or persist every derived value in a database field. Weigh the benefits of reuse against maintenance, memory, and consistency costs.
