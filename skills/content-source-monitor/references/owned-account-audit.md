# 自有账号刷新与覆盖审计（Owned Account Audit）

适用于团队需要持续沉淀创始人、合伙人或核心作者的一手帖子、笔记与短视频口播素材（Mode B / Mode C）。

## 1. 配置驱动（零硬编码）

所有待刷新的自有账号必须在 `config/brand.local.json` 的 `sources` 数组中登记（标明 `id`、`platform`、`role: "founder" | "partner" | "author"`、`url`、`enabled`、`transport`）。**禁止在脚本或 Skill 正文中写死具体个人姓名、账号 ID 或 cookie。**

## 2. 刷新与断点续跑原则

- **增量优先**：每次运行先读取本地既有台账的最新条目时间或游标，只拉取增量或显式指定的补采窗口。
- **原始归档保真**：原文、发布时间、原链接、点赞/互动快照与视频转写原稿分开存储，不在采集阶段改写观点。
- **视频转写标记**：自动转写文本必须标注 `transcript_status: unverified`，进入写作前须回听核对专有名词、数字和核心判断。

## 3. 覆盖审计交付物

每轮刷新结束必须输出一份覆盖矩阵：

| `source_id` | 平台 | 角色 | 本次覆盖时间窗 | 新增条数 | 状态 (`ok`/`partial`/`blocked`) | 缺口说明与续跑建议 |
| --- | --- | --- | --- | --- | --- | --- |
| `<id>` | `<platform>` | `<role>` | `<start> ~ <end>` | `<n>` | `<status>` | `<reason>` |
