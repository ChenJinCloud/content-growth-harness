# Content Growth Harness

一套可重组的 **AI 内容信任与获客工作区框架（Harness）**：把「业务上下文工作区（01–09）+ 配置驱动的 6 个模块化 Skill + 离线契约校验脚本」整合在一起，让你按当前业务问题灵活组合流程，把真实一手信息稳定转化为专业信任与咨询/转化闭环。

## 为什么整合在一套 Harness 里？

不同团队做内容增长看似差异很大——有的偏「产品官方动态多平台分发」，有的偏「B2B/咨询深度长文建信任获客」——但底层目标完全一致：**用可验证的真实内容增强信任并带来获客**。

本框架用 **1 份配置文件 + 1 个总路由 + 5 个正交阶段原子** 覆盖三种模式，无需维护多套重复系统：

| 模式 (`mode`) | 适用问题 | 启用工作区 | 重组路径 |
| --- | --- | --- | --- |
| **Mode A · `distribution`** | 产品/创始人已有海外或官方动态，需高效筛选、改写、截图并多平台授权分发 | `03` + `05` + `07` | `1. 信源监控 → 2. 候选筛选 → 4. 适配视觉 → 5. 授权发布` |
| **Mode B · `authority`** | B2B/咨询/独立品牌需从客户痛点出发做深度内容、建立信任并承接线索 | `01`–`09` 完整工作区 | `01–04 上下文 → 2. 战略选题 → 3. 深度写作审校 → 4. 适配视觉 → 5. 发布与线索复盘` |
| **Mode C · `full-stack`** | 产品动态分发 + 深度长文获客双轨并行，共用品牌口径、看板与数据台账 | `01`–`09` 完整工作区 | `1 → 2 → 3 → 4 → 5` 全链路 |

```text
[Context Layer]  config/brand.local.json + workspace-template/ (01 目标 → 09 复盘)
                         │
                         ▼
[Router]         skills/content-growth-flow (按 mode & 任务动态重组路径)
                         │
   ┌─────────────────────┼─────────────────────┐
   ▼                     ▼                     ▼
1. content-source-monitor     2. content-curation-and-topics     3. content-writing-and-review
   (官方/自有信源与覆盖核验)      (候选契约筛选 / 选题规划)           (长文写作 / 口播 / 标题 / 审校 / Messaging)
                         │
                         ▼
4. content-adaptation-and-visuals ──▶ 5. content-publishing-and-loop
   (多平台适配 / 封面 / 3:4卡片 / 公众号HTML)   (授权发布 / 回执校验 / 社群文案 / 线索承接 / 复盘)
```

## 组成

### 1. 可重组 Skill 套件（`skills/`）

| Skill | 角色 | 核心职责与脚本 |
| --- | --- | --- |
| [content-growth-flow](skills/content-growth-flow/SKILL.md) | **总路由** | 按 `mode` 编排路径；提供统一配置校验 `scripts/product_profile.py` |
| [content-source-monitor](skills/content-source-monitor/SKILL.md) | **阶段 1** | 官方动态与自有/创始人账号采集覆盖核验与缺口审计 |
| [content-curation-and-topics](skills/content-curation-and-topics/SKILL.md) | **阶段 2** | schema v2 候选批次校验（`scripts/curate.py`）、战略选题评分与单篇论证规划 |
| [content-writing-and-review](skills/content-writing-and-review/SKILL.md) | **阶段 3** | 深度长文写作、口播转写改写、4 类标题摘要、分级证据审校与品牌 Messaging |
| [content-adaptation-and-visuals](skills/content-adaptation-and-visuals/SKILL.md) | **阶段 4** | 多平台适配、文章封面、3:4 社媒卡片、X 原帖截图、公众号内联 HTML 渲染（`render_wechat.py`）与材料包校验（`validate_package.py`） |
| [content-publishing-and-loop](skills/content-publishing-and-loop/SKILL.md) | **阶段 5** | 账号身份与授权门禁、回执校验（`check_receipt.py`）、社群分发文案、线索承接与数据复盘 |

### 2. 九模块工作区模板（`workspace-template/`）

可直接复制到你的私有业务仓中运行（或通过 GitHub **Use this template** 创建），详见 [SPEC.md](workspace-template/SPEC.md) 与 [ROADMAP.md](workspace-template/ROADMAP.md)：

- `01-goals-and-metrics/`（目标与衡量口径） · `02-audience-and-icp/`（用户画像与客户问题） · `03-brand-context/`（品牌证明与边界）
- `04-reference-assets/`（对标拆解） · `05-content-sources/`（信源台账） · `06-content-production/`（选题、规划与 Agent 交接）
- `07-distribution/`（账号与发布记录） · `08-lead-handoff/`（CTA 与线索交接） · `09-analytics-and-review/`（基线与复盘）

## 快速开始

1. 按 [安装与配置](docs/SETUP.md) 将 `skills/` 下 6 个目录安装为同级 Skill。
2. 复制 `config/brand.example.json` 为 `config/brand.local.json`，设定 `mode`、品牌配色、信源与发布目标（凭据存外部安全存储，不写入 JSON）。
3. 校验配置，再让 Agent 按配置推进所需阶段：

```bash
python3 skills/content-growth-flow/scripts/product_profile.py config/brand.local.json
```

> 用 `$content-growth-flow`，按我提供的 `config/brand.local.json` 检查当前内容覆盖、选题进度或待审核材料包。

## 多业务切换示例（虚构）

仓库内置三份虚构业务配置，零改代码即可切换不同模式与品牌：
- [Lumen Chat](config/examples/lumen-chat.json)（Mode A · 产品动态分发）
- [Orbit Studio](config/examples/orbit-studio.json)（Mode A · 多渠道产品分发）
- [Acme Growth Advisory](config/examples/acme-advisory.json)（Mode B · B2B 咨询深度获客与线索承接）

所有阶段交接均遵循 `schema_version=2` 契约，详见 [阶段交接契约](docs/CONTRACTS.md)。

## 验证与测试

需要 Python 3.10+（离线工具仅使用标准库）：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_repository.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 skills/content-publishing-and-loop/scripts/test_receipt.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/content-adaptation-and-visuals/scripts/tests -v
```

## 公开数据边界

本仓库只包含通用框架、可复用 Skill、工作区模板、离线校验工具与虚构配置示例；真实账号映射、业务资料、客户线索、采集数据库与发布回执全部保留在私有工作区。详见 [脱敏与数据范围](docs/SANITIZATION.md)。

License: [MIT](LICENSE).
