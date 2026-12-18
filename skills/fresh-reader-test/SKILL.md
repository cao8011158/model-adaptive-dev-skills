---
name: fresh-reader-test
description: When the user explicitly requests a fresh-reader test, check whether someone who did not write the documentation can complete a specified task independently from the usual documentation entry point. Identify exactly where they get stuck.
---

# Fresh-reader test

Run a test only when the user explicitly opts in. Routine documentation edits do not trigger a test. Skipping the test does not block delivery.

Choose a human reader or an authorized agent who did not write the documentation. For every initial test and retest with an agent, start a fresh, independent context that inherits no previous conversation. Give the reader only the usual documentation entry point, their role, and their task. Use the language requested by the user or specified by the project for reader tasks and deliverables. Keep expected answers, verification sources, author explanations, extra navigation hints, previous difficulties, and revision notes with the evaluator.

Use the reader's actual path, cited evidence, and outcome to identify the step where they encountered a problem and explain what happened. Distinguish omissions in the documentation from missing source material and access restrictions. Report task completion separately from fact checks and the results of running examples. If no independent reader is available, state that the test did not run.

For a read-only review, identify specific obstacles and suggest edits. After authorized revisions, retest only the affected tasks. Choose a new reader who took no part in writing, revising, or earlier tests. Start from the usual entry point in the revised documentation.
