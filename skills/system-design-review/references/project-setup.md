# Project setup

Locate the documentation, issue tracker, and development artifacts for this project. Follow the user's choices and existing conventions. Reuse any entry point already provided by the project instructions or an index, and fill gaps only as needed.

## Project documentation

Look for the following information as the work requires it.

- Project goals and scope.
- Architecture, module responsibilities, and dependencies.
- Interface contracts, data conventions, and behavioral constraints.
- Key decisions, trade-offs, and rationale.
- Business rules and technical constraints specific to the project.

Keep the existing structure. Add missing information where it fits. There is no need to reorganize the documentation or create a separate file for each category. If the project has no documentation system, discuss it with the user or set one up within the authorized scope. Start with `docs/` unless another location suits the project better.

## Issue tracking

An issue captures an open problem, the initial approach, known dependencies, and links to relevant material.

Use the existing tracker. If there is none, first suggest the hosting platform's issue tracker, such as GitHub Issues or GitLab Issues. For local projects or hosts without a tracker, offer established third-party tools. Do not create a parallel Markdown task list.

## Development artifacts

- A design card defines requirements, decisions, responsibilities, and completion criteria.
- Append design, development, review, fix, and delivery records to the batch's `STAGE_REPORT.md` in chronological order so the next session can resume work.
- Acceptance cards link long-lived behavior requirements to their tests.

Keep existing locations. If none are defined, the project can choose separate roots for batches and long-lived acceptance cards. For example,

```text
batches/
└── <batch-id>/
    ├── design/
    │   └── <design-id>.md
    └── STAGE_REPORT.md

acceptance/
└── ...
```

## Project instructions

With authorization, add missing entry points and project conventions to `AGENTS.md` or equivalent instructions. Preserve the existing content. Include authoritative documentation, issue tracker and project links, special workflow conventions, and batch and acceptance card locations as needed.

Adapt these example paths and URLs to the project. Omit fields covered by an existing index or irrelevant to this project. A single link can identify both the platform and the project.

```markdown
## Project Documentation

- Documentation root: docs/
- Documentation index: docs/README.md
- Architecture: docs/ARCHITECTURE.md
- Module contracts: docs/MODULE_CONTRACTS.md

## Issue Tracking

- Platform: GitHub Issues
- Project: https://github.com/owner/repository/issues
- Workflow: docs/ISSUE_WORKFLOW.md

## Development Artifacts

- Development batches: docs/development/batches/
- Acceptance cards: docs/acceptance/
```
