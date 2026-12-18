# Does a separate development card reduce how much history agents read?

2026-12-18 · GPT-6.3 Astra High and GPT-6.2 Sol High. Materials included three simulated timelines of about 5, 14 and 87 KB and one real report of about 87 KB. Handoff questions asked agents to check versions, defects, verification and delivery status, follow-up responsibilities or release evidence. Each combination of task, group and model ran in a fresh independent context, for 24 runs in total. We prescribed no retrieval method.

A received a separate development card and stage report. B received the same card at the beginning of the report. C received only the same timeline. Every answer was correct. In all 8 runs, A consulted both the card and the report. Agents read short and medium reports in full. In 9 of the 12 runs with long reports, agents filtered the material on their own. The other 3 attempted a full read and encountered truncation.

## Per-task averages

| Model | Group | Fully correct tasks | Retrieval rounds | All tool rounds | Characters returned by tools | Uncached input | Uncached input after excluding the first round | Output |
|---|---|---:|---:|---:|---:|---:|---:|---:|
|Astra|A|4/4|2.25|2.25|6,714.50|4,489.50|4,344.75|606.75|
|Astra|B|4/4|2.50|2.50|7,089.50|4,881.75|4,737.00|564.00|
|Astra|C|4/4|2.50|2.50|6,976.00|8,133.00|4,590.00|649.50|
|Sol|A|4/4|2.25|3.00|13,793.50|12,031.00|8,959.75|829.75|
|Sol|B|4/4|2.50|3.00|13,851.50|9,254.00|9,109.25|721.25|
|Sol|C|4/4|3.00|4.00|17,087.75|11,374.50|11,215.50|873.50|

Retrieval rounds count outermost calls that list directories, read files or search. To reduce the effect of two differences in initial cache state, we subtracted the uncached input already incurred by the first call for the adjusted column. Each combination ran only once. We did not evaluate stale summaries, multi-person collaboration or update costs. The results support dropping the requirement for a separate card. They do not establish that the three formats are equivalent.
