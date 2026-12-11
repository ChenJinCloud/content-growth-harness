---
name: content-publishing-and-loop
description: Step 5 & 6 · 授权发布、社群扩散、线索承接、数据复盘与底座回流：核验账号与授权（check_receipt.py），起草社群分发文案，并用 check_loop.py 校验同一 content_id 下的实测指标（缺失标 missing）、脱敏线索与回写 02/03 底座的迭代动作。
---

# Content Publishing & Loop（Step 5 & 6：发布与闭环回流）

把审核放行的 `package.json` 安全发布到目标平台，再沿着同一个 `product_id / content_id / version` 闭环记录实测指标、匿名化线索与回写底座的迭代动作。

## Step 5 · 授权发布与社群扩散

1. **发布前硬门禁**：核验 `platform / account_id / account_name` 属于 profile 的 `publishing_targets` 且拿到明确用户授权：
   ```bash
   python3 skills/content-publishing-and-loop/scripts/check_receipt.py <receipt.json> --profile <brand.local.json> --before-action
   ```
2. **平台参考**：[发布回执契约 v2](references/receipt.md) · [长文平台](references/article-platforms.md) · [公众号排期](references/wechat-scheduling.md) · [小红书修订](references/xiaohongshu-revision.md) · [观猹等社区](references/watcha.md)。
3. **社群扩散文案（只起草不代发）**：按 [社群分发文案规范](references/distribution-copy.md) 产出微信群/朋友圈/定向推荐语。

## Step 6 · 线索、复盘与底座回流（`loop.json` 闭环校验）

发布完成并收集实测反馈后，用同一 `content_id` 记录 `loop.json` 并跑离线校验：

```bash
python3 skills/content-publishing-and-loop/scripts/check_loop.py <loop.json> --profile <brand.local.json>
```

`check_loop.py` 强制校验 4 件事：
1. **同源绑定**：关联的 `receipt.json` 必须校验通过且 `product_id / content_id / version` 完全一致；
2. **数据诚实**：所有 `metrics` 只能填非负实测数字或 `"missing"`（配合 `baseline_ref` 对照 `09` 账号基线），绝不把未知写 0；详见 [内容数据复盘规范](references/analytics-review.md)；
3. **线索脱敏**：`leads` 记录来源内容与承接状态，自动拦截邮箱/手机号等个人隐私（真实 PII 仅存私有 CRM）；详见 [线索承接规范](references/lead-handoff.md)；
4. **回写飞轮**：`feedback_actions` 显式记录要回写回 `01` / `02` / `03` / `04` / `06` 底座的洞察与状态，驱动下一轮 Step 1–2 选题。
