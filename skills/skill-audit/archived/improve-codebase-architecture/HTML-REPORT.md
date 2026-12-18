# Visual architecture reports

For a requested HTML report, choose a view that makes the cost of the current design easy to see. A single page with inline CSS and SVG can work offline. Use the project's terminology and the reader's language.

- **Repeated responsibilities** — group callers by the rule they currently repeat. Highlight where the rule would live after the change.
- **Ordering or failure handling** — show the path that fails, including who recovers and what the caller can observe.
- **Coupling** — compare the dependencies affected by the same change in the current and proposed designs.

Label current behavior and proposals separately. Use the same scenario on both sides of a comparison and link to the supporting code or tests. Distinguish measured results from expected benefits. If several candidates compete, explain which one merits attention first and what the trade-off is.
