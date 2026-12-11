# 安装与业务配置

## 安装

需要 Python 3.10+。将 `skills/` 下 6 个目录放到当前 Agent 的 Skill 目录（`~/.agents/skills/` 或 `~/.codex/skills/`），保持同级关系。目标已有同名 Skill 时先比较差异与备份，不要覆盖私有定制版本。

共享配置工具位于 `skills/content-growth-flow/scripts/product_profile.py`，其他核心脚本通过相邻目录加载它。建议完整安装 6 个同级目录。

## 初始化你的业务工作区

1. 若使用 **Mode B（authority）** 或 **Mode C（full-stack）**，将 `workspace-template/` 复制到你的私有工作区（或点击 GitHub **Use this template**），按 `workspace-template/ROADMAP.md` 补全 `01`–`04` 业务上下文。
2. 复制 `config/brand.example.json` 为 `config/brand.local.json`，填写 `mode`、品牌定位、色板、信源和目标发布账号。每个品牌/产品维护独立配置与 `workspace_root`。

字段与校验要求见 [配置契约](../skills/content-growth-flow/references/profile.md) 与 [模式说明](../skills/content-growth-flow/references/modes.md)。

不要在 profile 内写 `api_key`、`token`、`password`、`cookie` 或私钥；真实账号、私有来源、客户线索与运行记录只放 `*.local.json` 或 `local/`，两者均被 Git 忽略。

## 使用脚本

以下命令在仓库根目录执行；批次 JSON 的相对证据路径按其文件目录解析。

```bash
python3 skills/content-growth-flow/scripts/product_profile.py config/brand.local.json
python3 skills/content-curation-and-topics/scripts/curate.py /path/to/batch.json --profile config/brand.local.json --output /path/to/curation
python3 skills/content-adaptation-and-visuals/scripts/validate_package.py /path/to/package.json --profile config/brand.local.json --ready
python3 skills/content-adaptation-and-visuals/scripts/render_wechat.py /path/to/article.md --profile config/brand.local.json --output /path/to/article.html
python3 skills/content-publishing-and-loop/scripts/check_receipt.py /path/to/receipt.json --profile config/brand.local.json --before-action
python3 skills/content-publishing-and-loop/scripts/check_loop.py /path/to/loop.json --profile config/brand.local.json
```

## 平台与外部工具

- 优先当前可用的目的明确 CLI/API；浏览器由使用者选择。核心流程不绑定特定供应商，账号登录与扫码由用户完成。
- 公众号、知乎、CSDN、小红书、观猹参考位于 `skills/content-publishing-and-loop/references/`。
- 离线公众号 HTML 渲染与 PNG 看板生成不依赖云服务；Ego Lite 图表导出为可选脚本。
