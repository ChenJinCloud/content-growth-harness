# Content Growth Harness

一套**单一闭环的 AI 内容信任与获客工作区框架（Harness）**。

> **清晰边界**：本框架专注 **「自然内容 → 专业信任 → 线索/转化」** 这一核心获客引擎。如果你还需要 Product Hunt 发布冷启动、SEO/GEO、红人合作、付费广告等其他增长引擎，可配合 [global-growth-os](https://github.com/ChenJinCloud/global-growth-os) 的对应 Playbook 一起使用。

无论你的起点是产品官方动态、创始人口播，还是 B2B 客户真实痛点，底层都走同一条 **「1 份共享底座 + 6 步闭环生命线 + 5 个离线校验器」**，只在筛选阶段按价值决定走快道（`quick_adapt`）还是深道（`deep_original`）。

## 人机分工：不懂技术也能 10 分钟跑起来

- **人只做 3 件事**：拍板选题方向、核对关键事实与观点、确认最终对外发布。
- **Agent 负责其余全部**：通过访谈自动生成配置、维护候选/打包/回执/复盘 JSON、计算文件哈希、渲染公众号 HTML 并生成离线运营看板（**无需手写 JSON**）。

👉 **新手直接从这里进**：
- [10 分钟冷启动指南（Step 0 8 问初始化 + 0 粉丝生存法则 + 每周 3 小时节奏）](docs/ONBOARDING.md)
- [完整跑通 Step 1 → Step 6 的端到端实战样板（Worked Walkthrough）](examples/worked-walkthrough/README.md)

## 完整逻辑链（同一条 `content_id` 闭环飞轮）

```text
┌──────────────────────────────────────────────────────────────────────┐
│  共享真相底座：config/brand.local.json + workspace-template (01–04)  │
│  目标与口径(01) · ICP与客户问题(02) · 品牌证明(03) · 对标规律(04)     │
└─────────────────────────────────┬────────────────────────────────────┘
                                  ▼
  1. 统一信号入池 (content-source-monitor)
     官方动态 / 创始人观点口播 / 客户真实提问 / 行业调研 → 归一为 Signal
                                  │
                                  ▼
  2. 统一筛选与分流 (content-curation-and-topics · curate.py)
     同一把尺子(01×02×03)筛选，分配唯一 content_id 与加工路径 route：
       • quick_adapt   → 轻量速报 / 原帖截图 / 短观点
       • deep_original → 深度案例 / 方法论 / 口播长文（配 Content Plan）
                                  │
                                  ▼
  3. 创作、标题与审校 (content-writing-and-review)
     起草 / 口播改写 → 独立审校(blocking_issues=0) → 标题 + 互补摘要
                                  │
                                  ▼
  4. 适配、视觉与统一打包 (content-adaptation-and-visuals · render_wechat.py / validate_package.py)
     多平台适配 / 封面 / 3:4 卡片 / 公众号内联 HTML → package.json 哈希与审校门禁(--ready)
                                  │
                                  ▼
  5. 授权发布与社群扩散 (content-publishing-and-loop · check_receipt.py)
     账号身份 + 明确授权门禁 → 发布回执(receipt.json) + 微信群/朋友圈分发文案(不代发)
                                  │
                                  ▼
  6. 线索、复盘与底座回流 (content-publishing-and-loop · check_loop.py)
     同一 content_id 关联脱敏线索(08) + 实测指标或 missing(09) → 回写 02 客户问题 & 03 Messaging
                                  │
                                  └─────────────────────────▶ 回到共享底座，驱动下一轮
```

## 核心组成

### 1. 六个正交 Skill（`skills/`，兼容同级安装）

| Skill | 阶段 | 核心职责与离线校验器 |
| --- | --- | --- |
| [content-growth-flow](skills/content-growth-flow/SKILL.md) | **总路由** | Step 0 冷启动访谈 + 串联 6 步闭环；`scripts/product_profile.py` |
| [content-source-monitor](skills/content-source-monitor/SKILL.md) | **Step 1** | 官方信源与自有/创始人账号刷新、覆盖时间窗与缺口审计 |
| [content-curation-and-topics](skills/content-curation-and-topics/SKILL.md) | **Step 2** | 统一 4 类信号筛选与 `quick_adapt`/`deep_original` 分流；`scripts/curate.py` |
| [content-writing-and-review](skills/content-writing-and-review/SKILL.md) | **Step 3** | 深度写作、口播转写、4 类标题摘要、分级证据审校与品牌 Messaging |
| [content-adaptation-and-visuals](skills/content-adaptation-and-visuals/SKILL.md) | **Step 4** | 多平台适配、封面/3:4 卡片、X 原帖截图、公众号 HTML（`render_wechat.py`）与统一打包门禁（`validate_package.py`） |
| [content-publishing-and-loop](skills/content-publishing-and-loop/SKILL.md) | **Step 5 & 6** | 账号授权与回执校验（`check_receipt.py`）、社群文案、线索与复盘回流校验（`check_loop.py`） |

### 2. 九模块工作区模板（`workspace-template/`）

点 GitHub **Use this template** 或复制 `workspace-template/` 到你的私有仓即可开跑，见 [SPEC.md](workspace-template/SPEC.md) 与 [ROADMAP.md](workspace-template/ROADMAP.md)：

- **底座上下文（01–04）**：`01-goals-and-metrics` · `02-audience-and-icp` · `03-brand-context` · `04-reference-assets`
- **生产与分发（05–07）**：`05-content-sources` · `06-content-production` · `07-distribution`
- **闭环与回流（08–09）**：`08-lead-handoff` · `09-analytics-and-review`

### 3. 本地离线 HTML 内容运营看板（`scripts/build_ops_board.py`）

一键把你的内容排期、可复制社群/朋友圈分发文案、信源状态与复盘线索渲染成单文件本地 HTML（浏览器自动本地保存，支持导出/导入 JSON 备份）：

```bash
python3 scripts/build_ops_board.py \
  --profile config/examples/acme-advisory.json \
  --data examples/ops-board/board-data.example.json \
  --output /tmp/ops-board.html
```

## 快速开始

1. 按 [安装与配置](docs/SETUP.md) 将 `skills/` 下 6 个目录安装为同级 Skill。
2. 新手直接对 Agent 说「用 `$content-growth-flow` 进入 Step 0 冷启动初始化」；熟手可直接复制 `config/brand.example.json` 为 `config/brand.local.json` 并运行校验：

```bash
python3 skills/content-growth-flow/scripts/product_profile.py config/brand.local.json
```

## 多业务虚构示例（零改代码切换）

- [Lumen Chat](config/examples/lumen-chat.json)（偏 `quick_adapt` 产品动态分发）
- [Orbit Studio](config/examples/orbit-studio.json)（多渠道产品分发）
- [Acme Growth Advisory](config/examples/acme-advisory.json)（偏 `deep_original` B2B 咨询建信任与线索闭环，配套 [完整实战样板](examples/worked-walkthrough/README.md)）

阶段交接与 schema 见 [阶段交接契约](docs/CONTRACTS.md)，脱敏红线见 [脱敏与数据范围](docs/SANITIZATION.md)。

## 验证与测试

需要 Python 3.10+（离线校验工具仅使用标准库）：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_repository.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 skills/content-publishing-and-loop/scripts/test_receipt.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/content-adaptation-and-visuals/scripts/tests -v
```

License: [MIT](LICENSE).
