# 阶段交接契约（单一 `content_id` 闭环链）

每条内容从原始信号到发布复盘，全程共享同一个键 `product_id / content_id / version`（发布回执额外增加 `platform / account_id`），彻底打通 6 个阶段：

| 阶段 | 契约 / 离线校验器 | 强制校验内容 |
| --- | --- | --- |
| 底座配置 | [配置契约](../skills/content-growth-flow/references/profile.md) · `product_profile.py` | 品牌 slug、时区、语言、色板、信源、目标账号、无内联凭据 |
| Step 1–2 信号筛选 | [候选 v2](../skills/content-curation-and-topics/references/contract.md) · `curate.py` | 统一 4 类 `signal_type`、分流 `route`（`quick_adapt` / `deep_original`）、启用信源、视频清单 |
| Step 3–4 创作与打包 | [材料包 v2](../skills/content-adaptation-and-visuals/references/package.md) · `validate_package.py` | 资产 SHA-256、`deep_original` 强制审校门禁（`blocking_issues=0` + 标题摘要）、视觉三审 |
| Step 5 授权发布 | [回执 v2](../skills/content-publishing-and-loop/references/receipt.md) · `check_receipt.py` | 匹配 `package.json`、目标账号身份、明确授权、状态机与公开版本核验 |
| Step 6 线索与复盘回流 | [复盘](../skills/content-publishing-and-loop/references/analytics-review.md) · [线索](../skills/content-publishing-and-loop/references/lead-handoff.md) · `check_loop.py` | 绑定 `receipt.json`、实测指标或 `"missing"`、脱敏线索（拦截 PII）、回写 `01`–`06` 底座动作 |

- 外部信号 `source_id` 必须属于 profile 启用来源；内部客户问题与原创研究可使用保留内部源 `internal-icp` / `internal-research` / `internal-case`。
- 原文快照、机器转写、工作稿、已审阅版本与线上实发版本分别保留；材料修改后必须重算哈希并重新通过 `--ready`。
