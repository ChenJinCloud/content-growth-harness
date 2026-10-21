# 执行记录契约 v2

账本使用一个执行记录一个 JSON，可按 product_id/content_id/version/platform/account_id/action 建文件名。平台 ID 必须取实际账户；不保存邮箱验证链接或认证状态。

| 字段 | 说明 |
| --- | --- |
| schema_version | 2 |
| product_id | 当前 profile.product.id；与材料包和 authorization 一致 |
| content_id / version / platform | 精确材料及目标平台 |
| account_id / account_name | 用户指定平台账号 |
| observed_account_id / observed_account_name | 本轮实际平台账号 |
| account_evidence | 本轮平台身份截图/记录文件路径 |
| package | 分发包 JSON 文件路径 |
| authorization | action: draft/publish/update/rollback；product_id、content_id、version、platform、account_id；evidence: 实际用户指令引用或记录路径 |
| action | 本次动作，必须与授权一致 |
| state | prepared / draft_saved / scheduled / submitted / published / unknown / failed |
| scheduled_for | scheduled 时必填，有时区的 ISO 计划时间；必须晚于本回执 recorded_at |
| mass_notification | scheduled 时必填，是否向粉丝群发通知，布尔值 |
| schedule_confirmed | scheduled 时必须为 true，表示已在原生定时列表核实 |
| recorded_at | 有时区的 ISO 实际记录时间 |
| platform_post_id / url | 保存或公开目标的稳定 ID 和地址；prepared 时可为 null |
| state_evidence | prepared 时 null，其他状态需真实结果截图/记录文件 |
| visual_status | pending / pass / needs_fix / blocked |
| visual_evidence | 读者端视觉审查文件；pass/needs_fix 时必填 |
| public_version_verified | 本次版本已在目标读者页核实为 true；update/rollback 的 published 必填 true |
| public_version_evidence | 本次版本核对文件；public_version_verified=true 时必填 |
| notes | 实际限制或待办，字符串 |

相对文件路径从 receipt 所在目录解析。`--before-action` 要求 state=prepared，visual_status=pending，精确包通过 ready 验证，身份与授权匹配。授权 evidence 是引用，需执行者核查确为用户指令；脚本不把任意字符串当权限来源。

published 必须有平台目标 ID、http(s) URL 及读者页结果证据；它和 visual_status=pass 分开。draft_saved/submitted 也记录目标 ID 与回执但不能称为公开。unknown 时保留已知信息并停止盲目重试，先查目标；failed 说明错误。审查 pass 仅用于 published 的读者页，草稿预览保存在分发包审查或平台 state_evidence。

实际发帖前回查整个现有账本以及平台，找到同键的 submitted/published/unknown 时不直接新建帖子；修订/回滚用原 post_id，保存新回执。这是执行流程约束，单文件校验器不自动扫描或覆盖账本。

修订回执的 state 描述本次版本。原文章公开、新版待审核时，本次 state=submitted；原发布记录仍保留 published。不要用账号内新版截图证明匿名公开版本，也不要把待审核的图片数或字号覆盖到旧版公开字段。实际字号、图数、审查端（账号内/匿名读者/桌面/手机原生预览）随证据记录；短效预览链接不作稳定 URL。

scheduled 的 action 为 publish 或 update，需要稳定草稿／排期 ID、后台目标 URL 及原生定时列表证据。visual_status 保持 pending 或 blocked，到时公开后再建立 published 回执并做读者端检查。校验器只检查记录一致性，不能证明平台未来一定准时执行。

同键 scheduled 也必须先回查，不能重复新建。删除重发另保留旧文 deleted 的历史记录、删除授权与证据，以及新草稿 ID；原有动作校验器不把删除记录解释为发布授权。

CLI 必须显式提供 --profile。目标 platform/account_id/account_name 必须属于 profile.publishing_targets；产品、账号映射、用户授权与实际平台身份分别核对。
