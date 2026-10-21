---
name: ai-product-content-adaptation
description: 按产品品牌和渠道要求制作图文、文章、视频或更新材料，验证资产哈希、来源覆盖和审核记录
metadata:
  version: "2.0.0"
---

# AI 产品内容制作

读当前产品 profile 与入选内容，为指定渠道制作审核材料。源文、译稿、编辑源与最终文件分别保存；采用 profile.brand、locale 与 rendering，避免把某个产品的署名、配色或作者简介设成全局默认。

## 制作路线

| 内容形态 | 交付 |
| --- | --- |
| 原帖截图 screenshot | 完整正文、引用与媒体的分页 PNG；X 可读 [截图参考](references/x-post-capture.md)，其他平台按实际页面核查 |
| 长文章 article | 忠实稿、渠道排版源、最终正文、实际图片及图表看板 |
| 视频 video | 可读取视频、字幕或脚本、封面与来源；只有链接保持待素材 |
| 产品更新文章 update_article | 已核实版本、场景与步骤，保留限制条件和出处 |
| 产品更新图文 update_cards | 按品牌与目标渠道制作图文，交实际 PNG 和看板 |
| 产品更新视频 update_video | 经核实的实录、脚本与字幕；未录制只记脚本阶段 |

content_format 表示上述材料类型；product_id 表示业务产品，两者分别填写。

## 内容和视觉

逐段核对论证、数字、条件、引语和参考链接。翻译或整理保留归属；新写概括不能放进引号冒充原话。没有证据的功能、结果、职务和用户评价保持待核实。

保留原图顺序与图注，表格翻译保持行列。品牌、字号、截图视口与比例从 profile 和目标平台要求决定；默认模板参数可替换。图表按原文自然比例，不强制套用社媒卡片比例。

图表可先在 HTML 或 SVG 中编辑，再导出高清、不透明 PNG。逐张实际查看，保留低清原图的细节限制；扩大像素不等于增加细节。每批交独立 PNG 看板，记录尺寸、来源和审查状态；HTML 或缩略拼图不能替代实际 PNG 审查。

公众号可选 [公众号排版工具](../wechat-article-format/SKILL.md)；观猹可读 [平台参考](../ai-product-content-publishing/references/watcha.md)。其他渠道按其当前编辑器能力适配，不强制使用公众号样式。专栏文末见 [账号与文末配置](references/wechat-column.md)。

## 分发包

按 [材料包契约](references/package.md) 建立 product_id/content_id/version 目录。记录文件哈希、源图映射与实际审核证据。CLI 必须显式提供 profile。

```bash
python3 scripts/validate_package.py package.json --profile /path/to/product.local.json
python3 scripts/validate_package.py package.json --profile /path/to/product.local.json --ready
```

完成原文对照、目标视口检查和 PNG 看板审查后才交 [分发执行](../ai-product-content-publishing/SKILL.md)。材料变化后形成新版本并重算哈希；未经审查保持 draft。
