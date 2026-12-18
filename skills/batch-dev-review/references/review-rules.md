# Code review rules

Use the [current configuration](../maintenance/compatibility.md#current-configuration) to select rules for this group. Apply the table to the actual scope. Report problems outside the list as well.

| ID | Check | What to verify when applicable |
|---|---|---|
| R001 | Special cases for examples | When the implementation promises general behavior, try another valid input. Check for logic that accepts only test values, names, or types. |
| R002 | Unjustified rejection of valid inputs | For new or changed admission checks, verify the grounds for rejection and the full range of valid inputs. Check whether a fix merely expanded an allowlist or moved an equivalent restriction. For disputed boundaries, see the [Shield and exhaustion examples](rejection-examples.md). |
| R003 | Duplicate implementation | When integrating or migrating an existing capability, look for duplicate calculations, updates, or decision logic. |
| R004 | Actions outside module authority | When modules share responsibilities, verify who may compute, decide, write, and apply results. |
| R005 | Weakened assertions that hide defects | When tests change, check whether relaxed expectations or deleted assertions allow behavior that violates requirements. |
| R006 | Unrelated data in routine operations | For queries, validation, or updates, hold the target fixed and increase unrelated data. Check whether scanning, copying, parsing, or computation grows. |
| R010 | Retired paths still in use | After refactoring or migration, check whether real callers still take the old path. Look for both paths taking effect or recording the same change twice. |
| R011 | Claims of real integration based on test doubles | When someone reports successful integration or real side effects, verify that execution reached the real dependencies and corresponding paths. Using test doubles is fine in itself. |
| R012 | Hidden failures or disabled features | In exception handling, fallbacks, or fixes, check for problems concealed by disabling functionality, swallowing exceptions, falsely reporting success, or always returning `UNKNOWN`. |
| R013 | Incorrect test oracle | When an older implementation, snapshot, or reference function generates expectations, check it against confirmed behavior to avoid enshrining an old defect as the expected result. |
| R014 | Internal capability missing from the public path | When adding or replacing an internal capability, verify that the real public entry point calls it and downstream code uses the result. |
