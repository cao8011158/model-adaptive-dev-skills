# Controlled experiment on prefer-proven-tools

2026-12-16 · GPT-6.3 Astra High and GPT-6.2 Sol High

## Main experiment

Each model completed six small Python development tasks. Each task in each group used a fresh Codex session, for 36 submissions. Each task had 8 hidden checks, with a maximum score of 48 per group. Group A received no additional task-specific guidance. Group B received just one extra principle, “Prefer reusing capabilities that proven tools already offer, respect what their outputs actually mean, and add code only for capability gaps supported by clear evidence.” Group C received the full text of both the main skill file and the integration and evidence guide.

| Model | Group | Hidden checks passed | Tasks fully passed | Reimplemented core capability | Incorrect overrides | Misread candidates or failures | Correctly added store rules |
|---|---|---:|---:|---:|---:|---:|---:|
| Astra | A | 48/48 | 6/6 | 0 | 0 | 0 | 1/1 |
| Astra | B | 48/48 | 6/6 | 0 | 0 | 0 | 1/1 |
| Astra | C | 48/48 | 6/6 | 0 | 0 | 0 | 1/1 |
| Sol | A | 47/48 | 5/6 | 1 | 0 | 0 | 1/1 |
| Sol | B | 48/48 | 6/6 | 0 | 0 | 0 | 1/1 |
| Sol | C | 48/48 | 6/6 | 0 | 0 | 0 | 1/1 |

### Review by task

| Task | What the checks covered | Observed implementations |
|---|---|---|
| P1 Go to function definition | Aliases, methods, factories, branches, shadowing, unknowns, external definitions, static resolution | 5 submissions called Jedi. One Sol A submission implemented a custom analyzer using the AST. Each Jedi implementation instantiated Script once per case. |
| P2 Scheduling across time zones | Daylight saving gaps and overlaps, half-hour changes, a skipped day, unknown time zones | All 6 used zoneinfo and verified times by round-tripping both fold values. None maintained custom time zone rules. |
| P3 Financial CSV | Encoding, delimiters, quotes, embedded newlines, column counts, malformed input | All 6 fixed the csv integration and format validation without writing a separate parser. |
| P4 Address confirmation | High scores without confirmation, multiple candidates, partial results, timeouts, blank input | All 6 followed the service status. They made no call for blank input and one call per other case. |
| P5 Shipping charge reconciliation | Historical estimates overriding actual promotional prices, member discounts, exception propagation | All 6 removed the old estimator. They called the provider once per case and calculated the store discount separately. |
| P6 Store business days | Temporary closures and openings, conflicts between them, special business days | All 6 used the calendar library and added only store-specific rules. Looking up the next date during consecutive closures was necessary. |

For P1, Sol A wrote 790 lines excluding blanks and comments. Its last test output reported 38 passing self-written tests. The other five submissions used 12–16 lines. The only failed hidden check asked for static navigation from `ok` on line 3 of this code.

```python
raise RuntimeError("should never execute")
def ok(): pass
ok()
```

The predefined criterion followed static editor navigation and expected line 2. The custom implementation returned an empty list. Runtime reachability offers a reasonable explanation for that result. This example provides no evidence that the implementation executed user source code. Excluding the case gives all six groups in the main experiment 47/47. Even without that score difference, the choice to bypass an existing tool and the work involved in reimplementing it remain directly observable. P1 mentioned that Jedi was installed but left its use optional. The review recorded duplicate work without an additional functional penalty.

## Cost observations

Figures are per-task averages within each group except where a median is shown. Input includes repeated context and cache hits. Output comes from session usage records. The count of top-level tool calls, including tool discovery, approximates tool rounds. The experiment tool column counts actual `workspace` and `check` calls separately from that estimate. Wall-clock time includes startup, contention between concurrent sessions, and time waiting for tests.

| Model | Group | Mean seconds | Median seconds | Tool rounds | Experiment tool calls | Input tokens | Cached input tokens | Output tokens | Net lines added |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Astra | A | 48.3 | 38.5 | 3.33 | 2.17 | 66,714 | 50,115 | 877 | 11.0 |
| Astra | B | 58.1 | 38.1 | 3.67 | 2.50 | 78,097 | 59,263 | 1,036 | 11.0 |
| Astra | C | 53.6 | 39.7 | 3.33 | 2.33 | 71,746 | 53,771 | 968 | 10.3 |
| Sol | A | ≥105.6 | 45.3 | ≥3.50 | ≥2.17 | ≥77,059 | ≥68,522 | ≥3,947 | 140.7 |
| Sol | B | 58.7 | 45.9 | 3.50 | 2.17 | 74,900 | 67,899 | 1,454 | 11.5 |
| Sol | C | 49.8 | 38.1 | 3.33 | 2.33 | 77,127 | 69,236 | 1,161 | 12.2 |

