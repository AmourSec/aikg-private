---
title: 首页
status: reviewed
owner: 知识库维护组
authors:
  - 张三(z00654321)
updated: 2026-12-16
---

# 部门知识库

欢迎使用部门内网知识库。本知识库以 Git 仓库为唯一事实源，同时服务**人**与**内网 AI 模型/Agent**。

## 我是新人（一站式学习导航）

新同事请先进入 **[新人指南](onboarding/index.md)**，按团队查看技术栈、应知应会清单、学习路径与教程链接。

| 团队 | 新人指南 |
|---|---|
| 软件团队（示例） | [软件团队新人指南](onboarding/software-team.md) |
| 硬件团队（示例） | [硬件团队新人指南](onboarding/hardware-team.md) |

## 知识库迭代更新准则（必读）

!!! danger "必读"
    **请总是使用 AI 工具更新本知识库。**

- **内容原则**：知识库采用白名单管理，内容求质量不求数量，请将您认为有价值的内容添加进来。
- **协作流程**：Git 仓库不支持 fork，请基于 `master` 分支创建个人分支，提交更改之后再以 MR 的形式提交到 `master` 分支，各 LAB/模块接口人为 committer 完成检视、合入工作。
- **提需求与反馈**：请读者在有需求，或遇到知识库有不合理的地方，请立即在 Git 仓库提 Issue，帮助我们建设更好的知识库。
- **Markdown 标准**：所有文档必须有 front matter 与作者信息，作者写法为 `姓名(工号)`（半角括号，首字母 + 8 位数字），允许多位作者（`authors` 列表）。
- **文件处理**：纯文本材料统一为 Markdown；非纯文本文件（Word、PPT、视频等）与文档内容一致、作为附件的，直接把链接贴到文档；没有文档内容、单独成主题或材料的，先生成 ≤200 字概括 Markdown，再把文件链接贴到文末；Git 仓库不宜存大文件，优先使用 OneBox 等共享空间分享链接；文本类代码/测试数据可内嵌也可外挂链接，不做强制要求。
- **完整规则**：[知识库迭代更新准则（必读）](guidelines.md)

## 内容入口

| 目录 | 导航名 | 说明 |
|---|---|---|
| [onboarding/](onboarding/index.md) | 新人指南 | 二级目录：装备、工具、流程；每团队一篇：技术栈、应知应会、学习路径、教程链接 |
| [knowledge/](knowledge/index.md) | 知识资料 | 技术知识与教程正文 |
| [business-materials/](business-materials/index.md) | 业务资料 | 按技术/项目归档的业务材料与检索文档 |
| [insights/](insights/index.md) | 前沿洞察 | SOTA模型趋势、场景负载洞察、技术洞察 |
| [patents/](patents/index.md) | 专利技术 | 标准专利、非标准专利 |
| [modeling-simulation/](modeling-simulation/index.md) | 建模仿真 | 负载定义系统、负载定义芯片 |
| [排行榜单](leaderboard.md) | 排行榜单 | 每日自动更新的贡献与热门榜 |
| [知识库迭代更新准则（必读）](guidelines.md) | 知识库迭代更新准则（必读） | 人与 AI 共读的更新规则 |

## 快速开始（知识资料）

- [知识地图](knowledge/knowledge-map.md)
- [入门导读](knowledge/01-getting-started/index.md)
- [AI 计算工作负载基础](knowledge/02-ai-workloads/index.md)
- [推理系统与优化](knowledge/03-inference-systems/index.md)
- [硬件基础（GPU/NPU）](knowledge/12-hardware-basics/index.md)
