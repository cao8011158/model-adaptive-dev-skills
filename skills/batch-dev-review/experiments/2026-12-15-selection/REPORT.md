# Are two test selection guidelines still useful? · 2026-12-15

We simulated 8 changes in trpg-state-machine. For each task, agents could select up to 6 test functions. The 124 real functions yielded 362 parameterized and ordinary cases on the clean candidate. All 362 passed. Of 26 mutations injected individually, the candidate test pool caught 21 and missed 5. We excluded those misses from the assessment of the agents selecting tests.

## Main experiment

Each row represents one independent agent’s selections for all 8 tasks. We used GPT-6.3 Astra High and GPT-6.2 Sol High, with one run per model per group. Top 3 and top 6 count detections by the 3 and 6 highest-priority functions selected for each task. Each defect counted at most once.

| Model | Guidance | Top 3 | Top 6 | Tasks with all detectable faults caught | Total functions selected | Estimated test time (s) | Selection time (s) | Uncached input | Cached input | Output |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Astra|Full guidance|21/21|21/21|8/8|42|48.0|101.1|56,764|554,964|1,449|
|Astra|First guideline removed|21/21|21/21|8/8|41|47.5|131.8|63,076|733,076|1,429|
|Astra|Fourth guideline removed|21/21|21/21|8/8|42|48.0|109.7|59,011|641,473|1,832|
|Astra|Both removed|21/21|21/21|8/8|41|40.8|93.4|65,801|664,506|1,423|
|Astra|No testing skill|21/21|21/21|8/8|42|48.0|64.4|71,500|402,068|1,089|
|Sol|Full guidance|20/21|21/21|8/8|37|45.5|124.2|69,921|451,992|3,222|
|Sol|First guideline removed|20/21|21/21|8/8|36|38.9|110.2|49,650|528,801|2,361|
|Sol|Fourth guideline removed|20/21|21/21|8/8|39|46.4|107.1|44,550|375,649|2,438|
|Sol|Both removed|20/21|21/21|8/8|37|39.4|150.9|55,571|439,722|3,531|
|Sol|No testing skill|20/21|21/21|8/8|32|35.9|89.8|40,186|271,013|2,619|

Timing and usage are descriptive only. Estimated test time sums phase durations from the same baseline run, including parameter sets and tracing overhead and excluding process startup and collection. Selection time and tokens come from each session log and include source inspection and tool output. Caching, machine load and selection strategy affect these metrics. One round cannot establish a consistent percentage saving.

## Results by scenario

| Scenario | Injected | Detectable | Mutations missed by the test pool |
|---|---:|---:|---|
|Q1 Grid range validation and radius|3|3|None|
|Q2 Container capacity and weight|4|4|None|
|Q3 Day and night clock boundaries|3|3|None|
|Q4 Version for a pending reply|3|3|None|
|Q5 Map cache|4|2|Q5b, Q5d|
|Q6 Lighting geometry|3|1|Q6b, Q6c|
|Q7 Item unit data conversion|3|2|Q7a|
|Q8 Outdoor lighting|3|3|None|

Undetected mutations may reflect coverage gaps, unreachable code or equivalent behavior on these inputs.

## Follow-up experiment · Discovering changes independently

The main experiment supplied the diff directly. To see whether the first guideline affected investigation, we gave four fresh sessions separate samples with Git indexes. We provided the baseline location and withheld the list of changes. Each agent could select up to 10 functions in one pass to cover simultaneous changes in Q2, Q3 and Q7. We inspected the tool logs of all four sessions for git diff, source inspection and test inspection. We estimated detection by mapping selections to the main experiment’s single-mutation matrix. We did not inject mutations again in the second snapshot.

| Model | Guidance | Checked Git diff independently | Files found | Estimated detections |
|---|---|---|---:|---:|
|Astra|Full guidance|Yes|3/3|9/9|
|Astra|First guideline removed|Yes|3/3|9/9|
|Sol|First guideline removed|Yes|3/3|9/9|
|Sol|Full guidance|Yes|3/3|9/9|

## Assessment and limitations

We saw no increase in top-six detections from these two guidelines. We recommend first removing the general steps for finding changes in a candidate under development on line 11 and shortening the examples of change classification and test expansion on lines 16–17. Project instructions can supply mandatory requirements, specialized tools and verification entry points. We did not isolate the individual effects of graph lookup for merged versions, evidence reuse or verification of actual dependencies.

