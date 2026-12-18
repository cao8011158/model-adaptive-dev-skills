# Ownership, reopening earlier batches, and human intervention

## Establish the cause before acting

Record and route problems according to section 4 of the [main skill](../SKILL.md). Distinguish where the problem surfaced, where it originated, and who owns it. Determine whether it comes from earlier code, our integration, the dependency itself, or an environment failure. The current step covers the work already authorized. Limit investigation to focused read-only diagnosis when ownership or the dependency's importance is unclear.

Use [fixes and human intervention](../SKILL.md#4-fixes-and-human-intervention) to decide whether work can continue. Immediately pause affected automatic fixes, merges, and dependent work and ask the user to decide if a fix exceeds authorization, requires changing confirmed requirements, contracts, or architectural decisions, poses irreversible risks such as data loss, or has entered a cycle of ineffective attempts. Unaffected authorized work may continue. Project severity levels describe impact but cannot determine a pause on their own. Never deliver with unresolved blocking defects.

## What reopening an earlier batch means

- Link the current finding to the batch that owns the original problem. Mark that batch as under repair again. Invalidate downstream acceptance that depends on it or mark it for verification again. Stop reporting that dependency as approved.
- If the earlier batch has merged, normally submit a fix from the currently authorized baseline. Without explicit user approval, do not overwrite code from an outdated workspace, reset, roll back, or undo later work.
- Run the original counterexample and relevant targeted regression tests first, then obtain independent review. Once it passes, recheck affected downstream behavior. Avoid rerunning unrelated historical tests indiscriminately.
- Preserve the original batch history. Record the current sequence of fixes and review rounds according to section 3 of the main skill.
- Independent parallel work may proceed within authorization. Never use parallel work to bypass a pause or merge work that depends on an unresolved problem.

## Identify core dependencies

Use the task contract to assess a dependency. Package size, call frequency, and ease of repair are poor proxies. A component is usually core if it ensures essential correctness, provides a primary product capability, handles persistence or transactions, defines data or index formats, establishes critical version identity, or would change architecture or key semantics if replaced. Routine conversion helpers, report formatting tools, and interchangeable development conveniences are usually peripheral. Check actual usage.

Use the locked version and a minimal reproduction to rule out caller, configuration, and integration mistakes on our side. Treat our integration mistakes as defects in our own system. For upstream defects or missing capabilities, check authorization, design, and risks against the proposed remedy. An ordinary installation failure alone does not require changing packages.

When replacing a dependency, describe the impact on functionality, compatibility, results, maintenance, licensing, costs, network access, and data leaving the environment. Perform adequate targeted verification. Security boundaries and paid-operation permissions apply equally to peripheral dependencies.

## Track failed fixes by finding

After verification, the lead agent determines and records the result for each finding ID. In a new development recheck, if any finding has `failures` of 2 or more, record `intervention: true` and a `reason`. The script only checks these decisions for consistency. It cannot judge the situation, change the values, or pause work. Review rounds provide traceability. There is no round limit for the batch as a whole.

1. Initial discovery does not count as a failed fix. Count one failure when verification shows an actual attempt at fixing that problem left it unresolved. Count repeated checks of the same attempt only once. Keep the result pending when evidence is insufficient or the environment blocks verification. Leave the count unchanged. After two consecutive failed fixes, immediately pause automatic fixes for that problem, ask the user to decide, and block dependent delivery.
2. Reset the consecutive failure count to zero after confirmed resolution. If a resolved problem recurs, link its original ID and prior fixes and assess whether attempts are repeating. Recurrence alone does not count as two failures. Ask the user to decide as soon as evidence shows a cycle of ineffective fixes, even before two failures.
3. Give distinct new problems separate IDs and counts even if they match the same rule. Carry the same problem's history across issues, changes of assignee, and resumed sessions.

## Human intervention report

State where work stopped, who owns the problem, the evidence, impact, and remaining uncertainties. Give the recommended approach and any necessary alternatives, the exact scope of changes, expected verification, and cost. End with one clear decision question. Name the specific rule in this skill that triggered intervention. A generic statement that authorization is required is insufficient.

Quote and retain any user decision that already clearly covers the problem. Act within that authorization. Append new decisions to the history and preserve earlier failures and evidence.

## Ownership and authority to fix

The agent who discovers a problem reports the trigger, expected and actual behavior, evidence, impact, and handling status to the lead agent. The lead agent uses [time of discovery](reporting.md#independent-review-summary) to decide whether to record progress or register a defect. Identify the offending source condition, proposed fix, and safeguards to retain. Mark the problem as pending verification if the root cause or basis remains unclear. Before editing, record the discovery batch, owning step and batch, whether this round introduced the problem, who owns the code or dependency, and whether it is core.

When a test triggers a rejection in the affected code, the developer first traces the real entry point to the rejecting condition. Record the current rule, permission, state invariant, or genuinely missing required fact that justifies the rejection. Then assess its correctness. Check the basis even for expected rejections. If an unsupported restriction blocks a valid input, correct the general path that rejects it. Verify the original counterexample, valid variants that distinguish the fix from a special case, and controls with clear grounds for rejection. Independent review checks those grounds, the actual call chain, and the verification results.

- Verify suspicions first. Missing dependencies, timeouts, and test environment failures alone cannot establish an implementation defect.
- Fix defects within the current scope under existing authority unless human intervention is required. For an earlier batch, first reopen the original problem for repair and acceptance, pause affected downstream work, and repeat verification after the fix.
- For system code outside the current step, perform limited read-only diagnosis, describe the scope and proposed approach, and wait for the user's decision before expanding edits.

The same person or agent may continue diagnosis and repair within authorization. If a handoff is necessary, retain the verified root cause, original counterexample, required behavior, and affected scope. Label unverified suspicions, environmental blockers, and nonblocking suggestions separately. Never turn a problem into a pass by weakening assertions, downgrading it, or deferring it unilaterally. Preserve the current candidate and unaffected work when a human decision is needed.
