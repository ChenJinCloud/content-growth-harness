# Content Growth Harness

一套**单一闭环的 AI 内容信任与获客工作区框架（Harness）**。

无论是产品官方动态分发、创始人口播转化，还是 B2B 深度案例与客户痛点获客，底层目标完全一致——**用可验证的真实内容建立信任并转化为有效咨询或增长**。本框架不再把它们割裂成两套系统，而是用 **1 份共享底座 + 1 条 6 步闭环生命线 + 5 个离线契约校验器** 统一起来，每条内容只需在筛选阶段按价值选择加工深度（`quick_adapt` 快道 / `deep_original` 深道）。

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

## 组成

### 1. 六个正交 Skill（`skills/`，兼容同级安装）

| Skill | 阶段 | 核心职责与离线校验器 |
| --- | --- | --- |
| [content-growth-flow](skills/content-growth-flow/SKILL.md) | **总路由** | 串联 6 步单一闭环；`scripts/product_profile.py` |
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

## 快速开始

1. 按 [安装与配置](docs/SETUP.md) 将 `skills/` 下 6 个目录安装为同级 Skill。
2. 复制 `config/brand.example.json` 为 `config/brand.local.json`，填写品牌、配色、信源与发布目标（凭据存外部安全存储）。
3. 校验配置并启动闭环：

```bash
python3 skills/content-growth-flow/scripts/product_profile.py config/brand.local.json
```

> 用 `$content-growth-flow`，按我提供的 `config/brand.local.json` 检查当前信号池、推进指定 `content_id` 或核验闭环回执。

## 多业务虚构示例（零改代码切换）

- [Lumen Chat](config/examples/lumen-chat.json)（偏 `quick_adapt` 产品动态分发）
- [Orbit Studio](config/examples/orbit-studio.json)（多渠道产品分发）
- [Acme Growth Advisory](config/examples/acme-advisory.json)（偏 `deep_original` B2B 咨询建信任与线索闭环）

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
