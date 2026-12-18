# 能研智助

**面向储能领域的科研学习平台**

在论文原页核对材料参数和实验条件，把摘录整理成复习卡片，再用科研数据复算结果、设计下一轮实验。

[在线体验](https://energy.viyao.cn)　·　[观看演示 · 5 分钟](https://viyao691.github.io/XJTU-energy-learning-platform/)　·　[Web 源码](https://github.com/Viyao691/XJTU-energy-learning-platform/tree/codex/energy-web-handoff-20261015)　·　[安装运行](#快速开始)

[![能研智助操作演示动图，点击观看 5 分钟完整版](docs/github/screenshots/demo-preview.gif)](https://viyao691.github.io/XJTU-energy-learning-platform/)

![能研智助网页版首页](docs/github/screenshots/home-light.jpg)

席铭蔚（西安交通大学）于 2026 年独立开发，负责产品设计、前后端开发、AI 集成与部署。网页版支持浏览公开知识，登录后可使用个人论文库和科研工作区。本仓库的 `main` 分支提供本地运行版本。

## 功能介绍

| 论文研读 | 科研实践 |
| :--- | :--- |
| ![论文原页与研读报告并排显示](docs/github/screenshots/reader.png) | ![科研数据导入与字段核对](docs/github/screenshots/research-data.png) |
| 对照原文读报告，按页码核对回答的出处，也可以逐篇比较研究条件。 | 导入 CSV 或 XLSX，核对单位，运行分析配方，再把计算结果用于研究设计。 |

[完整操作演示](https://viyao691.github.io/XJTU-energy-learning-platform/) · [下载 1080p 视频](https://github.com/Viyao691/XJTU-energy-learning-platform/releases/download/platform-demo-2026-10-11/energy-platform-demo-2026-12-1080p.mp4) · [操作指南](docs/github/WORKFLOWS.md)

<details>
<summary><strong>查找论文、研读原文与循证问答</strong></summary>

### 发现论文，建立自己的资料库

- 接入 **OpenAlex、Crossref、arXiv** 文献搜索，按研究主题发现论文。
- 导入 PDF，查看解析状态，补充书目信息与关键词。
- 使用收藏、已读与未读分栏管理阅读进度，区分全文、摘要与元数据来源。

| 文献搜索 | 论文库 |
| :---: | :---: |
| ![文献搜索](docs/github/screenshots/search.jpg) | ![论文库与阅读状态](docs/github/screenshots/library.png) |

### 对照原文，读懂论文

- **快速理解**：梳理研究问题、方法、核心结果和局限。
- **通俗理解与审稿人速解**：从入门解释与研究评价两个角度阅读。
- **术语、图表与证据核验**：结合原文页码查看概念、实验条件与图表说明。
- PDF 原文与研读报告并排展示，支持笔记；本地部署提供 OCR、版面分析和视觉增强。

| 原文与研读报告 | 专业术语解释 |
| :---: | :---: |
| ![论文研读 · 原文对照](docs/github/screenshots/reader.png) | ![论文研读 · 术语解释](docs/github/screenshots/terms.png) |

### 循证问答与多篇比较

- 向个人论文库提问，查看检索到的原文证据与页码。
- 选择 **2–6 篇论文**，围绕研究问题、材料、方法、结果和局限进行比较。
- 区分原文依据与 AI 归纳，保留继续追问、预览证据及返回原文的入口。

| 论文库问答与引用 | 多篇论文比较 |
| :---: | :---: |
| ![论文库问答 · 回答与原文证据](docs/github/screenshots/qa.png) | ![多篇比较 · 对比矩阵与证据](docs/github/screenshots/compare.png) |

</details>

<details>
<summary><strong>知识卡片、数据分析与实验设计</strong></summary>

### 把阅读变成可以复习的知识

- 从已读论文创建学习包，生成、编辑和排列知识卡片。
- 通过四类自测检查理解，查看解析与薄弱概念。
- 手动记录掌握程度，制定学习计划并安排间隔复习。
- 保留来源快照，支持学习包版本管理与导出。

| 学习中心 | 知识卡片 |
| :---: | :---: |
| ![学习中心 · 学习包管理](docs/github/screenshots/learning.png) | ![知识卡片 · 来源与掌握状态](docs/github/screenshots/learning-cards.png) |

### 从数据走向科研想法与实验设计

- 导入 **CSV / XLSX**，确认工作表、列、单位、缺失值和数据来源。
- 运行固定统计与科研分析配方，查看条件、结果和分析记录。
- 选择论文或数据证据，整理研究问题、假设、证伪条件与可行性。
- 编辑九项实验设计，结合审查提示修改，导出 **Markdown、Word、PPT**；数值分析可导出复现 ZIP。

| 科研数据 | 科研想法 |
| :---: | :---: |
| ![科研数据 · 导入与条件核对](docs/github/screenshots/research-data.png) | ![科研想法 · 假设、证据与缺口](docs/github/screenshots/ideas.png) |

</details>

<details>
<summary><strong>储能技术、研究订阅与校园资讯</strong></summary>

### 建立储能技术与应用的全景认识

- **储能编年史**：覆盖 25 条技术路线，沿历史、材料、论文、企业、政策市场与储能适配六个栏目阅读。
- **储能城市应用**：在八类典型城市能源场景中查看储能角色，切换三种工况理解供需关系。
- 教学图示配合来源说明，帮助连接材料机理、技术演进与能源系统应用。

| 储能编年史 | 储能城市应用 |
| :---: | :---: |
| ![储能编年史 · 技术路线](docs/github/screenshots/chronicle.jpg) | ![储能城市应用 · 教学场景](docs/github/screenshots/city-applications.jpg) |

### 持续追踪研究主题与科研前沿

- 创建研究主题订阅，设置检查周期，查看相关论文与推荐。
- 在科研日报中浏览能源与 AI 前沿资讯，沿来源链接继续阅读。
- 保存主题与检查记录，形成持续关注的研究线索。

| 研究订阅 | 科研日报 |
| :---: | :---: |
| ![研究订阅 · 主题与检查记录](docs/github/screenshots/subscriptions.png) | ![科研日报 · 能源与 AI 前沿](docs/github/screenshots/daily.png) |

### 发现校园机会，准备科研创新竞赛

- 整理 **西安交通大学公开校园资讯**，按类别查看学术、科研、升学与竞赛信息。
- 查看资讯来源与公开链接，关注相关机会。
- 在科研创新竞赛工作区整理项目论证、规则来源、时间表、评分检查与答辩准备。

| 校园资讯 | 科研创新竞赛 |
| :---: | :---: |
| ![西安交大校园机会与学术资讯](docs/github/screenshots/campus.png) | ![科研创新竞赛 · 项目论证](docs/github/screenshots/contests.png) |

</details>

## 快速开始

当前分支提供本地版。评估 Web 应用时请使用 [Web 部署与独立体验指南](https://github.com/Viyao691/XJTU-energy-learning-platform/blob/codex/energy-web-handoff-20261015/deploy/web/README.md)，其中包含账号模式、模型选择和论文库问答验证步骤。

### Windows 便携版

[**下载 Windows x64 ZIP · 约 884 MiB**](https://github.com/Viyao691/XJTU-energy-learning-platform/releases/download/v0.1.0-windows-portable/Energy-Research-Copilot-Windows-x64.zip)

1. 下载 Release 中的便携版 ZIP，解压到可写目录。
2. 双击 **`启动储能科研平台.cmd`**。
3. 按启动器提示在浏览器中打开平台。使用期间保持控制台开启。

运行包集成 Python、Node 和运行依赖，默认以 **Mock 演示模式**启动。可在系统设置中配置模型服务和 OCR。

[便携版使用说明](docs/github/PORTABLE.md) · [所有 Releases](https://github.com/Viyao691/XJTU-energy-learning-platform/releases)

### 从源码启动

先安装 Docker Desktop，或 Docker Engine 与 Docker Compose。

```bash
git clone https://github.com/Viyao691/XJTU-energy-learning-platform.git
cd XJTU-energy-learning-platform
```

**Windows · PowerShell**

```powershell
Copy-Item .env.example .env
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start.ps1 -Rebuild
```

**Linux**

```bash
cp .env.example .env
docker compose up -d --build
```

Windows 启动器会选择空闲端口并打印访问地址。Linux 默认访问 `http://localhost:3000`。

[安装、配置与开发说明](docs/github/SETUP.md)

### 环境与依赖

本地源码运行使用 Node.js 24、Python 3.12。容器部署需要 Docker 与 Docker Compose。环境变量模板为 [`.env.example`](.env.example)，后端依赖见 [`backend/requirements.txt`](backend/requirements.txt)，前端依赖及锁定版本见 [`frontend/package.json`](frontend/package.json) 和 [`frontend/package-lock.json`](frontend/package-lock.json)。

复制环境模板为 `.env` 后按需配置模型，Mock 模式可直接体验基础流程。真实模型的 API 密钥由后端读取，`.env` 已通过 `.gitignore` 排除。

## 本地模型与运行方式

- **模型选择**：系统设置提供 18 项供应商选项，也可配置兼容接口或本地 Ollama。
- **语义检索**：使用 Ollama `bge-m3` 建立个人论文库向量索引。
- **文档处理**：支持 OCR、Docling 解析和页面视觉增强。
- **资料管理**：论文、文件和数据库保存在本机，模型密钥由后端管理。

## 开发历史

[早期开发 Git 历史](https://github.com/Viyao691/energy-research-development-history)提供 60 条早期提交的历史包，可按说明下载查看。本仓库保留公开发布及后续提交。

## 技术结构

| 层次 | 技术与职责 |
| --- | --- |
| 界面 | Next.js 15 · React · TypeScript，论文阅读、学习与科研工作区 |
| 服务 | FastAPI · Python 3.12，文献、学习、科研与模型服务 |
| 数据 | SQLite · Alembic · 本地文件存储 |
| 运行 | Docker Compose、Windows x64 便携启动器 |

## 文档与许可

- [便携版使用说明](docs/github/PORTABLE.md) · [源码安装与配置](docs/github/SETUP.md)
- [论文到学习与研究的操作流程](docs/github/WORKFLOWS.md)
- [系统架构](docs/design/ARCHITECTURE.md) · [API 设计](docs/design/API_DESIGN.md) · [数据模型](docs/design/DATA_MODEL.md) · [页面结构](docs/design/PAGE_MAP.md) · [产品需求](docs/design/PRODUCT_REQUIREMENTS.md)
- [测试报告](TEST_REPORT.md) · [部署指南](DEPLOYMENT.md) · [隐私说明](PRIVACY.md)
- [素材来源与许可](docs/github/ASSETS.md) · [MIT License](LICENSE)

MIT 适用于项目代码。摄影、字体、图标及其他第三方素材遵循各自许可，来源与署名记录随项目保留。
