---
name: ai-product-content-curation
description: 按产品配置筛选官方与创始人内容，维护可追溯候选池和独立视频清单，不提前分配发布账号
metadata:
  version: "2.0.0"
---

# AI 产品内容筛选

读本产品 profile、采集范围和原文证据。官方与创始人来源平级筛选；保留身份，不将团队自用案例改成客户案例。其他来源按当前 profile 登记。

## 筛选

内容应提供具体用例、产品变化、可讨论观点、生态合作或有效活动信息。高互动量提供线索，入选理由需落实到原文。类别使用 profile.editorial.categories；形态与媒体状态分别记录。

候选阶段不分配发布账号、平台或优先级。按实际发布时间从近到远排序，日期未知保持 hold。活动仅在开始时间与 CTA 已核实且仍有效时 include；历史活动可另做复盘选题。

检查 Post、Article、Quote 及其媒体。未查看媒体时 has_video=null；不能把未核查填成无视频。视频清单独立输出，关联来源与文件获取状态。

## 执行

1. 核对 product_id 和每条 source_id；只使用 profile 中已启用的来源。原库先读实际 schema，保持只读。
2. 核对正文、作者、发布时间与媒体；浏览器或采集失败保留缺口。
3. 按 content_id 合并同内容，传播关系使用 related_ids；活动每轮检查是否过期。
4. 按 [候选契约](references/contract.md) 填写 include、hold 或 exclude 及理由，运行配套脚本。
5. 交候选 JSON、候选表、审核表和独立视频清单；交 [内容制作](../ai-product-content-adaptation/SKILL.md) 处理入选内容。

```bash
python3 scripts/curate.py batch.json --profile /path/to/product.local.json --output /path/to/batch/curation
```

路径从本 Skill 根目录执行。脚本输出遵循产品配置与契约；选题价值仍需原文判断。一个平台已经发过，不从统一内容池删掉该内容。
