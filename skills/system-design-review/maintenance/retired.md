# system-design-review retirement and restoration log

[Current applicability](compatibility.md) lists only active and partially disabled items. When an item is fully retired, preserve its original ID, wording, related materials, models and tasks, user decision and evidence. If restoration is authorized, append the date, reason and new location under the original ID. Preserve the original decision.

## P001 · Design authors must document each acceptance scenario

On 2026-12-17, the user approved removing the mandatory scenario table. It aimed to prevent missed boundaries and designs that could not be verified. The [original template and references](sources/P001.md) include “Acceptance scenarios”, “Finalizing the design and handing it off to development” and “Development handoff prompt” from `references/design-delivery.md`, and “Writing design cards” from both `references/delivery.md` and `SKILL.md`.

The [four independent development tasks](../experiments/2026-12-17-scenarios/REPORT.md) tested both models at High. GPT-6.3 Astra scored 40/40 and detected 20/20 in each of the three groups. GPT-6.2 Sol scored 40/40 in all three groups. Its original detection counts were 15, 15 and 20. Excluding the ambiguous case of overwriting an item of the same name brought all three to 20/20. Neither model is required to enumerate scenarios anymore. The experiment did not assess complex integrations, design cost or other models.

Retain verifiable completion criteria, special scenarios, R008 and long-term acceptance cards. If critical combinations are repeatedly missed despite clear completion criteria, identify the source of the omissions and recommend a retest. Restore only the scenario-writing instructions and corresponding handoff guidance. Leave the former division of responsibilities and standalone integration section retired.