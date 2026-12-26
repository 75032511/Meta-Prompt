# Meta-Prompt · 元提示词 2.0.0

**从一句还没想完整的需求开始。** 让 AI 找出真正影响结果的问题，解释选项的取舍，按确认过的目标交付并复核。日常工作用 Lite，遇到返工代价高的任务，助手会建议升级，由你决定。

[第一次使用](v2.0/INTRODUCTION.md) · [安装与迁移](v2.0/docs/installation.md) · [工作流程](v2.0/docs/workflow.md) · [技术架构](v2.0/docs/architecture.md) · [测试报告](v2.0/docs/test-report.md)

## 选一个入口

| 想做的事 | 入口 | 下一步 |
| --- | --- | --- |
| 合并几条意见、整理一份清单 | Lite | 信息足够就处理，遇到重要取舍或风险先确认 |
| 梳理多方需求、设计迁移、准备重要评审 | Pro | 逐轮明确需求，提交计划并等你确认 |
| 先用 Lite，发现任务很复杂 | 同时安装两个版本 | 说明升级理由和沟通成本，选定后继承已有决定 |

## 下载与安装

| 安装包 | 适用场景 |
| --- | --- |
| [Meta-Prompt-Lite.zip](v2.0/dist/Meta-Prompt-Lite.zip?raw=true) | 轻量日常任务 |
| [Meta-Prompt-Pro.zip](v2.0/dist/Meta-Prompt-Pro.zip?raw=true) | 复杂、高返工代价的任务 |
| [Meta-Prompt-Full.zip](v2.0/dist/Meta-Prompt-Full.zip?raw=true) | 两个技能、可选路由配置及中文文档 |

[SHA-256 校验值](v2.0/dist/SHA256SUMS.txt) · [2.0.0 发布说明](v2.0/RELEASE_NOTES.md)

下载所需版本的 ZIP，解压后复制技能目录。完整版包含两个可独立使用的技能、可选的常驻指令示例和中文文档。在源码仓库里，从 [`v2.0/dist/`](v2.0/dist) 取已构建的目录。

| 宿主 | 复制技能目录到项目内 | 手动启动 |
| --- | --- | --- |
| Codex | `.agents/skills/` | `$meta-prompt-lite` 或 `$meta-prompt-pro` |
| Claude Code | `.claude/skills/` | `/meta-prompt-lite` 或 `/meta-prompt-pro` |

要引导复杂任务自动推荐升级，请按 [安装说明](v2.0/docs/installation.md) 合并对应的短规则。每个版本自身都包含所需的协作流程。运行技能只需宿主能读取 Markdown。自动选择和工具权限由宿主控制。

## 试一次

```text
$meta-prompt-lite
帮我把三条播客试用反馈整理成两条改进建议，直接在聊天中给出。
反馈有「找不到下载入口」「不确定是否下载完」「不知道去哪里找已下载的节目」。
```

换成「把三个地区的订单系统合并，停机不得超过十分钟，退款和回退流程待定」，Lite 应先说明误合并风险并问你是否升级。回复「继续 Lite」即可留在轻量流程。回复「升级 Pro」后，已知条件会沿用，执行仍需你确认计划。

## 哪些决定由你做

- **需求澄清**　Lite 通常问 0～3 个问题。Pro 至少逐轮问 5 个有效问题，通常 5～8 个。还有关键分歧就继续。只问不同答案会改变成果的问题。
- **交付选择**　Pro 依次确认交付方式、文件格式、成品风格。已指定 Word 就跳到风格。每轮给出可行选项和一个首选。
- **提示词**　可以直接执行、只导出提示词、导出并执行，或继续优化。明确选择「仅导出」后，交付物就是供其他助手使用的提示词。
- **执行与记忆**　Lite 按风险判断何时等确认。Pro 始终等你明确同意当前计划。长期记忆按范围单独授权。随时可说「本次跳过 Meta-Prompt」。

## 验证和维护

源码位于 [`v2.0/`](v2.0)，采用共享核心与独立构建的方式。先进入 `v2.0/`，再运行 `python scripts/build.py` 可以生成两个技能和三份压缩包。安装 `tests/requirements.txt` 中的校验依赖后，运行 `python tests/validate.py` 核对结构、压缩包和离线用例。实际对话另行评估，详见 [测试报告](v2.0/docs/test-report.md)。

[版本变化](v2.0/CHANGELOG.md) · [适用范围与限制](v2.0/docs/compatibility.md)

## 历史版本

本仓库当前主推 2026 年 12 月 26 日整理的 Lite / Pro 双版本（本地项目版本号 2.0.0）。较早的 22 章完整母版 V2.1 保留在 [历史归档](legacy/v2.1-master/README.md)，不与当前独立技能混装。

## 开源协议

[MIT](LICENSE)
