# 阶段交接契约

每份材料只属于一个 `product_id`（品牌或业务主体 slug）。共享内容键为 `product_id/content_id/version`，发布键增加 `platform/account_id`；同一平台 ID 在不同品牌/产品下分别管理。

| 阶段 | 契约 |
| --- | --- |
| 品牌/产品配置 | [配置契约 v1](../skills/content-growth-flow/references/profile.md) · [模式说明](../skills/content-growth-flow/references/modes.md) |
| 候选批次 | [候选 v2](../skills/content-curation-and-topics/references/contract.md) |
| 材料包 | [材料包 v2](../skills/content-adaptation-and-visuals/references/package.md) |
| 发布回执 | [回执 v2](../skills/content-publishing-and-loop/references/receipt.md) |

候选和材料包的 `source_id` 必须属于 profile 中的启用来源。发布的 `platform`、`account_id` 与 `account_name` 必须匹配该品牌的 `publishing_targets`，同时核查用户授权与实际平台身份。

原文快照、机器转写、工作稿、已审阅版本与线上实发版本分别保留。修改文件后重新计算哈希并审查，不用旧证据放行新材料。`unknown` 和已有排期先回查，修订沿用原平台内容 ID。

v2 使用 `content_format` 表示材料形态，避免与业务产品混淆；profile 通过 `mode`（`distribution` / `authority` / `full-stack`）决定启用哪些工作区模块与阶段 Skill。
