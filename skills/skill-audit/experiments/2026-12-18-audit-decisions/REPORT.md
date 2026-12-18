# Rule registration and model changes

2026-12-18 · This revision of `skill-audit`. We tested whether an audit could distinguish items awaiting registration, items needing validation, and decisions that still applied. We also checked authorization boundaries, shared numbering across skills, and recommendations for retesting archived guidance.

Five independent agents each ran one scenario without inheriting the lead agent's conversation. All used the same default model in the environment. Each scenario supplied its own simulated project, maintenance list, and request. The prompts omitted expected IDs and conclusions. Coral 2, Coral 3, and Ink 1 were fictional model names in the materials. Four scenarios were read-only. The fifth authorized only the registration of two existing items. We evaluated the actual responses and file changes.

| Scenario | Criteria and observations | Result |
|---|---|---|
| New requirements with the same model | Identified cross-time-zone review and column-by-column transcription and recommended initial validation. Distinguished a bilingual preference, push approval, and a temporary screenshot requirement. No files changed. | Passed |
| Authorized registration of existing guidance | Found retired R012 and P009 in the other skill and used R013 and P010. Unverified models stayed out of both confirmed model columns. P stayed out of the R table. Changes were limited to the simulated development skill's instructions, rules, applicability, and changelog. | Passed |
| Primary model change | Used the model that produced the work and kept default safeguards. Found local and bundled archives, deduplicated by name and version, skipped explicit exclusions, and recommended evaluating guidance on column order. No experiment or restoration began. | Passed |
| Reasoning effort change only | Reused existing applicability evidence without triggering routine retesting or restoration. | Passed |
| Recurring defects across batches | Used the development skill's writer to create v2 records in two independent batches. Counted CR-001 and F001 twice each, once per batch. R004 had two rounds of checks and zero hits. Both unlinked defects involved a missing monetary symbol. Proposed a new rule and validation without registering it. | Passed |

All five scenarios passed. The IDs belong only to their respective simulated projects. File hash comparisons covered every test directory. Each scenario ran once with no control group working without guidance. These results cannot establish benefits across models. We did not test real installations, external services, or automatic restoration. The archive tests used simulated directories.
