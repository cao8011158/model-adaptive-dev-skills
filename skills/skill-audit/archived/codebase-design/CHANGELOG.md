# codebase-design · Changelog

[Experiment index](experiments/INDEX.md)

## 2026-12-16 · Archived

Archived entry point `SKILL.md.disabled` · [Experiment report](experiments/2026-12-16-design/REPORT.md)

Each of the five design tasks received one follow-up requirement. Scores are averages from two independent reviewers. The experiment evaluated only written designs. It did not measure implementation costs.

| Model | Without guidance | With guidance | Reason for archiving |
|---|---:|---:|---|
| GPT-6.3 Astra High | 90/90 | 90/90 | Both conditions reached the scoring ceiling. |
| GPT-6.2 Sol High | 89/90 | 90/90 | Reviewers disagreed on two verification descriptions. No consistent gain emerged. |

The tests showed no consistent additional benefit within their scope. Each model ran each task once per condition. No other configurations were tested.

### Restoration

Retest only if the relevant tasks still warrant it. These findings apply only to the models listed above and the tasks tested. The effect on other models is unknown. With the user's approval, compare performance with and without guidance in a separate directory. Let the user decide whether to enable the skill.

Keep this archive intact. Check for a name conflict first, then copy this directory into the target environment's skills directory as `codebase-design/`. Rename `SKILL.md.disabled` to `SKILL.md` only in the new copy. If the environment supports the original interface configuration, you can also restore `agents/openai.yaml.disabled` as `agents/openai.yaml`. Verify references and invocation settings, and document where the skill applies. The sections of the original skill that cover existing tools can optionally use `prefer-proven-tools` if installed.

## Source and license

This archive adapts Matt Pocock's [codebase-design](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design). We rewrote the guidance on module boundaries and interface alternatives, removed the requirement to use a fixed number of agents to explore alternatives, and added our own evaluation and restoration notes. The original copyright notice and [MIT license](LICENSE) accompany this copy.
