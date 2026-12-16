---
title: 知识库迭代更新准则（必读）
doc_type: guideline
status: reviewed
owner: 知识库维护组
authors:
  - 张三(z00654321)
updated: 2026-12-16
---

# 知识库迭代更新准则（必读）

!!! important "首要规则"
    **请总是使用 AI 工具更新本知识库。**

    AI 工具在更新前应先阅读本准则与根目录 `AGENTS.md`，更新后按“变更流程”执行校验。

!!! note "内容原则"
    知识库采用白名单管理，内容求质量不求数量，请将您认为有价值的内容添加进来。

本准则面向**人**与 **AI**，是知识库目录结构、文档写作与文件处理的唯一规则入口。规则新增或修改同样走 MR 评审，并同步更新 CI 校验与模板。

## 1. 目录结构约束

### 1.1 一级目录（按导航顺序，目录英文，导航中文）

| 英文目录 / 文件 | 导航名 | 用途 |
|---|---|---|
| `docs/index.md` | 首页 | 站点首页：新人入口、内容入口与更新准则展示 |
| `docs/leaderboard.md` | 排行榜单 | 与一级目录同级，每日自动更新；排在首页之后 |
| `docs/guidelines.md` | 知识库迭代更新准则（必读） | 本文件；排在排行榜单之后 |
| `docs/onboarding/` | 新人指南 | 二级目录：`equipment-tools-process/`（装备、工具、流程）；每个团队一篇 Markdown：技术栈、应知应会、学习路径、教程链接；一级业务目录第一位 |
| `docs/knowledge/` | 知识资料 | 技术知识与教程正文；保留原编号子目录 |
| `docs/business-materials/` | 业务资料 | 按技术名或项目名设二级目录，归档业务材料 |
| `docs/insights/` | 前沿洞察 | 二级目录：SOTA模型趋势及架构研究、新场景应用与计算负载输入洞察、技术洞察 |
| `docs/patents/` | 专利技术 | 二级目录：标准专利、非标准专利 |
| `docs/modeling-simulation/` | 建模仿真 | 二级目录：负载定义系统、负载定义芯片 |

- 一级目录统一使用英文目录名，站点导航显示中文标题。
- 新人指南（`onboarding/`）下固定二级目录：`equipment-tools-process/`（装备、工具、流程），当前收录《部门内AI大模型服务接入教程》。
- 导航顺序固定为：**首页 → 排行榜单 → 知识库迭代更新准则（必读）→ 新人指南 → 知识资料 → 业务资料 → 前沿洞察 → 专利技术 → 建模仿真**。
- 左侧大纲导航每一级目录默认折叠，单击展开/收起。

### 1.2 业务资料（`business-materials/`）目录规则

- 二级目录按**技术名称或项目名称**划分，具体分类口径由各团队讨论确定。
- 每个二级目录必须包含一篇 `index.md` 作为**检索文档**：列出该目录下每条内容的一句话介绍与跳转链接，链接指向同级目录下的 Markdown 文档。
- 纯文本材料（HTML、Markdown 及其他纯文本格式）一律转为 Markdown 文档呈现，放在同级目录；正文内可链接 PDF、PPT、代码等子材料。
- 单独的 PPT 等二进制材料（不是其他文字材料的附件）：在同级目录创建一篇 Markdown 简介文档，用 **200 字以内**概括文件内容，文末附文件链接。
- 代码、测试数据等优先存内网 Git 或对象存储，在 Markdown/检索文档中给出链接，不直接塞进文档树。

### 1.3 材料文件存放

- PPT、PDF 等二进制材料统一存放在 `docs/assets/materials/<项目或技术名>/`，不进入导航。
- 文件名应能自描述；Markdown 中通过相对链接引用，例如 `../../assets/materials/example-project/sample-presentation.pdf`。

## 2. Markdown 文档标准

### 2.1 必填元数据（front matter）

每篇 Markdown 文档都必须包含 front matter，至少包含：

```yaml
---
title: 文档标题
doc_type: guide          # 可选值：guide / reference / template / project-record / ... 
status: draft            # draft / reviewing / active / stale / archived
owner: 某团队或负责人
authors:
  - 张三(z00654321)
updated: 2026-12-16
---
```

### 2.2 作者信息（强制）

- 标准写法：**`姓名(工号)`**，例如 `张三(z00654321)`。
- 括号必须是**半角** `()`。
- 工号格式：**首字母 + 8 位数字**（如 `z00654321`）。
- **允许多位作者**：统一使用 `authors` 列表，不要使用 `author` 字段；每位作者都必须符合标准写法：

```yaml
authors:
  - 张三(z00654321)
  - 李四(l00123456)
```

- CI 会用正则校验作者格式，不符合时阻断合并。

### 2.3 写作约定

- 每篇文档只有一个一级标题（H1），与 `title` 保持一致。
- 内部链接使用相对路径；图片等资源放在 `docs/assets/` 下并使用相对路径引用。
- 重要结论标明来源；性能结论保留 workload、精度、硬件、软件版本等上下文。
- 草稿不要进入已验证结论；过期文档应归档或在 front matter 标注。

## 3. 各类格式文件处理规则

| 材料类型 | 处理方式 |
|---|---|
| Markdown / 纯文本 | 直接作为 Markdown 文档放入对应目录 |
| HTML 等纯文本材料 | 转为 Markdown 文档后存放 |
| Word / PPT / PDF | 原件放 `docs/assets/materials/` 或对象存储；正文用 Markdown 提炼/摘要并链接原件 |
| 单独的 PPT 等 | 写一篇 ≤200 字的 Markdown 简介文档 + 文末文件链接 |
| 代码 / 测试数据 | 存放内网 Git 或对象存储，文档中给链接 |
| 派生文本（PDF/PPT 解析） | 由 CI 生成，不人工编辑，不作为权威源 |

## 4. 变更流程

1. 使用 AI 工具或手工修改对应目录的 Markdown。
2. 本地运行校验：`python scripts/validate_kb.py` 与 `mkdocs build --strict`。
3. **分支与 MR**：Git 仓库不支持 fork，请基于 `master` 分支创建个人分支，提交更改之后再以 MR 的形式提交到 `master` 分支，各 LAB/模块接口人为 committer 完成检视、合入工作；合并后由 CI 自动构建站点。
4. 规则新增/修改：同步更新本文件、模板与 CI 校验。
5. **提需求**：可以向知识库提需求，方法是在 Git 仓库中提交 Issue，说明背景、需求内容与期望结果，由维护者跟进处理。读者有需求或遇到知识库有不合理的地方，请立即在 Git 仓库提 Issue，帮助我们建设更好的知识库。
