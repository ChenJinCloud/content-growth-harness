---
name: content-growth-flow
description: 内容信任与获客工作区总路由：按业务配置（config/brand.local.json）和当前问题，动态重组产品动态分发（Mode A: distribution）、深度原创获客（Mode B: authority）或混合全栈（Mode C: full-stack）路径，编排信源、选题、写作审校、视觉适配与授权发布闭环。
---

# Content Growth Flow（总路由）

核心目标：**用可验证的真实内容建立信任并带来转化或线索**。不同业务不需要从零写两套系统——通过一份配置 `config/brand.local.json` 与 5 个正交阶段原子，按当前问题动态重组路径。

## 1. 模式重组表（按业务问题选择路径）

详细模式切换与交接门禁见 [模式与重组说明](references/modes.md)。

| 模式 (`mode`) | 解决的核心问题 | 启用的工作区模块 | 编排路径 |
| --- | --- | --- | --- |
| **`distribution`（Mode A）** | 产品/创始人有持续官方动态与海外原帖，需稳定筛选、改写、截图并授权分发到多平台 | `03` + `05` + `07` | [1. 信源监控](../content-source-monitor/SKILL.md) → [2. 筛选选题](../content-curation-and-topics/SKILL.md) → [4. 适配视觉](../content-adaptation-and-visuals/SKILL.md) → [5. 发布闭环](../content-publishing-and-loop/SKILL.md) |
| **`authority`（Mode B）** | B2B/咨询/个人品牌需通过深度案例、客户痛点与实操文章建立专业信任并承接线索 | `01`–`09` 完整工作区 | 读 `01–04` 业务上下文 → [2. 筛选选题](../content-curation-and-topics/SKILL.md) → [3. 写作审校](../content-writing-and-review/SKILL.md) → [4. 适配视觉](../content-adaptation-and-visuals/SKILL.md) → [5. 发布闭环](../content-publishing-and-loop/SKILL.md) |
| **`full-stack`（Mode C）** | 既做官方产品动态分发，又做深度长文建信任获客，共用品牌口径、看板与复盘账本 | `01`–`09` 完整工作区 | 完整串行 `1 → 2 → 3 → 4 → 5` |

## 2. 按单次意图直接跳转

| 用户当前请求 | 路由目标 |
| --- | --- |
| 校验或切换品牌/产品配置 | 运行 `python3 skills/content-growth-flow/scripts/product_profile.py <profile.json>`，规范见 [配置契约](references/profile.md) |
| 检查采集覆盖、刷新自有/官方账号 | [content-source-monitor](../content-source-monitor/SKILL.md) |
| 筛选候选池、挑选题、做单篇大纲规划 | [content-curation-and-topics](../content-curation-and-topics/SKILL.md) |
| 深度写作、口播转长文、起标题摘要、内容审校、打磨品牌 Messaging | [content-writing-and-review](../content-writing-and-review/SKILL.md) |
| 多平台版本适配、文章封面、3:4 社媒卡片、公众号 HTML 与 PNG 看板 | [content-adaptation-and-visuals](../content-adaptation-and-visuals/SKILL.md) |
| 授权草稿/发布/排期/修订、社群分发文案、线索承接、数据复盘 | [content-publishing-and-loop](../content-publishing-and-loop/SKILL.md) |

## 3. 跨阶段铁律

1. **先校验 Profile 再执行**：每个产物必须带 `product_id` 与有效 `source_id`，禁止跨品牌混用账号、色板或素材。
2. **证据边界不越线**：原始信源、机器转写、工作稿、已审阅版本与线上实发版本严格分离；草稿绝不等于已批准，缺少数据标 `unknown/missing`，绝不编造案例或转化数字。
3. **发布与线索承接必须授权**：安装与校验脚本默认只读；任何真实平台发帖、改稿或对外发送必须拿到明确用户授权并留存回执。
