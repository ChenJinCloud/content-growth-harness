# 模式与重组规范（Modes）

本框架把「内容信任与获客」拆成 **上下文层（Workspace 01–09 + Profile JSON）** 与 **5 个正交阶段 Skill**。不同团队按自身瓶颈选择模式，而不是维护多套重复脚本。

## Mode A：`distribution`（官方内容多平台分发）

适用团队：AI 产品、开源项目、高频发布功能的研发团队（已有 X / LinkedIn / GitHub / Blog 官方动态）。

- **最小启用目录**：`03-brand-context/`、`05-content-sources/`、`07-distribution/`。
- **典型节奏**：
  1. `content-source-monitor` 读取真实采集回执与覆盖缺口；
  2. `content-curation-and-topics` 跑 `curate.py` 生成 schema v2 候选批次与独立视频清单；
  3. `content-adaptation-and-visuals` 制作原帖截图、翻译/改写稿、公众号 HTML 与 PNG 看板，跑 `validate_package.py --ready`；
  4. `content-publishing-and-loop` 核对目标账号与授权，跑 `check_receipt.py --before-action` 后执行草稿/排期/发布并回查读者端。

## Mode B：`authority`（深度专业内容建信任与线索获客）

适用团队：B2B 服务、咨询顾问、技术专家、创始人个人 IP（靠真实洞察、案例拆解与客户问答赢得高客单信任）。

- **完整启用目录**：`01-goals-and-metrics/` 至 `09-analytics-and-review/`。
- **典型节奏**：
  1. 每次选题和写作前先锚定 `01` 目标、`02` ICP 与客户真实问题、`03` 品牌证明、`04` 对标规律；
  2. `content-curation-and-topics` 做常青/热点/自有案例平衡的选题评分，并产出单篇论证规划（Content Plan）；
  3. `content-writing-and-review` 产出深度文章或口播改写稿 → 独立审校（区分阻断项与优化项）→ 拟定标题与互补摘要；
  4. `content-adaptation-and-visuals` 生成封面、3:4 图文卡与公众号内联 HTML；
  5. `content-publishing-and-loop` 执行授权发布 + 撰写微信群/朋友圈分发引流文案 + 记录 CTA 与线索交接 + 基于实测数据复盘下一轮选题。

## Mode C：`full-stack`（混合全栈内容增长）

适用团队：既要做产品/创始人高频动态曝光，又要做高信任深度长文与咨询承接的成长型团队。

- 共用一份 `config/brand.local.json`、`01–09` 工作区和统一发布台账；
- 同一批信源中，轻量更新走 Mode A 快链路，高价值客户痛点或深度案例升级进 Mode B 深度写作与线索闭环。
