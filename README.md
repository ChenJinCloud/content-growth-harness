# AI Product Content Distribution Skills

面向任意 AI 产品的官方内容社媒分发 Skill 系统。配置产品来源、品牌与目标账号后，按同一套流程完成采集交接、筛选、内容制作和已授权的平台分发。

```mermaid
flowchart LR
  P[产品 Profile] --> R[分发总路由]
  R --> M[来源监控与覆盖检查]
  M --> C[候选池与独立视频清单]
  C --> A[审核材料包]
  A --> D[草稿 / 排期 / 审核 / 公开与视觉检查]
  P --> C
  P --> A
  P --> D
```

## 组成

| Skill | 职责 |
| --- | --- |
| ai-product-content-distribution | 选择产品与执行阶段，按已有批次续跑 |
| ai-product-source-monitor | 从配置的来源与采集工具读取真实覆盖和回执 |
| ai-product-content-curation | 统一候选、排除理由及独立视频清单 |
| ai-product-content-adaptation | 截图、文章、视频及产品更新材料包 |
| ai-product-content-publishing | 产品账号校验、授权动作、查重和发布回执 |
| wechat-article-format | 可选的公众号 HTML、图表导出及 PNG 看板 |

来源、作者名单与目标平台由 profile 决定。核心流程不固定采集供应商、浏览器或云服务。附带公众号、知乎、CSDN、小红书和观猹的操作参考；其他平台接入现有 CLI/API 或浏览器适配，实际能力需在目标环境验证。

## 开始使用

1. 按 [安装与配置](docs/SETUP.md) 安装同级 Skill 目录。
2. 复制 config/product.example.json 为 config/product.local.json，填写产品、来源、品牌及发布目标；凭据存外部安全存储。
3. 验证配置，再让 Agent 使用本次 profile 执行所需阶段。

```bash
python3 skills/ai-product-content-distribution/scripts/product_profile.py config/product.local.json
```

> 用 $ai-product-content-distribution，按我提供的 product.local.json 只读检查分发进度与来源缺口。

真实动作所用材料、账号和版本需用户授权；profile 记录目标范围，安装与配置不会自动发帖。

## 换一个产品

仓库附两份虚构配置：[Lumen Chat](config/examples/lumen-chat.json) 与 [Orbit Studio](config/examples/orbit-studio.json)。它们使用不同来源、发布平台、品牌颜色和时区。切换 --profile 即可使用同一套校验与交接工具，无需修改核心 Skill 或脚本。

示例 URL 和账户均用于演示，不对应真实采集或发布。测试覆盖两个产品的候选、材料与回执，拒绝跨产品配置、未登记来源和不属于该产品的目标账号。

数据契约为 schema_version=2：product_id 标识业务产品，content_format 标识材料形态。各产品独立工作目录，材料和授权均保留 product_id。见 [数据契约](docs/CONTRACTS.md)。

## 验证

Python 3.10+，离线工具只使用标准库；浏览器导出另需相应适配器。仓库根目录运行：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_repository.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 skills/ai-product-content-publishing/scripts/test_receipt.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/wechat-article-format/scripts/tests -v
```

这套仓库提供 Agent 工作流、数据契约与离线校验工具。真实采集器、平台登录、调度和发帖操作由部署环境的集成完成；本仓库没有内置全平台采集或发帖服务。

## 公开数据范围

仅包含通用规则、工具与虚构产品配置。真实账号映射、内容资产、采集数据库、运行回执和浏览器会话留在本地，详见 [脱敏与数据边界](docs/SANITIZATION.md)。

License: [MIT](LICENSE).
