# Bogeyman-s-skills

A collection of practical skills for everyday life, study, and work.

个人精选 Agent Skills 收藏库，保存自主制作与公开渠道中值得收藏的 Skill，便于检索、学习、复用和长期维护。

## 已收录 Skills

### Agent 工作流

| Skill | 用途简介 |
| --- | --- |
| [general-solution-discussion](skills/agent-workflow/general-solution-discussion/) | 适合讨论尚未定型的复杂方案。AI 先梳理目标、约束和关键假设，比较可行路线并给出推荐，自主处理有依据的低风险细节，只在重要分歧需要裁决时向用户提问，最终整理出一致、明确的方案。 |

### 教育与学习

| Skill | 用途简介 |
| --- | --- |
| [challenge-cup-plan-reviewer](skills/education/challenge-cup-plan-reviewer/) | 用于挑战杯创业计划竞赛商业计划书验收，对照官方规则、路演 PPT、项目底稿及证明材料，检查合规性、内容完整性、事实一致性与证据链，生成分级审查报告。 |
| [course-tutor](skills/education/course-tutor/) | 将教师陈旧、零散或难懂的课件重构为清晰、直观的 PDF 教学讲义，梳理知识体系，选用课件原图并绘制辅助示意图，帮助理解概念与公式。 |
| [solved-problem-review-pdf](skills/education/solved-problem-review-pdf/) | 将已解答的作业和习题整理为可直接用于复习的 PDF 讲义，保留原题截图，核查标准解答，汇总知识点、公式与易错点，并绘制辅助解题图。 |

各 Skill 的详细使用说明、来源、许可及测试状态见对应目录和 [Skill 总索引](CATALOG.md)。

## 浏览收藏

- [Skill 总索引](CATALOG.md)：按功能分类查找所有已登记的 Skill，包括仅保存来源链接的条目。
- [来源记录模板](templates/SOURCE.template.md)：收录 Skill 时使用的记录格式。

| 分类 | 用途 |
| --- | --- |
| [软件开发](skills/software-development/) | 代码审查、调试、测试、实施计划 |
| [Agent 工作流](skills/agent-workflow/) | 任务编排、方案讨论、Skill 开发 |
| [写作与文本处理](skills/writing/) | 写作、润色、翻译、简历 |
| [研究与信息检索](skills/research/) | 文献检索、科研分析、信息研究 |
| [教育与学习](skills/education/) | 课程学习、教学、复习 |
| [设计与创作](skills/design/) | 视觉、交互、前端设计 |
| [效率与办公](skills/productivity/) | 办公文档、个人效率 |
| [数据分析](skills/data-analysis/) | 统计、数据处理、可视化 |
| [其他](skills/other/) | 暂时无法归入上述类别的 Skill |

## 仓库结构

```text
Bogeyman-s-skills/
├── README.md
├── CATALOG.md
├── skills/
│   └── <category>/
│       └── <skill-name>/
│           ├── SKILL.md
│           ├── SOURCE.md
│           └── ... 原始资源与依赖
└── templates/
    └── SOURCE.template.md
```

每个 Skill 独立保存。实际文件以其原始结构为准；示例不要求每个 Skill 具有相同的内部文件或目录。

## 收录与维护规则

1. **按功能分类。** 一个 Skill 只放在一个主要类别中，其他特征通过索引标签描述；目录使用清晰的英文名称。
2. **原样保存。** 第三方 Skill 在确认可公开复制和分发后，完整保留原始内容、目录结构、依赖资源、版权声明及适用许可证。不得为统一格式擅自改写原文。所需的上游许可或依赖若位于 Skill 目录之外，也应核查并按许可要求妥善保留或记录；无法满足要求时只登记来源链接。
3. **记录来源。** 使用 [SOURCE 模板](templates/SOURCE.template.md) 记录来源类型、作者、原始路径、上游 Commit 或版本、许可、收录日期及使用评价。若原始目录已有 SOURCE.md，不覆盖它；将收藏记录单独保存在相邻的、不冲突的记录文件中，并在索引注明。
4. **维护索引与首页。** 收录、更新或弃用时同步更新 README 的已收录 Skills 清单和 [CATALOG.md](CATALOG.md)。README 展示 Skill 名称、目录链接与简短用途；总索引记录分类、来源类型、状态和标签，详细来源以对应的记录文件为准。
5. **保留版本历史。** 使用 Git 追踪更新，不建立重复的版本备份目录；独立的二次开发版本另建目录，明确记录与原始 Skill 的关系，并遵守原许可。
6. **谨慎发布与使用。** 不上传密钥、凭证、个人隐私或私有项目机密；外部 Skill 包含脚本、工具调用或其他可执行内容时，在实际使用前检查权限与安全风险。未经验证的内容不得标记为已测试。

## 使用状态

| 状态 | 含义 |
| --- | --- |
| 已收录 | 已完成收录记录，尚未实际测试 |
| 已测试 | 已在明确环境中实际使用并记录结果 |
| 推荐 | 经实际使用，适合长期保留 |
| 已弃用 | 已过时、效果不佳或被替代 |

仅链接条目单独登记，不表示已复制、获得许可或通过测试。

## 版权与许可

本仓库是收藏与索引，不对第三方作品主张所有权，也不授予超出原作者许可证的权利。各 Skill 遵循其对应的许可条款，具体见原始许可文件及来源记录。

授权不明、禁止公开再分发或无法核查完整许可条件的第三方作品仅登记来源链接，不复制其内容。自制 Skill 的对外许可由对应作品单独声明；未明确授权的作品不默认授予额外使用许可。

本仓库不设置覆盖全部 Skill 的统一许可证。
