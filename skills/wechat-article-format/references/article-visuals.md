# 文章图表 PNG 与离线看板

保留原稿和可编辑预览；按原文结构、行列与图序制作最终图片。使用本产品配置的品牌和正文参数，图表按实际显示宽度与自然比例排版。检查文字、数值、图注和来源，再导出不透明白底 PNG。

## 清单

visuals.json 使用 schema_version=1、items 数组。每项包含 id、content_id、title、kind（table/diagram/image/post/video-frame）。已有 PNG 使用相对清单路径 png；可选 expected_size、source_url、review_status 和 review_notes。review_status 为 unreviewed、pass、needs_fix 或 source_limited。

## 已有 PNG

```bash
python3 scripts/build_visual_dashboard.py /path/to/visuals.json --output-dir /path/to/board
```

看板目录包含 index.html、自身 assets 和 review-report.json，支持打开全尺寸 PNG。目录可独立交付；生成看板不会自动通过视觉审查。

## 可选 Ego Lite 导出

scripts/export_article_visuals.py 与同名 .mjs 是可选 Ego Lite 适配器，需要 ego-browser CLI。该适配器从 visuals.json 每项的本地 html 和唯一 selector 导出元素；可用 expected_text 核对文字。viewport_width 和 dpr 可逐项配置，默认 880 CSS 宽、DPR 3。

```bash
python3 scripts/export_article_visuals.py /path/to/visuals.json --output-dir /path/to/board
```

复用当前浏览器工作区时提供 --space 和 --page；值从当前环境发现，不写死编号。没有此适配器时可用其他已授权浏览器导出 PNG，再运行离线看板命令。用户接管或验证受阻时停止操作，不另开会话绕过。

## 验收

核对原图覆盖、实际 PNG 尺寸、清晰度、表格完整和语义换行。低清原图保留 source_limited；PNG 输出变大不代表细节增加。目标手机视口下查看最终正文和全部图片，再更新实际审查状态。

交最终 HTML、实际图片、独立看板与版本；平台上传后由 [分发执行](../../ai-product-content-publishing/SKILL.md) 核对实际清晰度、图序及公开版本。
