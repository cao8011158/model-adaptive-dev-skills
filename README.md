# Model-Adaptive Software Development Skills

**English** · [简体中文](README.zh-CN.md)

A software development workflow that adapts as models change. Design cards, stage reports, and acceptance cards connect requirements to implementation and testing, so a new agent can pick up where the last session ended. When you change models, you can audit which instructions still help and which you can simplify.

## Design Principles

1. **Documentation-Driven Development.** Record requirements, decisions, trade-offs, and verification results so the next agent can recover both the current plan and the reasons behind it.
2. **Provide What the Model Needs.** Supply goals, constraints, development preferences, acceptance criteria, and project context the model cannot obtain on its own. Give extra guidance on methods where a specific capability gap warrants it.
3. **Respect Model Autonomy.** Let the model choose how to implement a change and when to call tools within the project's engineering and permission boundaries.
4. **Selective Multi-Agent Collaboration.** Delegate when tasks are independent, parallel work can save time, or a decision benefits from an independent perspective. Weigh those benefits against lost context, duplicated work, and errors passed between agents.
5. **Model-Adaptive Skills.** An instruction that helps one model may add little for another. Record which tasks and models each conclusion covers. Keep guidance worth testing again.
6. **Evidence-Based Skill Optimization.** Use actual review coverage, confirmed defects, and controlled comparisons to recommend changes. The user decides which ones to adopt.

## Workflow

```mermaid
flowchart TD
    A[Discuss the request or check current behavior] -->|Start a design batch| B[Write design cards and start the stage report]
    B --> C[Independent design review]
    C -->|Revise| B
    C -->|Finalize and hand off| D[Implement and test]
    D --> E[Independent batch review and functional acceptance]
    E -->|Fix needed| F[Fix and verify the affected scope]
    F --> E
    E -->|Approved| G[Check the candidate version and delivery authorization]
    G -->|Ready| H[Deliver]
```

You can stop at discussion if you only want to understand current behavior or compare approaches. Once work starts, issues track outstanding work and deferred tests. Three project documents answer different questions.

| Document | What it tells you |
| --- | --- |
| Design card | What problem are we solving, why this approach, and what counts as done? |
| `STAGE_REPORT.md` | Where did the team stop, which version passed which checks, and what is still blocked? |
| Acceptance card | Which behavior must hold over time, which design defines it today, and which tests cover it? |

## Model Adaptation

```mermaid
flowchart TD
    A[Reviews and findings recorded during development] -. evidence .-> C
    B[User invokes skill-audit] --> C[Check the model, task, statistics, and prior experiments]
    C --> D{Is more evidence needed?}
    D -->|No| E[Recommend keeping, adding, simplifying, retiring, or restoring guidance]
    D -->|Yes| F[Explain the goal and cost]
    F -->|User approves| G[Run a controlled comparison]
    F -->|Defer| H[Record open questions and what to monitor]
    G --> E
    E --> I[User decides what to adopt]
```

**R** identifies a review rule. Group the results by the model that produced the work under review. **P** identifies a workflow requirement being evaluated. Compare performance with and without that requirement for the model that carries out the step. A rule with no recorded checks has no observed hit rate.

When you change models, the audit considers relevant archived skills. Changing reasoning effort alone does not trigger routine retesting. See the [audit checklist](skills/skill-audit/references/principles.md), [evaluation guide](skills/skill-audit/references/evaluation.md), and [example of tool guidance by model](skills/prefer-proven-tools/maintenance/compatibility.md).

## Skills

| Skill | Installation | Purpose |
| --- | --- | --- |
| [system-design-review](skills/system-design-review/SKILL.md) | Core | Check current behavior, design a change, arrange independent review, and hand it off. |
| [batch-dev-review](skills/batch-dev-review/SKILL.md) | Core | Implement and test a batch, coordinate independent review and acceptance, and deliver. |
| [skill-audit](skills/skill-audit/SKILL.md) | Core | Evaluate guidance for a particular model when the user requests an audit. |
| [fresh-reader-test](skills/fresh-reader-test/SKILL.md) | Optional | See whether a reader unfamiliar with the documentation can complete a task unaided. |
| [prefer-proven-tools](skills/prefer-proven-tools/SKILL.md) | Optional | Check what an existing tool supports and how to integrate it. |

Three archived skills ship under `skill-audit/archived/` and stay disabled by default. Each includes its tested scope, experiment results, and restoration instructions.

- [codebase-design](skills/skill-audit/archived/codebase-design/CHANGELOG.md) · Interface design and changing requirements
- [improve-codebase-architecture](skills/skill-audit/archived/improve-codebase-architecture/CHANGELOG.md) · Architectural issues and refactoring scope
- [locality-review](skills/skill-audit/archived/locality-review/CHANGELOG.md) · Local operations and performance review

## Installation

Install the three core skills globally to reuse them across projects, or choose a project installation for one repository. Check for existing installations and preserve local customizations.

```sh
# Global installation
npx skills add cao8011158/model-adaptive-dev-skills -g --skill system-design-review batch-dev-review skill-audit

# Project installation, from the project root
npx skills add cao8011158/model-adaptive-dev-skills --skill system-design-review batch-dev-review skill-audit

# Optional skills, installed globally
npx skills add cao8011158/model-adaptive-dev-skills -g --skill fresh-reader-test
npx skills add cao8011158/model-adaptive-dev-skills -g --skill prefer-proven-tools

# Interactive selection
npx skills add cao8011158/model-adaptive-dev-skills -g
```

You can also ask your agent to install the skills.

> Follow the README to install the three core skills globally for my account. Preserve my customizations and check that the skills are discoverable. Explain the two optional skills and wait for my selection before installing either one.

For a local copy, place each selected skill's entire directory in the skills directory supported by your tool. Keep its internal layout intact. The review writer uses Python 3.9 or later and only the standard library.

## Project Setup

Connect each project separately. When the agent first needs project materials, it looks in `AGENTS.md` or equivalent instructions for the documentation, issue tracker, batch directories, and long-lived acceptance cards. Use the [project setup template](skills/system-design-review/references/project-setup.md) to fill gaps. You can keep your current documentation structure.

Use the language preferred by the user or project for design cards, reports, and other deliverables. Keep the review writer's field names and fixed values in English.

## Usage

**Explore an idea**  Use `$system-design-review` to find out whether queued notifications are still sent after a user unsubscribes. Show the evidence and possible approaches first.

**Resume development**  Use `$batch-dev-review` to resume the unsubscribe batch. Check the approved design and latest progress, then finish implementation and review. Hold off on pushing.

**Assess a model change**  Use `$skill-audit` to examine the last month of design and development records. Which instructions are worth retesting on the new model? Start with a read-only assessment and list the evidence and recommendations.

## License

This project uses the [MIT License](LICENSE). Two archived skills include material adapted from Matt Pocock's work. See the source and license notes for [codebase-design](skills/skill-audit/archived/codebase-design/CHANGELOG.md#source-and-license) and [improve-codebase-architecture](skills/skill-audit/archived/improve-codebase-architecture/CHANGELOG.md#source-and-license).
