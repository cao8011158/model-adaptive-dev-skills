# Comparing alternative interfaces

A comparison is useful when a real choice changes how callers work, who owns a guarantee, or what will be costly to change. An existing interface can be the best option. Cosmetic variants add little.

Consider the same caller and failure case across the viable options.

- What must the caller know or supply? Which steps must happen in order? How simple is the common case?
- Which rules, dependencies, and recovery decisions belong inside the module?
- What can the caller observe on success and failure? How could a test verify those outcomes?
- Which current requirement justifies extra flexibility? What would existing callers need to change?

For example, separate `remove_item` and `add_item` calls leave a question about recovery if the destination refuses the item. A single `transfer_item` can own recovery. If the caller already coordinates a larger atomic operation, the transfer may need to participate in that operation so the caller retains control of the commit.

Recommend the option that fits the actual contract and use case. Explain the decisive trade-off and any unresolved fact that could change the recommendation.
