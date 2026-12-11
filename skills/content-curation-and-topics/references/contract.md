# 候选数据契约 v2

输入是 JSON，顶层 `schema_version: 2`、`product_id`、带时区的 ISO `as_of`、`coverage`（来源窗口及遗漏说明）、`items` 数组。日期须来自原文证据；`as_of` 是本轮检查时间，不是发布时间。稳定 ID 首选 `x:<status-id>`、`linkedin:<activity-id>` 或官网规范 URL。

每条字段如下。

| 字段 | 含义 |
| --- | --- |
| source_id | 当前 profile 中启用的来源 ID |
| content_id / version | 稳定内容 ID / 此次源内容版本；不得把抓取时间当作者修订版本 |
| published_at | ISO 日期或有时区的 ISO 时间；保留原文精度，未知用 null |
| category | 产品案例、产品更新、创始人观点、行业观点、生态互动或活动 |
| form | article / post / quote / video / release |
| title / author / source_url | 主题、原作者、原文地址 |
| media_checked / has_video | 实际核查媒体的布尔值；未核查时 has_video 用 null |
| video_status | 含视频时 file_acquired / link_only / needs_material；否则 null |
| decision / reason | include / hold / exclude，以及具体判断理由 |
| evidence | 本地快照路径或原文核查记录，不能只有主观评价 |
| related_ids | 关联 Quote、转发或跨站内容 ID 数组，可为空 |
| event_start / cta_verified | 活动专用，带时区的开始时间与实际 CTA 核查布尔值 |

product_id 必须与 profile.product.id 一致；每个批次只包含一个产品。类别允许值从 profile.editorial.categories 读取，未配置时使用通用默认类别。

禁止 `priority`、`publishing_account`、`target_platform` 字段。类别独立于形态，`has_video` 独立于 Post/Quote；纯 video 必须 has_video=true。重复 content_id 应先合并而非输出两行。

脚本输出 `candidates.json`、`candidates.md`（发布时间｜类别｜内容形态｜主题｜来源与作者｜入选理由/待核实条件）、`videos.md`、`review.md`。候选仅含 include；hold 与 exclude 在 review 中保留原因。视频清单包含所有含视频条目并保留筛选状态，视频文件未取得时不得写成已下载。

同一内容是否已在某平台发布，交制作/发布阶段依据内容 ID、版本、平台、账号查账；不因在一个平台发过就从统一内容池删掉。