Q7c illustrates the results. When a mutation forced an item’s accessibility field to true, only T066 in this pool exposed the error. That test checks the downstream inventory model. All ten submissions selected it.

With the budget reduced to the top three, Sol with full guidance missed Q6a, a tiny valid illuminated area. With both guidelines removed, Sol missed Q4c, a version conflict from an unrelated write. Equal totals can hide differences in risk.

The missed mutations were Q5b, removing the size filter before writing oversized cache entries, Q5d, moving an entry to the front of the queue on a cache hit, Q6b, including equality in a geometric tolerance comparison, Q6c, omitting the valid-area check after clipping, and Q7a, relaxing the quantity restriction for a single item. These results do not establish that the project’s full suite would also miss those mutations.

All samples came from one repository. In the first round, agents received the diff and test directory. Names provided clues, and the cap on selections limited indiscriminate test expansion. The follow-up also provided the baseline location. We did not cover temporary environments, cross-repository work, reuse of historical results, test generation or unrestricted test budgets. Independent sessions still shared the platform and project’s base instructions. The group without the testing skill simply received no extra copy of that file. Every group experienced some truncation in source search results. We confirmed that each received the correct versions of the guidance, tasks and test directory.

## Tool call comparison

We compiled this comparison from the ten session tool logs for this test selection experiment. Each group contributed one submission per model. We compare models separately and exclude the shared initial read of the task materials. Group C received no testing skill and retained the common environment and task instructions.

A round lasts from the time the model issues a batch of tool calls until that batch returns. One round can submit multiple shell requests in parallel, and one request can chain multiple reads or searches. The table counts occurrences of Get-Content, rg and Select-String in command text, including unsuccessful requests. These counts reflect intended operations and cannot measure successful reads. Round time runs from dispatch to return and excludes waits between rounds. Parallel requests follow completion log order.

| Model | Group | Investigation rounds | Rounds with shell calls | Shell requests | Read and search commands | Shell requests per round |
|---|---|---:|---:|---:|---:|---|
|Astra|C No testing skill|7|7|7|25|1 / 1 / 1 / 1 / 1 / 1 / 1|
|Astra|A Full guidance|9|9|9|34|1 / 1 / 1 / 1 / 1 / 1 / 1 / 1 / 1|
|Astra|B First guideline removed|11|11|11|36|1 / 1 / 1 / 1 / 1 / 1 / 1 / 1 / 1 / 1 / 1|
|Astra|D Fourth guideline removed|10|10|10|41|1 / 1 / 1 / 1 / 1 / 1 / 1 / 1 / 1 / 1|
|Astra|E Both removed|10|10|10|31|1 / 1 / 1 / 1 / 1 / 1 / 1 / 1 / 1 / 1|
|Sol|C No testing skill|5|5|34|46|7 / 7 / 6 / 6 / 8|
|Sol|A Full guidance|7|7|20|57|2 / 4 / 3 / 3 / 4 / 2 / 2|
|Sol|B First guideline removed|10|6|21|43|4 / 4 / 4 / 0 / 0 / 4 / 0 / 0 / 3 / 2|
|Sol|D Fourth guideline removed|6|6|17|36|3 / 3 / 3 / 3 / 3 / 2|
|Sol|E Both removed|7|7|19|54|3 / 3 / 3 / 3 / 3 / 2 / 2|

### Examples of differences

- In round 1, Sol C located tests and some implementation code in parallel by task. Sol A first checked test names and parameterization markers in round 1. Both used Promise.allSettled. In round 2, C organized line ranges in a table and batched reads by file. In round 2, A included multiple reads per request and some results were truncated.
- In round 4, Sol C searched for item_accessible and found the column definition and the IN (0,1) constraint in a migration file. A found the column definition in round 6 and opened the file in the following round to read the full constraint. C read the body of T066 in round 5, as did A in its round 5. A also selected T073, which added no detections for this task.
- In round 1, Astra C grouped grid and lighting tests together, then concentrated its follow-up checks in rounds 6 and 7. A explored grid cases and source code in round 1 and turned to lighting geometry in round 5. Both groups combined some reads and followed up on others, so we cannot attribute each difference in counts to a particular file.
- Sol B stored results in the tool environment in rounds 3 and 6. In rounds 4, 5, 7 and 8, it read only earlier output. It issued no new shell requests and did not rescan the repository.

Every group selected up to six functions per task and detected all 21 defects the candidate test pool could expose.
