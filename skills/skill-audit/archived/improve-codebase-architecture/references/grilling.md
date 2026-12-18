---
name: grilling
description: Clarify consequential open decisions in an architecture discussion.
---

# Open architecture decisions

Facts available in the project can resolve apparent disagreements. A decision belongs with the user when plausible choices would change behavior, ownership, or scope and the existing evidence leaves that choice open.

A concrete example often exposes the difference. If a transfer fails halfway, should the original owner retain the item, or should the transfer remain pending for recovery? The answer changes the state the caller must handle.
