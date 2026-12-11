# 端到端实战样板（Worked Walkthrough · `acme-001`）

这份虚构样板完整演示 **1 条内容（`acme-001`）从 Step 1 信号入池跑到 Step 6 复盘回流** 的全部产物，且每一个阶段文件都能直接通过仓库的离线校验器。

## 文件顺序一览

| 步骤 | 文件 | 作用 |
| --- | --- | --- |
| Step 1–2 | [01-batch.json](01-batch.json) | 同一信号池混合 1 条客户问题（`deep_original`）+ 1 条外部动态（`quick_adapt`） |
| Step 2 | [02-content-plan.md](02-content-plan.md) | `acme-001` 的单篇论证骨架与证据映射 |
| Step 3 | [03-draft.md](03-draft.md) · [04-review.md](04-review.md) | 深度草稿 + 独立审校报告（`blocking_issues = 0`） |
| Step 4 | [05-body.html](05-body.html) · [05-package.json](05-package.json) | `render_wechat.py` 渲染出的内联 HTML + 带哈希与审校门禁的材料包 |
| Step 5 | [06-receipt.json](06-receipt.json) · [07-distribution-copy.md](07-distribution-copy.md) | 授权发布回执 + 社群/朋友圈/即刻三套克制分发文案 |
| Step 6 | [08-loop.json](08-loop.json) · [baseline.md](baseline.md) | D+7 实测指标（缺失标 `missing`）、脱敏线索与回写 `02`/`06` 的飞轮动作 |

## 一键跑通全部校验（仓库根目录执行）

```bash
python3 skills/content-growth-flow/scripts/product_profile.py config/examples/acme-advisory.json
python3 skills/content-curation-and-topics/scripts/curate.py examples/worked-walkthrough/01-batch.json --profile config/examples/acme-advisory.json --output /tmp/acme-curation
python3 skills/content-adaptation-and-visuals/scripts/validate_package.py examples/worked-walkthrough/05-package.json --profile config/examples/acme-advisory.json --ready
python3 skills/content-publishing-and-loop/scripts/check_receipt.py examples/worked-walkthrough/06-receipt.json --profile config/examples/acme-advisory.json
python3 skills/content-publishing-and-loop/scripts/check_loop.py examples/worked-walkthrough/08-loop.json --profile config/examples/acme-advisory.json
```
