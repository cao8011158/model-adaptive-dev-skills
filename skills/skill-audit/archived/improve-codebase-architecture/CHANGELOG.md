# improve-codebase-architecture · Changelog

[Experiment index](experiments/INDEX.md)

## 2026-12-16 · Archived

Archived entry point `SKILL.md.disabled` · [Experiment report](experiments/2026-12-16-arch/REPORT.md)

A combined test of sections 3.1 and 3.2 across six small projects measured whether the models identified architectural issues and whether they recommended excessive refactoring. Neither measure improved. Archiving the entire skill was a maintenance decision. The other sections were not tested separately.

| Model | Issues found, without → with guidance | Excessive refactoring, without → with guidance |
|---|---:|---:|
| GPT-6.3 Astra High | 8/8 → 8/8 | 0/6 → 0/6 |
| GPT-6.2 Sol High | 8/8 → 8/8 | 0/6 → 0/6 |

The tests showed no consistent additional benefit within their scope. Each model ran each task once per condition. No other configurations were tested.

### Restoration

Retest only if the relevant tasks still warrant it. These findings apply only to the models listed above and the tasks tested. The effect on other models is unknown. With the user's approval, compare performance with and without guidance in a separate directory. Let the user decide whether to enable the skill.

Keep this archive intact. Check for a name conflict first, then copy this directory into the target environment's skills directory as `improve-codebase-architecture/`. Rename `SKILL.md.disabled` to `SKILL.md` only in the new copy. If the environment supports the original interface configuration, you can also restore `agents/openai.yaml.disabled` as `agents/openai.yaml`. Verify references and invocation settings, and document where the skill applies. The original skill also references its sibling [codebase-design](../codebase-design/CHANGELOG.md). Verify that dependency and permission to use it when restoring the skill.

## Source and license

This archive adapts Matt Pocock's [improve-codebase-architecture](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture). We revised the architecture and reporting guidance, removed mandatory delegation, and added our own evaluation and restoration notes.

The references include adapted material from [domain-modeling](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling), including the ADR and glossary templates, and [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling). The original copyright notice and [MIT license](LICENSE) accompany this copy.
