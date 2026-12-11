# 统一闭环与加工深度说明（Routes & Modes）

本框架以**单一闭环生命线**运行，不把“动态分发”和“原创获客”割裂为两套系统：

## 1. 单条内容的加工深度：`route`

在 Step 2（统一筛选与分流）为每条入选信号赋予 `content_id` 与 `route`：

| `route` | 适用信号 | Step 3 深度 | Step 4 `validate_package.py --ready` 门禁 |
| --- | --- | --- | --- |
| **`quick_adapt`** | 官方更新、创始人短帖、产品发布速报、原生 X 截图 | 原文核对 + 一句话判断 + 标题 | 哈希校验 + 原文对照 / 手机视口 / PNG 看板三审 |
| **`deep_original`** | 客户核心痛点、深度案例拆解、方法论、口播长文 | Content Plan + 深度写作 + 独立审校（`blocking_issues = 0`）+ 标题与互补摘要 | 除上述三审外，**强制校验 `editorial` 区块（标题、摘要、`review_status=pass`、`blocking_issues=0` 与审校证据文件）** |

## 2. 业务级预设偏好：`profile.mode`

`config/brand.local.json` 里的 `mode` 仅用于表达团队当前**侧重哪类信号与启用哪些工作区目录**，底层跑的是完全同一套契约链：

- `distribution`：日常信号以 `external_post` / `quick_adapt` 为主（最小启用 `03`、`05`、`07`）。
- `authority`：日常信号以 `customer_question` / `original_research` / `owned_video` 的 `deep_original` 为主（完整启用 `01`–`09` 与线索复盘回流）。
- `full-stack`：同一信号池内 `quick_adapt` 与 `deep_original` 共存共管，共用品牌底座、发布台账与复盘飞轮。
