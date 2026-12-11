---
name: content-publishing-and-loop
description: 阶段 5 · 授权发布、社群分发文案、线索承接与数据复盘：核验平台账号身份与用户授权，校验发布回执（check_receipt.py），撰写微信群/朋友圈分发引流文案，规范记录 CTA 与咨询线索交接，并基于实测数据完成下一轮选题复盘。
---

# Content Publishing & Loop（阶段 5：发布、线索承接与复盘闭环）

把审阅通过的材料包安全推向读者，并把「发布回执 → 社群扩散 → 咨询线索 → 数据复盘」连成完整增长闭环。

## 1. 平台发布与回执核验（所有模式必经门禁）

- **账号与授权硬校验**：任何真实保存草稿、排期、发布或修订动作前，先核验目标账号在 `config/brand.local.json` 的 `publishing_targets` 内且与实际登录身份一致，必须有明确用户授权。
- **离线回执校验命令**：
  ```bash
  python3 skills/content-publishing-and-loop/scripts/check_receipt.py <receipt.json> --profile <brand.local.json> --before-action
  ```
- **平台专项参考**：
  - [发布回执契约 v2](references/receipt.md)
  - [长文平台参考（公众号 / 知乎 / CSDN）](references/article-platforms.md)
  - [公众号定时与排期](references/wechat-scheduling.md)
  - [小红书修订与核查](references/xiaohongshu-revision.md)
  - [观猹等社区平台参考](references/watcha.md)

## 2. 发布后扩散、线索与复盘闭环（Mode B / C 核心增强）

| 闭环动作 | 按需读取 Reference |
| --- | --- |
| 撰写微信群、朋友圈、私信分享的克制分发文案（只起草，不代发） | [社群分发文案规范](references/distribution-copy.md) |
| 设计与记录已授权 CTA、咨询线索登记与渠道归属交接 | [线索承接与交接规范](references/lead-handoff.md) |
| 基于实测阅读、互动与线索数据做证据驱动复盘，反哺下一轮选题 | [内容数据复盘规范](references/analytics-review.md) |

## 安全底线

- 绝不自动代发微信群/朋友圈消息或未经授权对外私信。
- 线索记录必须遵守客户隐私边界：公开仓库与共享示例绝不记录真实客户姓名、微信号、联系方式或私聊截图。
- 数据缺失时明确标注 `missing / uncollected`，不用 0 代表未知，更不基于单篇偶然流量下全局结论。
