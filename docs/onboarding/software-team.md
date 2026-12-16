---
title: 软件团队新人指南（示例）
status: draft
owner: 软件团队
authors:
  - 张三(z00654321)
  - 李四(l00123456)
updated: 2026-12-16
---

# 软件团队新人指南（示例）

> 示例文档：请各团队按实际业务替换内容。

## 团队职责与业务范围

负责推理/训练系统、算子与编译优化、性能分析与平台工具等软件研发工作。

## 涉及的技术栈

- 编程语言：Python、C++、Shell
- AI 系统：vLLM、分布式训练、Kernel/算子优化
- 工具链：性能 Profiling、Benchmark、容器与环境复现

## 应知应会清单

- [ ] 理解 AI 计算负载的基本流程：训练、推理、多模态
- [ ] 了解推理系统核心机制（KV Cache、调度、并行）
- [ ] 掌握性能分析方法与 Benchmark 规范
- [ ] 熟悉知识库目录规范与文档写作要求

## 学习路径

| 阶段 | 内容 | 教程链接 |
|---|---|---|
| 第 1 周 | 入门导读与 AI 基础概念 | [入门导读](../knowledge/01-getting-started/index.md) |
| 第 1 周 | AI 计算工作负载基础 | [AI 计算工作负载基础](../knowledge/02-ai-workloads/index.md) |
| 第 1 月 | 推理系统与优化 | [推理系统与优化](../knowledge/03-inference-systems/index.md)、[vLLM](../knowledge/03-inference-systems/vllm.md) |
| 第 1 月 | Kernel、算子与编译优化 | [Kernel、算子与编译优化](../knowledge/05-kernels-compilers/index.md) |
| 持续 | 性能分析与容量建模 | [性能分析、Benchmark 与容量建模](../knowledge/08-benchmark-capacity/index.md) |

## 上手里程碑与常见问题

- 第 1 周：完成入门导读与基础概念阅读，能说清部门业务与知识库使用方式。
- 第 1 月：完成一个入门级性能分析或复现任务，并沉淀一篇知识文档。

## 联系人 / 文档 owner

- 文档 owner：软件团队（示例）
- 更新时间：2026-12-16
