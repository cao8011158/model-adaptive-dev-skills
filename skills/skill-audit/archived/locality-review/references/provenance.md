# Sources and scope

This guidance draws on experience with local queries, transaction commits, and data recovery in game state systems. Past problems included a single query triggering a full scan, repeated copying of unrelated data, stale caches, and continued reads of old state after publication to memory failed.

Follow the current project's contracts when measuring. Check request scope, actual consumers, write entry points, and rollback boundaries. Retain all integrity checks the project explicitly requires.
