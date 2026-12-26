# 兼容性与限制（2.5.0）

| 环境 | 可用入口 | 说明 |
| --- | --- | --- |
| Codex CLI | `.agents/skills/`、`$meta-prompt-lite` / `$meta-prompt-pro`、可选路由 | `openai.yaml` 原生控制 `allow_implicit_invocation`（Lite 开 / Pro 关） |
| Codex 桌面端 | 项目或全局技能目录 + 新聊天 | 3 个合并阶段模块可降低多轮读取开销 |
| Claude Code | `.claude/skills/`、`/meta-prompt-lite` / `/meta-prompt-pro` | 按官方目录规范打包，连续对话与自动触发率待在客户端复测 |
| 其他 Agent Skills 宿主 | 导入 `meta-prompt-lite/` 与 `meta-prompt-pro/` | 若宿主忽略 `openai.yaml`，Pro 仍靠描述和正文首段拦截误触 |

## 接入前检查

1. 确认宿主能读取技能目录及其相对路径 `references/`（2.5.0 Pro 共 3 个文件）。
2. 若宿主支持只读子代理，AI 会优先静默查事实；不支持时用常规只读工具查证。
3. 单靠 `description` 在不同模型上的隐式触发稳定性仍有波动；重度用户可合并 `config/` 下的极简路由规则提升召回率。
4. 对真正需要技术强制的操作，使用宿主权限与审批机制，而非仅依赖自然语言约定。
5. 跨会话长期记忆依赖宿主的持久化能力与用户单独授权；计划确认不包含记忆授权。

## 参考

[Agent Skills 规范](https://agentskills.io/specification) · [Codex 技能](https://learn.chatgpt.com/docs/build-skills) · [Claude Code 技能](https://code.claude.com/docs/en/skills)
