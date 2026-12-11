# 产品配置契约

每个产品选择一个明确的本地 JSON profile，执行前先运行 `python3 scripts/product_profile.py /path/to/product.local.json`。配置格式为 schema_version=1，交接材料格式为 schema_version=2。

| 字段 | 要求 |
| --- | --- |
| product.id / product.name | 稳定小写 slug / 非空展示名称 |
| timezone / locale | 有效 IANA 时区 / 语言标签 |
| workspace_root | 产品独立工作目录；相对路径按 profile 所在目录解析 |
| sources | id、platform、role、url、enabled、transport；来源 ID 唯一 |
| publishing_targets | platform、account_id、account_name；平台和账号组合唯一 |
| brand | 可选 palette 和 body_font_size；默认中性色与 14px |
| rendering | 可选 viewport_width、viewport_height、dpr；按目标渠道核查 |
| editorial.categories | 可选内容类别列表；默认产品案例、产品更新、创始人观点、行业观点、生态互动、活动 |
| integrations | 当前环境工具提示，由 Agent 判断选择，不自动执行 |

sources.transport 可记录 api、cli、browser、feed、file、manual 或部署环境自有适配方式。配置文件不负责启动集成。原始内容来源必须登记，停用来源不得继续进入本产品候选或材料包。

可选 editorial.wechat_column 记录当前账号已确认的编者说明、原生名片与合集。没有该配置时不套用其他产品的专栏文末。

palette 支持 page_bg、headline、text、accent、accent_dark、card、soft、border、rose、warm，使用六位十六进制色值。body_font_size 为 10–32 的整数，dpr 为 1–4；实际可读性仍需视觉审查。默认参数不是其他产品必须遵循的品牌规范。

不写内联密钥、Cookie 或密码；外部凭据用 credential_ref 一类的引用，按实际集成安全加载。配置中的目标账号须与本次用户授权和平台观察身份分别核对。

候选批次、材料包、回执与回执 authorization 的 product_id 必须匹配当前产品。材料形态单独用 content_format，不能用它替代 product_id。不同产品内容 ID 相同时继续分账。
