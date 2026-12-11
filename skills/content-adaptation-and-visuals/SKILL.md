---
name: content-adaptation-and-visuals
description: 阶段 4 · 多平台适配、视觉封面、3:4 图文卡片与公众号 HTML 排版：把入选候选或已审阅长文制作成多平台分发材料包（文章、原帖截图、封面、3:4 卡片、公众号内联 CSS HTML 与 PNG 图表看板），并用 validate_package.py 校验哈希与就绪状态。
---

# Content Adaptation & Visuals（阶段 4：适配、视觉与排版）

统一整合了「多平台内容适配」「文章封面与 3:4 社媒卡片」「X 原帖截图」与「公众号内联 HTML 渲染与 PNG 看板」，彻底消除跨工具重复维护。

## 按任务读取对应 Reference 与脚本

| 制作路线 | 参考规范 | 确定性脚本 |
| --- | --- | --- |
| **多平台版本适配**（公众号 / 知乎 / 小红书 / X / LinkedIn / Newsletter） | [多平台适配规范](references/platform-adaptation.md) · [材料包契约 v2](references/package.md) | `scripts/validate_package.py` |
| **文章封面图**（2.35:1 公众号封面 / 1:1 分享安全区 / 品牌单墨编辑风） | [文章封面制作规范](references/article-cover.md) | — |
| **3:4 社媒图文卡片 / 轮播 / 二维码卡** | [3:4 社媒卡片规范](references/social-cards.md) | — |
| **X 原帖 3:4 原生截图** | [X 原帖截图规范](references/x-post-capture.md) | `scripts/build_visual_dashboard.py` |
| **公众号内联 CSS HTML + 图表 PNG 导出与预览看板** | [文章视觉与图表](references/article-visuals.md) · [滚动参考文献](references/references-scroll.md) · [专栏文末配置](references/wechat-column.md) | `scripts/render_wechat.py` · `scripts/export_article_visuals.py` · `scripts/build_visual_dashboard.py` |

## 离线渲染与材料包校验命令

```bash
# 1. 将 Markdown 渲染为读取品牌配置的公众号内联 HTML（不修改源 Markdown）
python3 skills/content-adaptation-and-visuals/scripts/render_wechat.py <article.md> --profile <brand.local.json> --output <article.html>

# 2. 校验材料包哈希、来源范围与三项审查（原文对照 / 手机视口 / PNG 看板）
python3 skills/content-adaptation-and-visuals/scripts/validate_package.py <package.json> --profile <brand.local.json> --ready
```

## 交付门禁

- 品牌色板、正文字号、视口尺寸与语言全部从 `config/brand.local.json` 读取，禁止硬编码。
- 材料文件任何修改后必须重算 `sha256` 并重新跑 `--ready` 校验；未经审查的草稿一律保持 `draft`，不得交 [阶段 5 · 发布与闭环](../content-publishing-and-loop/SKILL.md)。
