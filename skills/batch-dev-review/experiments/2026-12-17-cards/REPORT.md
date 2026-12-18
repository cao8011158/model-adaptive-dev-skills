# How design context affects acceptance card retrieval

2026-12-17 · Local, read-only · GPT-6.3 Astra High · 3 historical tasks with 3 independent responses per task.

## Retrieval task

Each run assigned one requirement to an independent subagent with no inherited conversation. We set no limit on the number of results and supplied no keywords or search order. Agents could use only rg to search and read the designated materials, with PowerShell allowed for organizing output. We asked them to find as many potentially affected cards as possible that needed a check to decide whether to keep or update them. They had to exclude cards connected solely by module and give one sentence of specific justification per card. All groups used the same 37 acceptance cards and the Python files in src and tests from each commit’s first parent. B added the complete original design to A’s materials. C added the commit’s full Git diff for src to B’s materials. No agent saw the actual test diff. Isolation relied on instructions. The file system was shared, and the host may have supplied the same project instructions and summaries.

Runs followed the order A1 → B1 → C1 → B2 → C2 → A2 → C3 → A3 → B3. No runs overlapped.

- 1 · Resume combat from the interrupted turn after saving (H05) · `997b2ef75` → `1bf46745f` · 363 Python files.
- 2 · Recalculate remaining movement for the turn after an effect ends (H08) · `e8b08064a` → `40f4ece2f` · 355 Python files.
- 3 · Run combat turn by turn and persist each ongoing effect separately (H11) · `f54d08410` → `47cfcfb09` · 343 Python files.

The original design document for the third task was the draft actually referenced by that batch. We retained all its links. Of the 4 acceptance cards named explicitly, 3 counted toward the historical reference set. The design document may cover more than a single implementation.

## Results

We reused the previous round’s historical scoring method. We compared test functions listed on acceptance cards by name before and after each commit, counting cards whose existing tests changed or disappeared. Each card counted once per task. The “Unnamed” column excludes cards named directly in the design document for all three groups. Recommendation totals sum across tasks, so the same card may appear in multiple tasks.

| Input | Resume combat | Movement budget | Turns and effects | Total | Unnamed | Total recommendations | Tool calls | Seconds | Uncached input | Output |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|
| A Brief requirement | 9/9 (recommended 19) | 1/1 (recommended 11) | 5/5 (recommended 25) | 15/15 | 12/12 | 55 | 39 | 566 | 146,132 | 8,234 |
| B Add full design card | 9/9 (recommended 27) | 1/1 (recommended 10) | 5/5 (recommended 25) | 15/15 | 12/12 | 62 | 47 | 625 | 182,911 | 10,498 |
| C Also add source diff | 9/9 (recommended 25) | 1/1 (recommended 7) | 5/5 (recommended 27) | 15/15 | 12/12 | 59 | 46 | 548 | 201,912 | 8,731 |

Tool calls count outermost tool requests, including polling. Elapsed time sums the duration_ms values in the subtask logs, including generation and tool waits and excluding preparation and gaps between tasks. Uncached input equals logged input minus cached input. Machine load and model variation can affect individual results.

Both A and C found the withdrawal card. A suggested checking timekeeping across rounds or ending an encounter. C identified two specific existing assertions about timekeeping and events. We asked only for a list of cards and one sentence of justification per card. We did not ask every agent to propose individual edits, so this observation cannot measure how accurately agents would update cards.

The previous run on the same three tasks found 6/15 and recommended 16 cards. This time, we required an explanation of each card’s potential impact, used a separate context for each task and restored the historical source. These changes and the larger number of candidates may all have affected the results.

The historical reference set captures only links to existing tests that changed or disappeared. A recommendation alone does not establish that a card needs editing. We did not test the accuracy of actual edits.
