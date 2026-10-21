---
name: wechat-article-format
description: 按可选产品配置生成内联样式公众号 HTML、导出文章图表并制作独立 PNG 看板，不负责发布
metadata:
  version: "2.0.0"
---

# 公众号文章排版

可选的公众号文章适配器。将本地 Markdown 转成内联 CSS HTML，保留原稿、实际图片、来源和署名；无 profile 时使用中性色与 14px 正文，提供 profile 时使用其 palette、body_font_size 与 locale。

## 执行

```bash
python3 scripts/render_wechat.py /path/to/article.md --profile /path/to/product.local.json --output /path/to/article.html
```

脚本只排版，不翻译、不登录或发布。常见 Markdown 标题、段落、列表、引用、代码、图片与表格可渲染。原稿不覆盖，图片需后续实际上传到平台。

## 品牌与字号

profile.brand.palette 可覆盖 page_bg、headline、text、accent、accent_dark、card、soft、border、rose、warm，值为六位十六进制颜色。正文大小从 body_font_size 读取；本包不自动插入产品名、个人署名、账户名片或推广文案。

标题、正文、列表和表格使用内联样式。平台可能清洗样式、外链或修改字号，保存后重新打开并核对实际预览。源码样式和图片齐全不能单独证明平台排版通过。

## 图表与预览

读 [图表 PNG 与看板](references/article-visuals.md)。先保存可编辑预览，按原文行列和自然比例导出高清 PNG，再嵌入单独的发布 HTML。每批交可打开全尺寸图片的独立看板。

Ego Lite 导出脚本为可选浏览器适配；没有该工具时可用其他已授权浏览器导出 PNG，再调用离线看板工具。字号、视口与 DPR 按本次 profile 和素材要求选择，不把某个产品的参数作为全局要求。

公众号专栏文末按 [当前配置](../ai-product-content-adaptation/references/wechat-column.md)；较长文献可用 [滚动参考资料](references/references-scroll.md)。未指定专栏不加入介绍、名片或合集。

## 验收

核对原稿未改、标题层级和引用完整、原图顺序不变、正文与表格有明确字号。浏览器查看实际 PNG 与最终 HTML；平台上传、保存和公开由 [分发执行](../ai-product-content-publishing/SKILL.md) 处理。
