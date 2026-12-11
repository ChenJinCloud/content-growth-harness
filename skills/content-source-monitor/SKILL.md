---
name: content-source-monitor
description: 阶段 1 · 信源采集与覆盖核验：监控官方/产品渠道（X、LinkedIn、GitHub、Blog、Changelog）及自有作者/创始人账号（长文、短视频、口播），输出真实采集回执、覆盖时间窗与缺口清单，不篡改原始采集库。
---

# Content Source Monitor（阶段 1：信源与覆盖核验）

负责把**外部官方动态**与**自有作者/创始人素材**安全、可追溯地接入候选池，严格区分“已采集并核验”与“缺口/未采集”。

## 适用范围

1. **官方/产品信源监控（Mode A / C）**：检查 X、LinkedIn、GitHub Releases、Blog、Changelog 等配置在 `config/brand.local.json` 中 `sources` 的真实覆盖与最新时间点；详见 [验收规范](references/acceptance.md) 与 [本地操作参考](references/local-operations.md)。
2. **自有账号与口播素材刷新（Mode B / C）**：刷新配置中登记的创始人/合伙人社媒账号（X、小红书、抖音、短视频转写），支持断点续跑与覆盖核对；详见 [自有账号刷新与审计](references/owned-account-audit.md)。

## 执行原则

- **先验配置**：所有 `source_id` 必须已在 profile 的 `sources` 中登记且 `enabled: true`。
- **只读不改库**：保留原采集器/浏览器导出格式，只读汇总 `product_id`、`source_id`、稳定 `content_id`、原文版本、作者、发布时间与媒体证据。
- **诚实报缺口**：未采集到或登录态失效直接标 `gap / blocked`，绝不用 0 条充当“无更新”，也绝不把机器转写直接当作已核验原话。
- **向下游交接**：将核验后的覆盖清单与信源快照交 [阶段 2 · 筛选与选题](../content-curation-and-topics/SKILL.md)。
