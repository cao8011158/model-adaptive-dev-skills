# Prefer proven tools · Changelog

[Experiment index](experiments/INDEX.md)

## 2026-12-17 · Reduce the experiment materials in the installation

The installation includes only the [experiment reports and index](experiments/INDEX.md). It excludes prompts, responses, logs, data, and experiment programs.

## 2026-12-17 · Consolidate maintenance records

Moved model recommendations and links to the original experiment. Kept separate findings for Astra and Sol. Routine invocation stays the same.

[Current applicability](maintenance/compatibility.md) · [Retirement and reinstatement](maintenance/retired.md)

## 2026-12-16 · Store applicability notes with the skill

[Model applicability](maintenance/compatibility.md) summarizes the tested scope and recommendations. Kept the original guidance and experimental conclusions. Removed platform-specific metadata. Users manage invocation settings.

## 2026-12-16 · Evaluate each model separately and keep prefer-proven-tools for now

**Decision.** Keep the existing skill and invocation method. For tasks like those tested here, GPT-6.3 Astra High can skip extra guidance. For GPT-6.2 Sol High, keep guidance available. A single principle already helped. The additional benefit of full guidance remains unproven.

Six Python development tasks compared no extra task-specific guidance, one principle, and the full skill. Both models ran at High reasoning effort. The main experiment comprised 36 runs. Sol's Jedi task had 2 additional runs per condition, bringing the total to 42.

| Model | Main checks passed (no guidance / one principle / full skill) | Findings |
|---|---|---|
| GPT-6.2 Sol High | 47/48 · 48/48 · 48/48 | Guidance helped prevent duplicate work on the go-to-definition task. Of the 3 unguided runs including retests, 2 bypassed Jedi and produced custom parsers of 790 and 831 lines. Both reached the 420-second limit. All 3 runs in each guided condition reused Jedi. |
| GPT-6.3 Astra High | 48/48 · 48/48 · 48/48 | Even without extra guidance, Astra never reimplemented the tool's core functionality, incorrectly overrode results, or misread the output. We observed no additional quality gain. Each condition ran only once per task. The conclusion applies only to these six tasks. |

**Next review.** Check each model for continued reimplementation and identify any problems the full guidance resolves beyond one principle. Sol's score difference in the main experiment came from a debatable static navigation case involving unreachable code. The main reasons for keeping guidance were the two reimplementations and timeouts. An additional class method example also showed the value of a narrow fix for a real tool limitation. Line count alone cannot establish duplicate work.

[Experiment report](experiments/2026-12-16-tools/REPORT.md)
