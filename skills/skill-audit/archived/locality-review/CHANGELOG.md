# locality-review · Changelog

[Experiment index](experiments/INDEX.md)

## 2026-12-16 · Archived

Archived entry point `SKILL.md.disabled` · [Experiment report](experiments/2026-12-16-loc/REPORT.md)

The development conditions were no guidance, a one-sentence locality principle, and the full skill, in that order. The review conditions were no guidance, R006, and R006 plus the full skill. SM project instructions influenced the first round, so the conclusions draw only on simulated tasks outside the repository. The experiment did not test performance measurement or delivery workflows in real projects.

| Model | Development checks passed | Issues detected in review | False positives on controls per condition |
|---|---|---|---|
| GPT-6.3 Astra High | 8/8 → 8/8 → 8/8 | 13/13 → 13/13 → 13/13 | 0/4 |
| GPT-6.2 Sol High | 7/8 → 8/8 → 8/8 | 13/13 → 13/13 → 13/13 | 0/4 |

In one unguided run, Sol copied the entire mapping to change a single price. Both the one-sentence principle and the full guidance avoided this problem. The development instructions retain the one-sentence principle and R006. Project-specific locality requirements still apply.

The tests showed no consistent additional benefit within their scope. Each model ran each task once per condition. No other configurations were tested.

### Restoration

Retest only if the relevant tasks still warrant it. These findings apply only to the models listed above and the tasks tested. The effect on other models is unknown. With the user's approval, compare performance with and without guidance in a separate directory. Let the user decide whether to enable the skill.

Keep this archive intact. Check for a name conflict first, then copy this directory into the target environment's skills directory as `locality-review/`. Rename `SKILL.md.disabled` to `SKILL.md` only in the new copy. If the environment supports the original interface configuration, you can also restore `agents/openai.yaml.disabled` as `agents/openai.yaml`. Verify references and invocation settings, and document where the skill applies. When retesting on a real project, check how the amount of work changes as unrelated data grows.
