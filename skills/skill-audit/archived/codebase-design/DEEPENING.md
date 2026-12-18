# Dependencies and testing

Moving a responsibility behind an interface pays off when the owner can enforce a rule once and callers can rely on the result. A shared process or storage backend alone says little about which module owns that rule.

## What needs isolation?

A stable contract, a dependency that varies across deployments, a trust boundary, or a difficult failure case can justify a seam. The number of adapters is weak evidence. Keep details used only for testing internal when callers have no reason to choose them.

| Dependency | Relevant trade-off |
| --- | --- |
| In-process computation or state | Combine behavior that changes together if doing so preserves responsibility and state ownership. Separate responsibilities can share a process. |
| Local storage or filesystem | A substitute can cover ordinary logic. Claims about transactions, locking, or persistence depend on the behavior of the real backend. |
| Service owned by the project | Separating the domain operation from its transport can isolate retries, timeouts, and translation. A fake can exercise caller behavior while the real integration establishes compatibility. |
| Third-party service | A narrow adapter can contain vendor-specific rules. A mock demonstrates how callers handle a simulated response. The provider's contract determines whether that response is realistic. |

## What must still be verifiable?

Preserve distinct success, failure, and recovery cases when responsibilities move. Exercise them through the public operation where its outcomes are observable. Keep focused checks for guarantees that the outer interface cannot demonstrate, such as bounded reads or rollback after a storage failure.

When tests overlap, preserve any unique assertions in the tests you keep.
