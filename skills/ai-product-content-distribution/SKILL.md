---
name: ai-product-content-distribution
description: 按产品配置衔接来源监控、候选筛选、内容制作与授权分发，复用已有批次并核对版本和回执
metadata:
  version: "2.0.0"
---

# AI 产品内容分发总路由

先复述任务的产品、内容范围和动作，再读本次 product profile。每个产品使用独立 profile 和工作目录；产品配置来自用户本地，不能从本 Skill 或其他项目猜测账号与来源。

## 入口

| 请求 | 路由与交付 |
| --- | --- |
| 检查监控或覆盖缺口 | [来源监控](../ai-product-source-monitor/SKILL.md)，只读检查 |
| 采集本轮更新 | 来源监控；复用实际采集器，保留付费预算与逐来源回执 |
| 筛选可分发内容 | [内容筛选](../ai-product-content-curation/SKILL.md)，交候选及独立视频清单 |
| 翻译、截图、图文或视频制作 | [内容制作](../ai-product-content-adaptation/SKILL.md)，交审核材料 |
| 保存草稿、定时、发布、修订 | 已审核材料 → [分发执行](../ai-product-content-publishing/SKILL.md) |
| 完整流程 | 采集 → 筛选 → 制作 → 本次已授权的平台动作 |
| 盘点或续跑 | 先读已有批次，从最早缺失阶段继续 |

## 产品配置

读 [产品配置](references/profile.md)，先运行 `scripts/product_profile.py <profile.json>`。来源、品牌、时区和目标账号以该 profile 为准。未选择产品或产品范围含糊时，先做可独立完成的只读检查，再澄清必要信息。

批次数据契约为 schema_version=2，使用 product_id。采集来源另带 source_id；材料形态使用 content_format。不同产品即使 content_id 相同，也必须分开存储和查账。候选、包、回执及授权的 product_id 保持一致。

## 续跑与状态

按 product_id、content_id、version 关联各阶段；源内容快照与材料版本分别保存。材料改动后重算哈希，重新检查受影响审查。已有合格材料且来源未变时复用；新增渠道只补对应适配。

发布前按 product_id/content_id/version/platform/account_id 查重。已有 scheduled、submitted、published 或 unknown 时先核对平台当前内容；结果未知停止盲目提交。修订沿用原 post_id，保留旧版材料和历史回执。

时间按 profile.timezone 解释，保留有偏移的 ISO 值；“今天”“明天”每次继续时重新换算。采集范围、实际覆盖与检查时间分别记录。未指定窗口时从逐来源最近成功水位开始，无法补回的区间列为缺口。

## 工具和权限

优先目的明确的 CLI、连接器或 API。浏览器由运行环境选择；平台 UI、登录、预览和读者端视觉检查需要实际渲染。安装本仓库不要求指定浏览器、供应商或云平台。Ego Lite 图表导出为可选工具，见排版包参考。

发布目标只从 profile.publishing_targets 和本次用户授权中取得；配置本身不是发帖许可。已有明确授权沿用，不逐篇重复提问；内容、账号或动作变更影响结果时再澄清。

用户原创内容可直接进入制作，不强制进入官方来源池；来源需在本产品 profile 中登记。只有用户要求维护云端文档时才使用当前环境可用的文档工具，并分别核查保存结构与实际预览。

## 汇报

报告真实完成阶段、文件或平台链接、状态和阻塞。采集成功、自动调度和连续运行分别验收；文件生成、材料审查、保存草稿、排期、提交审核、确认公开和视觉审查分别记录。失败保留具体证据，成功提交不因截图失败重发。
