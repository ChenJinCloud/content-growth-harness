---
name: content-curation-and-topics
description: Step 2 · 统一信号筛选、选题评分与深度分流：把官方动态（external_post）、自有口播（owned_video）、客户真实问题（customer_question）与原创调研（original_research）放进同一个信号池，用 01–03 统一尺子筛选，分配 content_id 与加工路径（quick_adapt / deep_original），并对 deep_original 输出单篇 Content Plan。
---

# Content Curation & Topics（Step 2：统一筛选与分流）

不再割裂“外部候选池”和“原创选题表”。所有上游信号在同一张池子里用同一套业务尺子（`01` 目标 × `02` ICP 痛点 × `03` 证据充分度）评审，**唯一区别只是入选后的加工深度 `route`**。

## 统一筛选与分流流程

1. **归一信号类型（`signal_type`）**：
   - `external_post`：官方动态、产品发布、创始人外网原帖（`source_id` 须在 profile 中启用，须带 `source_url`）
   - `owned_video`：创始人/专家短视频与口播逐字稿
   - `customer_question`：来自 `02-audience-and-icp/` 的匿名化客户痛点（`source_id` 可用 `internal-icp`）
   - `original_research`：来自 `03`/`04` 的自有案例与对标研究（`source_id` 可用 `internal-research` / `internal-case`）
2. **统一打分与配比**：参考 [选题评分规范](references/topic-scoring.md) 平衡常青案例、实战方法与热点动态；遵守 [候选批次契约 v2](references/contract.md)。
3. **指定加工路径（`route`）**：
   - `quick_adapt`：轻量速报 / 原帖截图 / 短观点 → 校验输出后直进快核对与 [Step 4 · 适配打包](../content-adaptation-and-visuals/SKILL.md)；
   - `deep_original`：深度长文 / 案例拆解 / 口播改写 → 产出 [单篇论证规划](references/content-plan.md) 后进 [Step 3 · 创作审校](../content-writing-and-review/SKILL.md)。
4. **运行统一离线校验脚本**：
   ```bash
   python3 skills/content-curation-and-topics/scripts/curate.py <batch.json> --profile <brand.local.json> --output <out_dir>
   ```
   自动生成带「信号类型 + 加工路径」的统一候选池 `candidates.md`、`candidates.json`、独立视频清单 `videos.md` 与排除核对表 `review.md`。
