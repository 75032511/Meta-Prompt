# Meta-Prompt · 元提示词 2.5.0

**从一句还没想完整的需求开始，用像 `grill-me` 一样顺手的决策树前沿批问，把真正影响成品质量的决策挖透。** 日常工作用 Lite（唯一隐式自动入口）；遇到高返工、多方耦合或不可逆任务，助手会建议升级 Pro，由你拍板。

[第一次使用](v2.5/INTRODUCTION.md) · [安装与迁移](v2.5/docs/installation.md) · [工作流程](v2.5/docs/workflow.md) · [技术架构](v2.5/docs/architecture.md) · [测试报告](v2.5/docs/test-report.md)

## 选一个入口

| 想做的事 | 入口 | 下一步 |
| --- | --- | --- |
| 日常多步骤、有关键缺口的任务 | Lite（自动入口） | 前沿卡片 1～3 题并附推荐；低风险直做，高风险给简要计划确认 |
| 多方耦合、高返工、不可逆迁移或重大评审 | Pro（仅显式/升级） | 6 大主干分支闭环 + 必经反方压测轮 + ≥ 6 项决策 + 严格计划确认 |
| 先用 Lite，发现任务很复杂 | 同时安装两个版本 | 说明升级风险与收益，同意后继承已有决定切入 Pro |

## 下载与安装

| 安装包 | 适用场景 |
| --- | --- |
| [Meta-Prompt-Lite.zip](v2.5/dist/Meta-Prompt-Lite.zip?raw=true) | 轻量日常任务（唯一自动触发入口） |
| [Meta-Prompt-Pro.zip](v2.5/dist/Meta-Prompt-Pro.zip?raw=true) | 复杂、高返工代价任务（含 3 个合并阶段模块） |
| [Meta-Prompt-Full.zip](v2.5/dist/Meta-Prompt-Full.zip?raw=true) | 两个技能、可选极简路由配置及中文文档 |

[SHA-256 校验值](v2.5/dist/SHA256SUMS.txt) · [2.5.0 发布说明](v2.5/RELEASE_NOTES.md)

| 宿主 | 复制技能目录到项目内 | 手动启动 |
| --- | --- | --- |
| Codex | `.agents/skills/` | `$meta-prompt-lite` 或 `$meta-prompt-pro` |
| Claude Code | `.claude/skills/` | `/meta-prompt-lite` 或 `/meta-prompt-pro` |

2.5.0 默认关闭 Pro 的隐式自动触发（`allow_implicit_invocation: false`），并在 Lite 的描述中写明了正信号、负边界与“可与专精 Skill 组合使用”，避免内部互抢与误触。如需更高的自动触发稳定性，按 [安装说明](v2.5/docs/installation.md) 合并 `config/` 下的极简路由规则即可。

## 2.5.0 核心升级

- **决策树前沿批问（不降标准、轮次减半）**：把未决分岔口按依赖分层，每轮只问 1～3 个前置已定、彼此独立的问题，下游依赖题绝不抢问。统一采用 `❓ **Qn - 主题**` + `➡️ 推荐` 卡片格式，支持一句「同意 / 按推荐」推进。
- **事实归 AI，决策归人**：能从上下文、文件或工具（含只读子代理）查到的事实先查清，绝不拿客观事实占提问名额。
- **Pro 三道硬闸门**：① 6 大核心分支全闭环；② **必经 1 轮反方压测前沿**（挑战隐藏前提、最坏回退与隐性代价）；③ 独立实质决策 **≥ 6 项**（含失败底线与压测项）。
- **模块合并瘦身**：Pro 由原 6 个小模块合并为 3 个阶段模块（`01-clarify-delivery.md` / `02-prompt-execution.md` / `03-verify-memory.md`），降低多轮读取失败面。
- **安全与验收红线不变**：澄清阶段「按推荐」绝不等同于执行计划批准；「仅导出」绝不代跑任务；记忆需单独授权；Pro 必做反例/边界验证。

## 验证和维护

源码位于 [`v2.5/`](v2.5)。进入 `v2.5/` 后运行 `python scripts/build.py` 重建两个技能与三份压缩包，安装 `tests/requirements.txt` 依赖后运行 `python tests/validate.py` 校验结构、压缩包与离线状态机轨迹。详见 [测试报告](v2.5/docs/test-report.md)。

[版本变化](v2.5/CHANGELOG.md) · [适用范围与限制](v2.5/docs/compatibility.md)

## 致谢与历史版本

- 2.5.0 的**决策树依赖分层、前沿批问与默认推荐卡片**思路受 `grill-me`（`grilling`）设计树访谈方法启发，结合 Meta-Prompt 自身的严格质量门禁、交付设计、反方压测与闭环验收重新编写。
- 早期 22 章完整母版 V2.1 保留在 [历史归档](legacy/v2.1-master/README.md)，不与独立技能混装。

## 开源协议

[MIT](LICENSE)
