# 兼容性与限制

| 环境 | 可用入口 | 本轮证据 |
| --- | --- | --- |
| Codex CLI | 项目技能目录、显式技能命令、可选路由规则 | 本地项目副本做了调用测试。Pro 参考文件的运行时读取受限。详见 [报告](test-report.md) |
| Codex 桌面端 | 按 [安装说明](installation.md) 启用项目技能并开新聊天 | 已完成 2 条项目级隔离聊天、共 28 轮，Pro 入口与 6 个模块均完整读取。详见 [报告](test-report.md) |
| Claude Code | 项目或个人技能目录，使用斜杠命令 | 按官方目录规范准备，待在实际客户端复测 |
| 其他 Agent Skills 工具 | 复制技能文件夹，依宿主方式选择 | 需要核实技能发现、相对文件读取和长会话行为 |

## 接入前检查

1. 确认宿主能读取技能目录及其相对路径。Pro 在不同阶段需要读取 `references/` 下的文件。
2. 常驻路由只有在宿主实际加载该指令时才起作用。宿主可通过技能描述自行匹配。旧版个人规则可能和项目规则同时生效，先查版本和当前指令来源。
3. 确认宿主能生成要求的文件。例如只有文本能力时，先说明可以提供的文本或制作指引，重新确认交付物。
4. 对真正需要技术强制的操作，使用宿主权限和审批。模型可以漏读、误判或受到其他上下文影响。它声明「已启用」只能说明它这样回应，仍应核对可见的实际行为和工具证据。
5. 本项目提供记忆使用约定。跨会话记忆依赖宿主的保存接口、用户授权和读取范围。授权计划与授权保存偏好各自独立。

## 参考

[Agent Skills 规范](https://agentskills.io/specification) · [Codex 技能](https://learn.chatgpt.com/docs/build-skills) · [Codex 指令加载](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Claude Code 技能](https://code.claude.com/docs/en/skills) · [Claude Code 记忆](https://code.claude.com/docs/en/memory)
