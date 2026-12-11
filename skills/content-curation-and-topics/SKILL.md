---
name: content-curation-and-topics
description: 阶段 2 · 候选筛选、选题评分与单篇规划：在 Mode A 执行官号/创始人候选池筛选与契约校验（curate.py）；在 Mode B/C 结合 01–04 业务上下文做客户痛点选题排序并输出单篇论证大纲（Content Plan）。
---

# Content Curation & Topics（阶段 2：筛选、选题与规划）

连接「上游素材与客户问题」和「下游创作与制作」的决策闸门，避免盲目生产低价值内容。

## 两条执行支线（按模式选用或组合）

### 支线 1：候选池筛选与批次校验（Mode A / C）
- 从阶段 1 导出的官方/创始人内容中平级筛选高价值条目，维护统一候选池、排除理由与独立视频清单。
- 严格遵守 [候选批次契约 v2](references/contract.md)，并用离线校验脚本输出标准化结果：
  ```bash
  python3 skills/content-curation-and-topics/scripts/curate.py <batch.json> --profile <brand.local.json> --output <out_dir>
  ```
- 筛选后直接交 [阶段 4 · 适配与视觉](../content-adaptation-and-visuals/SKILL.md)（快分发）或升级进 [阶段 3 · 写作与审校](../content-writing-and-review/SKILL.md)（深度改写）。

### 支线 2：战略选题与单篇内容规划（Mode B / C）
- **选题评分与优先级**：读取工作区 `01` 目标、`02` ICP 与客户问题、`03` 品牌证明、`04` 对标拆解与 `05` 信源，平衡「常青信任内容 / 热点借势 / 自有实操案例」，细则见 [选题评分规范](references/topic-scoring.md)。
- **单篇论证规划（Content Plan）**：在动笔写长文前，先锁死目标读者当下要做的决定、核心论点、每一节的证据来源与边界，避免写散；细则见 [单篇规划模板](references/content-plan.md)。
- 确认后的 Content Plan 交 [阶段 3 · 写作与审校](../content-writing-and-review/SKILL.md)。
