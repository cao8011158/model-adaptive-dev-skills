# Integrating proven tools · Model applicability

2026-12-16 · Testing covered six Python tasks and a Jedi retest. Both models below ran at High reasoning effort. No other effort levels were tested separately. Reasoning effort is recorded only as an experimental condition. Other models and scenarios remain unverified.

| Model | Recommendation for similar tasks | Evidence |
|---|---|---|
| GPT-6.3 Astra | Extra guidance is optional | All three conditions passed 48/48 checks, with no observed reimplementation, whether given no extra prompt, one principle, or full guidance. |
| GPT-6.2 Sol | Keep guidance. One principle already helped. | The three conditions passed 47/48, 48/48, and 48/48 checks respectively. In two of three unguided Jedi runs, Sol wrote a separate parser and timed out. It reused Jedi under both guided conditions. |

The results do not establish that full guidance outperforms one principle. The main experiment ran each task once per condition, and one scoring decision for Sol is disputed. A single score difference cannot decide whether to enable or disable the skill. The skill remains available. Users decide whether to use or change it.

[Versions and decisions](../CHANGELOG.md) · [Experiment index](../experiments/INDEX.md) · [Full report](../experiments/2026-12-16-tools/REPORT.md)

Users choose when to invoke the skill in everyday work. On 2026-12-16, both core entry points dropped the requirement to read it. These recommendations do not automatically switch models or uninstall tools.

[Retirement log](retired.md)
