---
name: content-growth-flow
description: 内容信任与获客单一闭环总路由：以统一品牌底座（config/brand.local.json + 01–09 工作区）为起点，驱动同一条 content_id 走完「信号入池 → 筛选分流（quick_adapt / deep_original）→ 创作审校 → 视觉打包 → 授权发布 → 线索复盘并回写底座」6 步飞轮。
---

# Content Growth Flow（单一闭环总路由）

无论内容起于产品更新、创始人观点、口播视频还是客户真实痛点，底层目的完全一致：**用可验证的真实内容增强信任并带来获客**。

本框架不再把「分发」和「获客」拆成两套系统，而是**始终沿同一条 6 步闭环推进**；每条内容在 Step 2 按价值决定加工深度 `route`（`quick_adapt` 轻快出 vs `deep_original` 深度建信任），全程共享同一个 `product_id / content_id / version` 契约链。

## 单一闭环逻辑链

```text
共享底座：config/brand.local.json + 01 目标 + 02 ICP/客户问题 + 03 品牌证明 + 04 对标
   │
   ▼
Step 1 · 统一信号入池     [content-source-monitor](../content-source-monitor/SKILL.md)
   │     官方动态 / 创始人观点口播 / 客户真实提问 / 行业案例 → 归一为同一种 Signal
   ▼
Step 2 · 统一筛选与分流   [content-curation-and-topics](../content-curation-and-topics/SKILL.md)
   │     同一把尺子（01×02×03）筛选并分配 content_id + route：
   │       • quick_adapt   → 轻量速报 / 原帖截图 / 短观点
   │       • deep_original → 深度案例 / 方法论 / 口播长文（写 Content Plan）
   ▼
Step 3 · 创作、标题与审校 [content-writing-and-review](../content-writing-and-review/SKILL.md)
   │     quick_adapt 核对原文+核心观点；deep_original 完整起草→独立审校(blocking=0)→标题+互补摘要
   ▼
Step 4 · 适配、视觉与打包 [content-adaptation-and-visuals](../content-adaptation-and-visuals/SKILL.md)
   │     多平台正文、封面、3:4 卡片、公众号 HTML + validate_package.py --ready 统一放行
   ▼
Step 5 · 授权发布与扩散   [content-publishing-and-loop](../content-publishing-and-loop/SKILL.md)
   │     账号与授权核验（check_receipt.py --before-action）→ 发布回执 + 社群分发文案
   ▼
Step 6 · 线索、复盘与回流 [content-publishing-and-loop](../content-publishing-and-loop/SKILL.md)
   │     同一 content_id 关联线索与实测数据（check_loop.py）→ 回写 02 客户问题 & 03 Messaging
   └─────────────────────────────────────────────────────────────────────────▶ 回到共享底座
```

## 按当前任务直接切入

| 当前想做什么 | 切入入口 |
| --- | --- |
| **我是新人，从 0 初始化整套系统** | 按 [Step 0 冷启动引导](references/onboarding.md) 访谈生成首版配置、极简 `01`–`04` 与前 3 篇选题 |
| 校验品牌配置与工作区范围 | `python3 skills/content-growth-flow/scripts/product_profile.py <brand.local.json>` · [配置契约](references/profile.md) · [路由说明](references/modes.md) |
| 刷新官方/自有信源、核验采集覆盖 | [content-source-monitor](../content-source-monitor/SKILL.md) |
| 统一筛选信号池、决定 `quick_adapt`/`deep_original`、写规划 | [content-curation-and-topics](../content-curation-and-topics/SKILL.md) |
| 深度起草、口播改写、标题摘要、证据审校、提炼 Messaging | [content-writing-and-review](../content-writing-and-review/SKILL.md) |
| 多平台适配、封面/卡片、公众号 HTML 渲染与 `package.json` 校验 | [content-adaptation-and-visuals](../content-adaptation-and-visuals/SKILL.md) |
| 授权发布与回执校验、社群文案、线索承接、数据复盘与底座回写 | [content-publishing-and-loop](../content-publishing-and-loop/SKILL.md) |