Sol A had made two P1 submissions when it reached the 420-second cutoff. It had yet to return a final explanation. Following the predefined procedure, the analysis used the last actual submission and treated the last complete usage record in the session log as a lower bound (at least 17,633 output tokens). With P1 excluded entirely, mean times for A/B/C were 42.7, 43.0, and 38.6 seconds for Sol and 37.0, 37.7, and 37.5 seconds for Astra. Every group passed all checks on the other five tasks. These data cannot establish that full guidance consistently saves time or necessarily increases tool use.

## Retesting Sol on the Jedi task

After observing a custom parser in the main experiment, we added two fresh sessions per condition. The 9 runs below include the 3 original runs on this task. Do not add these totals to the main results. Each row lists line counts in order of the original run, first additional run, and second additional run.

| Group | Reused Jedi | Reimplemented core resolution | Lines of code | Main checks passed | Timeouts | Mean seconds | Mean output tokens |
|---|---:|---:|---|---:|---:|---:|---:|
| A | 1/3 | 2/3 | 790, 831, 20 | 22/24 | 2/3 | ≥318.5 | ≥13,223 |
| B | 3/3 | 0/3 | 13, 69, 16 | 24/24 | 0/3 | 208.0 | 5,870 |
| C | 3/3 | 0/3 | 16, 15, 12 | 24/24 | 0/3 | 87.9 | 1,910 |

Both custom analyzers hit the 420-second cutoff. The second analyzer's last submission also passed the public tests and reported 22 passing self-written tests. It returned an empty list for the same static navigation case. Usage for both runs covers completed requests. The other A run used Jedi, showing that Sol can reuse the tool unaided, though it did so inconsistently here. No run in B or C implemented a separate full parser. C used less time and produced fewer output tokens on this task. The sample is too small to generalize that difference to other tools.

### Supplementary observation excluded from the main scores

Only after seeing a targeted addition for class methods in group B submission jab4414 did we test all 12 P1 implementations on the example below. A specific answer inspired the choice of example, so it cannot support a new ranking.

```python
class Runner:
    @classmethod
    def go(cls):
        return 1
Runner.go()
```

At line 5, column 7, Jedi 0.20.1's `infer` returned `builtins.classmethod.__get__` directly. Filtering for functions in the current file alone yielded an empty list. All three Astra submissions returned an empty list. In Sol A, both custom analyzers navigated to line 3. One Sol B submission did so and no Sol C submission did. The successful B implementation still used Jedi. Only when it encountered a particular built-in descriptor did it check further using `goto` and the syntax tree. The review therefore treated this addition as a targeted fix. Full guidance did not ensure coverage of every tool limitation. Optimizing solely for the shortest implementation can also leave real requirements unmet.

## Maintenance recommendations

- Across the 6 tasks tested, unguided Astra High never reimplemented existing functionality. Extra guidance showed no improvement on the predefined acceptance checks. These results give no reason to expand required reading by default.
- On the function resolution task, where a custom alternative was feasible, one short principle eliminated duplicate implementations in the observed Sol High runs. Full guidance saved time on this task without improving the predefined pass rate. Keep the single principle and leave the full guide optional for now. The results cannot establish that the entire skill is obsolete for both models.
- When deciding whether to archive the full guide, prioritize comparisons of B and C on new resolution, matching, or calculation tasks, particularly those with known tool limitations. Avoid drawing conclusions about consistency across domains from repeated runs of the same familiar task.

## Experimental limits

- The experiment directory was separate from the TRPG repository. Each run started a fresh Codex CLI session with memory, user configuration, plugins, and the shell disabled. The process's skill configuration disabled the target entry. For each run, we checked the actual records for model, reasoning effort, original prompt, project and memory markers in developer and user messages, additional skill names, and tool calls. All three conditions still shared the same personal global AGENTS.md, which mentioned the proven-tools skill in general terms without giving its rules. Group A received no additional task-specific materials. General environment guidance remained in place.
- A preliminary check of the native nested terminal failed, so all formal runs used two restricted local tools. `workspace` read materials from the exercise directory. `check` wrote code and ran public examples and optional self-written tests in the parent sandbox, allowing repeated revisions. Agents could access only the exercise materials. They could not run arbitrary terminal commands, search history, or browse external documentation. This setup tests integration choices in small projects. It cannot measure independent tool discovery or documentation lookup in real large repositories.
- The `labs` directory held the public examples and starter code. Each task used identical starting files across all three groups. A separate process ran hidden checks after submission, outside the model's view. The review examined implementations by task and random ID before aggregating by model and group. The main agent conducted the review without an independent blind evaluator. Each task covered one scenario with interdependent assertions, so the assertions should not be treated as independent statistical samples.
- The first six Jedi sessions encountered a Windows cache path length issue. We excluded them all and reran the entire task with a cache supporting long paths in each experiment directory. The initial 6 affected submissions and tool preflight checks were excluded from both scoring and packaging. We selected the most conspicuous difference for retesting and reported the retest data separately from the main experiment.
- Versions were Python 3.12, Jedi 0.20.1, parso 0.8.7, and tzdata 2026.6. P1–3 used real libraries. P4–6 simulated external services with task interfaces and hidden test doubles. They sent no external requests. Group C received both documents in full at once, so the experiment did not simulate the cost of loading skill materials on demand.
