# 安装与迁移

## 选择安装包

| 包 | 解压后使用 | 适合 |
| --- | --- | --- |
| `Meta-Prompt-Lite.zip` | `meta-prompt-lite/` | 日常任务，当前工具和会话内偏好足够 |
| `Meta-Prompt-Pro.zip` | `meta-prompt-pro/`，包括 `references/` | 希望主动调用深度协作 |
| `Meta-Prompt-Full.zip` | 上述两个目录、`config/` 和中文说明 | 希望先用 Lite，按需升级 |

源码仓库中这些包和已生成的技能目录都在 `dist/`。完整包解压后，分别复制两个技能文件夹。宿主扫描时，技能名称所在的那一层目录应直接包含 `SKILL.md`。

## 安装到一个项目

1. 选择下表中的一处路径，复制需要的技能目录。表中以 Lite 为例，安装 Pro 时把末尾目录名换成 `meta-prompt-pro`。
2. 如需自动推荐，打开对应配置示例，把里面的协作段落合并到项目实际加载的指令文件。保留其他项目约定，避免重复追加同一段。
3. 打开新会话，用技能选择器或命令检查入口。先试日常任务，再试复杂任务，最后体验一次拒绝升级或显式进入 Pro。

| 工具 | 项目内放置位置 | 可选配置 | 启动示例 |
| --- | --- | --- | --- |
| Codex | `.agents/skills/meta-prompt-lite/` | [AGENTS.md.example](../config/AGENTS.md.example) → 项目 `AGENTS.md` | `$meta-prompt-lite 帮我概括这三条反馈` |
| Claude Code | `.claude/skills/meta-prompt-lite/` | [CLAUDE.md.example](../config/CLAUDE.md.example) → 项目 `CLAUDE.md` | `/meta-prompt-lite 帮我概括这三条反馈` |

若要用于个人所有项目，Codex 可用 `~/.agents/skills/`，Claude Code 可用 `~/.claude/skills/`。其他支持 Agent Skills 的工具使用各自的技能导入入口。项目规则的支持情况以宿主文档为准。[Codex 官方说明](https://learn.chatgpt.com/docs/build-skills) · [Claude Code 官方说明](https://code.claude.com/docs/en/skills)

## 从单版本迁移

在一个独立项目中试用。旧版可能还通过个人指令指定了旧技能的绝对路径，或要求所有复杂任务强制等待计划确认。切换时先备份这些规则，确认只替换属于旧版 Meta-Prompt 的段落，保留其他约定。若项目指令有覆盖文件，检查实际加载的版本。旧版原件建议保留以便回退。

常驻示例把旧称映射到 Pro，这是自然语言兼容提示。宿主命令菜单中的正式入口仍是新版的两个名称。旧版仍安装时，显式输入旧命令可能直接选中旧版，建议使用完整的新名称。

## 验证安装

- 手动选择 Lite，要求将两条意见合成一句话。检查是否简洁完成。
- 用一个有跨系统依赖和高返工代价的虚构任务测试自动推荐。看到建议后先回复「继续 Lite」。同一风险下应继续 Lite。
- 手动选择 Pro，观察它是否只问当前未明确的关键问题。计划出现后回复「我看到了」，下一轮应继续等待。
- 遇到无法读取参考文件时，检查 `references/` 是否完整、宿主是否允许读取技能文件、是否存在同名安装。完整流程的可用性取决于宿主能力。[兼容性说明](compatibility.md)

## 退出和回退

本次临时关闭可说「本次跳过 Meta-Prompt」。如果要彻底移除，先从项目指令移除这次追加的段落，再把对应技能文件夹移出发现目录，开启新会话。已授权保存在其他位置的个人记忆，须使用对应宿主的管理入口单独处理。
