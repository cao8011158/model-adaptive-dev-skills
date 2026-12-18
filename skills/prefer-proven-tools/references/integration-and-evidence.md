# Integrating proven tools and evaluating evidence

## Verify the integration before judging the tool

1. Identify the required capability, the limits on valid inputs, and the meaning of the output. Distinguish responsibilities such as resolving a target, transforming a result, recording its source, persisting it, and scheduling invalidation.
2. Check the official documentation, API, defaults, and configuration for the version in use. Verify that project context and inputs are complete. If necessary, call the tool directly with a minimal example before running the entire custom workflow.
3. Trace raw output to the actual consumer. Check whether the integration drops results, maps them incorrectly, falls back too aggressively, overrides results without evidence, or repeats an inference after the tool has already supplied an answer.
4. Fix errors in your own inputs, calls, configuration, and handling of results first. Missing source files, incorrect paths, results lost in an adapter, and calls to the wrong API provide no evidence that the tool is unreliable.
5. If the tool has yet to provide a definite answer, preserve that uncertainty and investigate why. Distinguish a missing answer from a wrong one. Neither alone justifies dismissing an entire capability.

## Evidence for rejecting or replacing an output

Limit a challenge to the specific version, input, output, and contract. Provide one of the following verifiable forms of evidence and explain how it demonstrates the problem.

- A minimal reproducible example shows that the output violates an explicit specification, an independently verifiable fact, or the task contract.
- An officially confirmed defect or limitation directly matches the current case.
- Runtime evidence, an independent trusted benchmark, or raw data clearly contradicts the output. Verify that the test environments and inputs match.

None of the following establishes that the tool is wrong.

- Its output differs from an unverified custom implementation.
- It supplies no proof of completeness beyond its contract.
- It returns an unknown result or several valid candidates.
- A result is missing after adaptation.
- A call times out before returning a result.

When you find a discrepancy, preserve the original input, tool output, your transformations, and the basis for the expected result. Locate the source of the discrepancy before assuming your own implementation is correct. If evidence is insufficient, mark the issue for investigation and leave the tool's result in place.

## Scope of custom code

- Write only the integration you need where possible. This may include format adapters, business workflows, persistence of graph relationships, provenance tracking, incremental invalidation, user interfaces, and domain logic outside the tool's responsibilities.
- Distinguish additional recordkeeping from recalculation. Recording who supplied an argument or which changes trigger a new lookup does not itself require a separate argument resolver.
- When the tool provides the required capability, consume its result directly. Avoid a default production flow that runs the tool's inference, repeats it in custom code, then gives the custom result the final say.
- Limit additions to cases where evidence confirms a gap, an explicit requirement exceeds the tool's contract, or the user explicitly requests an alternative implementation. Record the existing capability, specific gap, smallest necessary addition, and verification evidence. Keep paths that the tool already handles correctly.
- Use independent tests, specification checks, or another tool for targeted verification. Run duplicate calculations in routine production only when the task requires them and you have documented why. Avoid maintaining a second core system by default.
- Keep necessary input validation, security boundaries, business constraints, and completeness indicators even when you trust the tool by default. Follow existing permissions and the applicable development workflow. This skill adds no approval requirements.

## Order of performance checks

First check for reimplementation of capabilities the tool already provides. Then check the integration and its consumers for repeated calls or repeated decisions about which result to use.

## Example · Resolving code references and building a graph

Suppose Jedi infers from the caller's `run(execute)` that the callee's parameter `handler` refers to `execute`. Use that result to create the graph relationship and record any necessary provenance and update dependencies. Keep the target even if your own code has no separate proof. Avoid traversing every candidate again by default. If the tool returns an unknown target or several candidates, preserve that meaning. Investigate integration errors or specific capability gaps when a concrete counterexample arises.

## Handoff

Briefly explain what you reused, what your own code handles, and whether any gap is confirmed. Give supporting evidence. Distinguish confirmed defects, integration errors, and open questions. A short explanation is enough for a simple task. Avoid adding reports or checklists by default.
