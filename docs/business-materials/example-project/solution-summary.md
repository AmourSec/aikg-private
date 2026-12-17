---
title: 示例项目方案总结
doc_type: project-record
status: draft
owner: 示例项目组
authors:
  - 张三(z00654321)
updated: 2026-12-16
---

# 示例项目方案总结

## 背景与目标

示例项目用于演示业务资料归档的呈现方式：纯文本材料统一为 Markdown，子材料通过链接引用。

## 总体方案

- 统一以 Markdown 呈现文档正文，便于人和 AI 检索与引用。
- 非纯文本附件（Word、PPT、视频等）直接在文档中贴链接；本示例的小体积示例文件存放于 `docs/assets/materials/`，实际业务材料优先使用 OneBox 等共享空间分享链接，不建议将大文件归档进 Git 仓库。
- 相关子材料：[示例汇报材料 PDF](../../assets/materials/example-project/sample-presentation.pdf)。

## 经验与踩坑

- 经验总结可在项目结项后提炼为知识资料文章，并在此反向链接。
