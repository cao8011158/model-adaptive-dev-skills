# Specialized design review rules

Use the [current configuration](../maintenance/compatibility.md#current-configuration) to select the rules for this group. Apply the checks below to the actual scope and report problems beyond the checklist as well.

| ID | Review area | What to check |
| --- | --- | --- |
| R007 | Behavioral scenario coverage | Does the design omit any behavior, valid combination, dependency condition, or unresolved branch that could change the outcome under the confirmed requirements? |
| R008 | Effectiveness of acceptance criteria | Can the completion criteria, business boundaries, and observable expectations distinguish correct behavior from a faulty implementation? Add concrete scenarios as needed. |
| R009 | Consistency of interfaces and combined behavior | For work spanning components, check that both sides agree on inputs, outputs, failure semantics, actual dependencies, and the required business outcome when the components work together. |
