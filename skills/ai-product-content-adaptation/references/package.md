# 分发包契约 v2

单内容单版本一个 JSON。脚本接受未审核包以便准备，`--ready` 要求材料与审查完整。

| 字段 | 值 |
| --- | --- |
| schema_version | 2 |
| product_id / source_id | 当前产品 ID / profile 中启用的来源 ID |
| content_id / version | 与候选数据一致，所有平台使用同一内容 ID；修改发布材料必须形成新版本 |
| content_format | screenshot / article / video / update_article / update_cards / update_video |
| source_url / author | 原内容地址与作者 |
| assets | 按实际使用顺序的数组，每项 id、path、sha256、role；role 为 body / image / cover / video / caption / subtitle |
| source_visual_ids | 原文所有图表/图片的稳定 ID 数组；无图时为空 |
| visual_map | 数组：source_id、asset_id；一张原图可映射多个分页输出，遗漏需先解决 |
| board | 相对包文件位置的实际 PNG 看板路径；无任何图片时 null |
| reviews | source_compare / mobile / png_board 三项，各为 status: pending/pass/needs_fix/source_limited、evidence: 本地截图或核查记录路径 |
| limitations | 低清原图、未取得视频等实际限制的数组；没有则为空 |

相对路径以 manifest 所在目录解析。assets 不把远程 URL 当文件；路径与哈希都需对应实际材料。空文件不能交付。截图/图文必须有 image；article/update_article 必须有 body；video/update_video 必须有 video。源图每项必须映射到交付 image/cover，生成型产品原文无图可为空。

`--ready` 要求三项审查 pass；不含图片时 png_board 可填 pass，并在 evidence 记录无图判断。source_limited 保留待用户审阅，不能脚本自动放行。发布 Skill 对精确材料再次 --ready；实际平台上传和发布后的效果另行核查。

推荐目录：`source/`、`working/`、`final/`、`preview/`、`package.json`。原文快照和作者资料留在 source；最终 HTML 引用的图片也必须列入 assets。该契约不存密码、会话或令牌。
