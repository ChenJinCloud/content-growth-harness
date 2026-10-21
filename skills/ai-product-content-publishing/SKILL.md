---
name: ai-product-content-publishing
description: 按当前产品的平台账号和精确材料版本执行授权动作，分别记录草稿、排期、审核、公开及视觉审查
metadata:
  version: "2.0.0"
---

# AI 产品内容分发

对当前产品 profile 中的目标平台执行已授权动作。可接入 profile 所列任意平台，实际能力依当前 CLI/API 或浏览器适配确认。附带的平台参考为可选流程，不代表内置自动发帖器。

## 发布前

1. 显式选择 profile，核对 product_id、材料与当前账本；精确包运行 --ready，确认文件、哈希和审核版本一致。
2. 核对用户授权中的产品、平台、账号、版本及动作。配置目标账号不等于获得发帖许可；明确授权在本次范围内沿用。
3. 在目标平台核对实际昵称与唯一账号 ID；浏览器 Profile、邮箱或工作区名不能替代平台身份。
4. 优先可用的 CLI/API，UI 操作使用当前环境可用的浏览器。登录、扫码和安全验证由用户处理，回到同一任务后先核查平台结果。
5. 上传实际文件，核对封面、正文、图序、引语、署名和来源，再执行本次授权动作。

可选平台操作说明：[文章保存与预览](references/article-platforms.md)、[小红书修订](references/xiaohongshu-revision.md)、[公众号排期](references/wechat-scheduling.md)、[观猹](references/watcha.md)。其他平台依据当前能力和接口文档适配，不复制旧选择器或既往账号。

## 查重与回执

读 [回执契约](references/receipt.md)，按 product_id/content_id/version/platform/account_id/action 建账。发帖前查询已有账本和平台；scheduled、submitted、published 或 unknown 均先回查，避免重复发帖。修订和回滚沿用原 post_id，保留每版材料和回执。

```bash
python3 scripts/check_receipt.py receipt.json --profile /path/to/product.local.json --before-action
python3 scripts/check_receipt.py receipt.json --profile /path/to/product.local.json
```

校验器核对 profile 中的账号范围、材料和授权 product_id，但不执行平台动作，也不证明任意文字或截图是真实授权；执行者仍需核实证据。

## 公开与视觉审查

保存草稿、定时、提交审核、确认公开和视觉通过分别记状态。提交成功不能直接记 published；修订需确认本次版本对外可见。账号内可见与匿名读者可见分别记录。

用 profile 的目标视口检查公开页正文与所有媒体。等待真实图片解码，查看裁切、压缩、换行、图序和表格完整性；后台缩略图不替代读者页。网页手机视口与原生 App 实测分开记录。

公开后审查失败如实记录；修复按本次授权范围处理。结果未知先检查平台，不因截图失败重发。恢复旧版本时核对原 post_id，恢复完整材料并重新审查。

计划时间按 profile.timezone 解释，回执保存明确偏移；平台排期成功不保证未来准时公开。到时另记公开与读者端检查结果。
