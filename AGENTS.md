# AGENTS.md

本仓库是部门内网知识库的**唯一事实源**（Git 仓库）。站点、搜索索引、排行榜等均为派生物。

## 更新前必读

**请总是使用 AI 工具更新本知识库，并先阅读 [`docs/guidelines.md`](docs/guidelines.md)（《知识库迭代更新准则（必读）》）。**

`docs/guidelines.md` 是目录结构、Markdown 标准、文件处理规则与变更流程的唯一规则入口；本文件仅作为 AI 工具的快速指引。

## 快速规则

- **目录结构**：一级目录使用英文、导航显示中文；导航顺序固定为首页 → 排行榜单 → 知识库迭代更新准则（必读）→ 新人指南 → 知识资料 → 业务资料 → 前沿洞察 → 建模仿真 → 专利技术。
- **作者信息**：所有 Markdown 文档都必须有 front matter `authors` 列表，每位作者写法为 `姓名(工号)`，半角括号，工号为首字母 + 8 位数字，例如 `张三(z00654321)`；允许多位作者。
- **业务资料 (`docs/business-materials/`)**：按技术名/项目名设二级目录；每个二级目录必须有 `index.md` 检索文档；纯文本材料统一转 Markdown；独立 PPT/PDF 等二进制材料写 ≤200 字简介卡并附文件链接；材料原件放 `docs/assets/materials/` 或内网对象存储。
- **禁止**：引入外部网络依赖（外部统计脚本、外部字体、外链评论系统等）。

## 更新后必须验证

```bash
python scripts/validate_kb.py
mkdocs build --strict
```

修改规则相关内容时，同步更新 `docs/guidelines.md`、模板（`docs/knowledge/99-templates/`）与本文件。
