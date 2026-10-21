# 阶段交接契约

每份材料只属于一个 product_id。共享内容键为 product_id/content_id/version，发布键增加 platform/account_id；同一平台 ID 在不同产品下分别管理。

| 阶段 | 契约 |
| --- | --- |
| 候选批次 | [候选 v2](../skills/ai-product-content-curation/references/contract.md) |
| 材料包 | [材料包 v2](../skills/ai-product-content-adaptation/references/package.md) |
| 发布回执 | [回执 v2](../skills/ai-product-content-publishing/references/receipt.md) |

候选和材料包的 source_id 必须属于 profile 中的启用来源。发布的 platform、account_id 与 account_name 必须匹配该产品的 publishing_targets，同时核查用户授权与实际平台身份。

原文快照、制作版本与公开版本分别保留。修改文件后重新计算哈希并审查，不用旧证据放行新材料。unknown 和已有排期先回查，修订沿用原平台内容 ID。

v2 使用 content_format 表示材料形态，避免与业务产品混淆。旧格式需先离线明确补充 product_id/source_id、重命名形态字段并核查账号范围；不静默改写已有业务账本。
