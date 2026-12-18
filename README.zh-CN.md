# Model-Adaptive Software Development Skills

[English](README.md) · **简体中文**

一套适应模型能力变化的软件开发工作流 Skills。用设计卡、阶段报告和验收卡把需求、实现与验证连起来，让新会话能接着上次的进度工作。模型升级后，可以主动审计哪些指导仍有用、哪些值得精简。

## Design Principles

1. **Documentation-Driven Development · 文档驱动开发**。保存需求、决策、取舍和验证结果，让接手的 Agent 能找到当前结论及其依据。
2. **Provide What the Model Needs · 提供必要信息，补足能力缺口**。优先交代目标、约束、开发偏好、验收标准和模型无法自行获得的项目背景。额外的方法指导应解决明确的能力缺口。
3. **Respect Model Autonomy · 尊重模型自主组织工作的能力**。在权限和工程约束内，让模型决定实现方法和工具调用顺序，减少无益的重复操作。
4. **Selective Multi-Agent Collaboration · 有条件地使用多 Agent**。任务高度独立、并行能节省时间或需要独立判断时，权衡分工收益、交接损失和重复工作。
5. **Model-Adaptive Skills · 让 Skill 适应模型能力的变化**。同一条指导对不同模型的价值可能不同。标明结论适用的任务和模型，保留值得复测的历史指导。
6. **Evidence-Based Skill Optimization · 基于证据优化 Skill**。结合审阅实查、已确认缺陷和对照实验提出调整建议，由使用者决定是否采纳。

## Workflow

```mermaid
flowchart TD
    A[讨论需求或核对现状] -->|决定开始本批设计| B[编写设计卡并开始阶段记录]
    B --> C[独立设计审阅]
    C -->|需修订| B
    C -->|定稿并交接| D[开发与自测]
    D --> E[整批独立审阅与功能验收]
    E -->|需修复| F[修复并验证受影响范围]
    F --> E
    E -->|通过| G[核对候选版本与交付授权]
    G -->|条件满足| H[交付]
```

只想了解现状或比较方案时，可以停在讨论阶段。进入正式工作后，Issue 简要跟踪未完成工作和待补验事项，三类文档各有用途。

| 资料 | 回答的问题 |
| --- | --- |
| 设计卡 | 这次要解决什么，为什么这样选，怎样才算完成？ |
| `STAGE_REPORT.md` | 实际做到了哪一步，哪个版本通过了哪些检查，还有什么阻塞？ |
| 验收卡 | 系统长期应该怎样表现，当前设计依据和对应的测试在哪里？ |

## Model Adaptation

```mermaid
flowchart TD
    A[日常积累审阅和缺陷记录] -.提供证据.-> C
    B[用户主动调用 skill-audit] --> C[核对模型、任务、统计与既有实验]
    C --> D{需要额外验证吗}
    D -->|证据充分| E[提出保留、增加、精简、退役或恢复建议]
    D -->|需要| F[说明目标与成本]
    F -->|用户同意| G[对照实验]
    F -->|暂不测试| H[保留未知及待观察项]
    G --> E
    E --> I[用户决定是否采纳]
```

**R** 表示审阅规则，按被审成果的产出模型统计。**P** 表示需要评估的流程要求，按执行该步骤的模型比较有无指导的表现。没有实查记录时，无法判断规则是否有效。

换模型时，审计也会考虑相关归档。仅调整推理强度不触发常规复测。可查看[检查清单](skills/skill-audit/references/principles.md)、[评估依据](skills/skill-audit/references/evaluation.md)和[按模型区分的工具实验](skills/prefer-proven-tools/maintenance/compatibility.md)。

## Skills

| Skill | 安装 | 用途 |
| --- | --- | --- |
| [system-design-review](skills/system-design-review/SKILL.md) | 核心 | 核对现状、制定设计方案、独立审阅和交接 |
| [batch-dev-review](skills/batch-dev-review/SKILL.md) | 核心 | 实现、自测、整批独立审阅、验收和交付 |
| [skill-audit](skills/skill-audit/SKILL.md) | 核心 | 按用户要求评估指导和模型适用性 |
| [fresh-reader-test](skills/fresh-reader-test/SKILL.md) | 选装 | 让未接触过文档的读者尝试独立完成任务 |
| [prefer-proven-tools](skills/prefer-proven-tools/SKILL.md) | 选装 | 核对成熟工具的能力边界和集成方式 |

以下三份归档放在 `skill-audit/archived/`，默认不启用。每份都保留了适用范围、实验报告和恢复说明。

- [codebase-design](skills/skill-audit/archived/codebase-design/CHANGELOG.md) · 接口设计与追加需求
- [improve-codebase-architecture](skills/skill-audit/archived/improve-codebase-architecture/CHANGELOG.md) · 架构问题与重构范围
- [locality-review](skills/skill-audit/archived/locality-review/CHANGELOG.md) · 局部操作与性能审阅

## Installation

建议全局安装三个核心 Skill。只供一个项目使用时，选择项目级安装即可。执行前检查同名安装，保留已有定制。

```sh
# 全局安装
npx skills add cao8011158/model-adaptive-dev-skills -g --skill system-design-review batch-dev-review skill-audit

# 项目级安装，在目标项目根目录执行
npx skills add cao8011158/model-adaptive-dev-skills --skill system-design-review batch-dev-review skill-audit

# 按需全局选装
npx skills add cao8011158/model-adaptive-dev-skills -g --skill fresh-reader-test
npx skills add cao8011158/model-adaptive-dev-skills -g --skill prefer-proven-tools

# 交互选择
npx skills add cao8011158/model-adaptive-dev-skills -g
```

也可以直接交给 Agent 安装。

> 请按 README 的推荐方式为当前用户全局安装三个核心 Skill，保护已有定制，并验证能否识别。先介绍两个选装 Skill，等我选择后再安装。

使用本地副本时，可将所选 Skill 的完整目录复制到当前工具支持的 Skill 目录，保留其内部结构。审阅记录写入器需要 Python 3.9 或更高版本，仅使用标准库。

## Project Setup

安装后按项目接入。首次需要项目资料时，Agent 会从项目的 `AGENTS.md` 或等效指令定位现有文档、Issue 系统、批次目录和长期验收卡。缺少入口时，按[项目接入模板](skills/system-design-review/references/project-setup.md)补充需要的信息。已有文档可以沿用原来的组织方式。

设计卡、报告和其他交付文档遵循用户或项目的语言偏好。审阅写入器的字段名和固定取值保持英文。

## Usage

**讨论方案**　请用 `$system-design-review` 看看退订后，已排队的通知还会不会发送。先说依据和可选方案。

**接手开发**　请用 `$batch-dev-review` 接手通知退订批次。先核对定稿设计和最新进度，完成剩余开发与审阅，暂不推送。

**评估模型变化**　请用 `$skill-audit` 审计最近一个月的设计和开发记录，看看换模型后哪些指导值得复测。先只读，列出证据和建议。

## 许可证

本项目采用 [MIT 许可证](LICENSE)。两份归档 Skill 包含改编自 Matt Pocock 的内容。原始来源和许可说明见 [codebase-design](skills/skill-audit/archived/codebase-design/CHANGELOG.md#source-and-license) 和 [improve-codebase-architecture](skills/skill-audit/archived/improve-codebase-architecture/CHANGELOG.md#source-and-license)。
