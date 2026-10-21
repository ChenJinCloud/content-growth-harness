# 安装与产品配置

## 安装

需要 Python 3.10+。将 skills 下六个目录放到当前 Agent 的 Skill 目录，保持同级关系。目标已有同名 Skill 时先比较差异与备份；不要覆盖正在使用的私有产品版本。

共享配置工具位于 ai-product-content-distribution/scripts/product_profile.py，其他核心脚本通过相邻目录加载它。可选公众号工具同样可读取该配置。安装整个目录集合，避免只复制单个脚本。

## 建立一个产品

复制 config/product.example.json 为 config/product.local.json。每个产品维护独立配置和 workspace_root；相对工作目录按 profile 所在目录解析。Agent 读取该目录约定，脚本的输出路径仍由命令行显式指定。

字段和校验要求见可随 Skill 安装的 [产品配置契约](../skills/ai-product-content-distribution/references/profile.md)。

Profile 是配置清单与校验输入，不会自动连接任何服务。sources.transport 指示 api、cli、browser、feed、file 或 manual 等选择；集成可按产品替换。没有可用采集器时可以读取已有手动材料，不写成自动监控成功。

不要在 profile 内写 api_key、token、password、cookie 或私钥。使用外部安全存储与 credential_ref 一类的引用；工具不会自动解析引用。真实账号、来源和私有路径只放 *.local.json 或 local/，两者均被 Git 忽略。

## 使用脚本

以下命令在仓库根目录执行；批次 JSON 的相对证据路径按其文件目录解析。

```bash
python3 skills/ai-product-content-distribution/scripts/product_profile.py config/product.local.json
python3 skills/ai-product-content-curation/scripts/curate.py /path/to/batch.json --profile config/product.local.json --output /path/to/curation
python3 skills/ai-product-content-adaptation/scripts/validate_package.py /path/to/package.json --profile config/product.local.json --ready
python3 skills/ai-product-content-publishing/scripts/check_receipt.py /path/to/receipt.json --profile config/product.local.json --before-action
python3 skills/wechat-article-format/scripts/render_wechat.py /path/to/article.md --profile config/product.local.json --output /path/to/article.html
```

## 平台与外部工具

优先当前可用的目的明确 CLI/API；浏览器由使用者选择。核心流程不依赖指定供应商，账号登录和扫码由用户处理。发布仍需要明确的产品、内容版本、账号和动作授权。

公众号、知乎、CSDN、小红书和观猹参考放在发布 Skill 的 references。它们记录具体编辑器处理，不自动给新平台增加能力。其他平台按实际集成适配，并保留回执。

离线 HTML 和 PNG 看板不需要浏览器；Ego Lite 图表导出为可选脚本，需要 ego-browser CLI。其他浏览器可先导出实际 PNG，再调用 build_visual_dashboard.py。

Markdown 审校和云端文档写入使用部署环境可用的工具，不要求安装作者个人 Skills。云端文档保存与渲染预览分别核查。
