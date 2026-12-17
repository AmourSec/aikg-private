# 部门知识库（内网知识库改造打样）

本仓库是部门知识库的**唯一事实源**（Git 仓库），以 MkDocs 静态站呈现，同时服务 **人** 与 **内网 AI 模型/Agent**。本仓库是按《知识库改造规划》落地的可运行打样；当前通过 GitHub 仓库 + GitHub Pages 预览效果，正式环境将迁移到内网 Git + CI + Nginx。

- **更新前必读**：给人和 AI 的规则入口是 [`docs/guidelines.md`](docs/guidelines.md)（《知识库迭代更新准则（必读）》）；AI 工具快速入口是根目录 [`AGENTS.md`](AGENTS.md)
- 首要规则：**请总是使用 AI 工具更新本知识库**

## 目录结构

```text
docs/
├── index.md                  # 首页（新人入口 + 展示更新准则）
├── guidelines.md             # 知识库迭代更新准则（必读）
├── leaderboard.md            # 排行榜单（与一级目录同级，每日更新）
├── onboarding/               # 新人指南（一级业务目录第一位；每团队一篇）
│   └── equipment-tools-process/ # 装备、工具、流程（当前收录：部门内AI大模型服务接入教程）
├── knowledge/                # 知识资料（原有全部知识内容迁入）
│   ├── 01-getting-started/ ... 12-hardware-basics/
│   └── 99-templates/         # 知识点/ADR/基准模板 + 新人指南/检索文档/简介卡模板
├── business-materials/       # 业务资料（按技术名/项目名设二级目录；每目录有 index.md）
├── insights/                 # 前沿洞察（SOTA模型趋势 / 场景负载洞察 / 技术洞察）
├── patents/                  # 专利技术（标准专利 / 非标准专利）
├── modeling-simulation/      # 建模仿真（负载定义系统 / 负载定义芯片）
└── assets/
    ├── images/               # 图片资源
    ├── javascripts/          # 本地 mermaid 等静态资源
    ├── stylesheets/          # 样式
    └── materials/            # 小体积示例/配套材料（不进入导航；大文件优先用 OneBox 等共享链接）
```

目录名使用英文，站点左侧导航显示中文；各级目录默认折叠、单击展开。站点已移除 GitHub Pages 外链评论、GoatCounter、外部字体等公网依赖，字体与 mermaid 均本地化。

## 本地预览

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/validate_kb.py
mkdocs serve
```

访问 `http://127.0.0.1:8801/`。

## 校验与构建

```bash
python scripts/validate_kb.py      # front matter、作者格式、相对链接、业务资料 index 校验
python scripts/generate_llms_files.py
mkdocs build --strict
```

### 作者信息规则（CI 强制）

所有 Markdown 文档必须有 front matter，且 `authors` 为**非空列表**，每位作者写法为 `姓名(工号)`：半角括号，工号为“首字母 + 8 位数字”，允许多位作者：

```yaml
authors:
  - 张三(z00654321)
  - 李四(l00123456)
```

> 注：存量文档与示例文档当前统一回填为示例作者 `张三(z00654321)`，正式导入时需结合 Git 提交记录 / owner 替换为真实作者。

## 排行榜单每日更新

- `scripts/update_leaderboard.py` 从文档 front matter 汇总贡献榜、最近更新文档，并预留匿名浏览统计快照入口；贡献榜与热门文章均按全部、自然月、半年度、年度统计。
- 匿名浏览量快照路径为 `docs/assets/data/pageviews.json`（可选）：`pages` 用于全部累计，`periods.month` / `periods.half_year` / `periods.year` 分别用于自然月、半年度、年度。
- `.github/workflows/daily-leaderboard.yml` 每日 UTC 01:00（北京时间 09:00）自动更新并提交 `docs/leaderboard.md`。
- 匿名浏览统计服务（自托管、无需登录、按天匿名哈希去重）待后续接入；点赞/评论随统一认证（SSO）延后。

## AI 可读文件

- `AGENTS.md`：AI 工具入口，指向 `docs/guidelines.md`。
- `llms.txt` / `llms-full.txt`：由 `scripts/generate_llms_files.py` 生成的 AI 入口索引与全文上下文；可通过环境变量 `KB_SITE_URL`、`KB_REPO_URL`、`KB_RAW_URL` 配置链接地址。
- 业务资料归档的 `index.md` 检索文档与每篇 Markdown front matter 元数据共同作为 AI 检索入口。

## 发布

- `.github/workflows/validate.yml`：PR / push 时校验规则与严格构建。
- `.github/workflows/deploy-pages.yml`：push 到 `master` 后构建并通过 GitHub Actions 部署 GitHub Pages。
- 正式内网化时：将 Git 远端、CI Runner、Pages URL（`site_url`）替换为内网地址，并改由 Nginx 托管 `site/` 静态产物。
