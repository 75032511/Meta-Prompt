# 安装与迁移（2.5.0）

## 选择安装包

| 包 | 解压后使用 | 适合 |
| --- | --- | --- |
| `Meta-Prompt-Lite.zip` | `meta-prompt-lite/` | 日常默认唯一自动入口 |
| `Meta-Prompt-Pro.zip` | `meta-prompt-pro/`（含 3 个合并阶段模块） | 显式调用或由 Lite 升级进入 |
| `Meta-Prompt-Full.zip` | 上述两个目录、`config/` 与中文文档 | 推荐组合：日常 Lite，硬仗升 Pro |

源码仓库中这些包和已生成的技能目录都在 `dist/`。宿主扫描时，技能目录应直接包含 `SKILL.md`。

## 安装到项目或全局目录

| 工具 | 项目内放置位置 | 可选极简路由 | 启动示例 |
| --- | --- | --- | --- |
| Codex | `.agents/skills/` | [AGENTS.md.example](../config/AGENTS.md.example) → `AGENTS.md` | `$meta-prompt-lite 帮我规划这个需求` |
| Claude Code | `.claude/skills/` | [CLAUDE.md.example](../config/CLAUDE.md.example) → `CLAUDE.md` | `/meta-prompt-lite 帮我规划这个需求` |

个人全局安装时，Codex 可用 `~/.agents/skills/`，Claude Code 可用 `~/.claude/skills/`。由于 2.5.0 已关闭 Pro 的隐式自动触发，两个版本同时安装时不会再互相抢入口。

## 从 2.0.0 升级

1. **先删除旧的 `meta-prompt-pro/references/` 目录**，再复制 2.5.0 新版目录（避免旧的 6 个模块和新版 3 个模块混存）。
2. 若你曾合并过 `AGENTS.md` / `CLAUDE.md` 路由段落，替换为 2.5.0 的精简版（补充了专精 Skill 礼让条款）。
3. 若环境里装有类似 `skill-consent-router` 的前置强制审批 Skill，建议停用或改为仅高风险确认，避免多重门禁叠加。
4. 新开会话，使更新后的 `SKILL.md` 与 `openai.yaml` 生效。

## 验证安装

- 用模糊多步骤需求测试 Lite：应一次性给出 1～3 张带 `➡️ 推荐` 的前沿卡片，而不是直接开干或只问一个空泛问题。
- 用跨系统迁移/无回退高风险需求测试 Lite：首轮应点明具体风险并问「升级 Pro，还是继续 Lite？」；拒绝一次后不应重复推销。
- 显式调用 Pro 并在 6 大主干答完后催它出计划：应先发起 **1 轮反方压测前沿**，而不是跳过压测直接出计划。
- 计划出现后回复「我看到了」：必须继续等待明确确认。

## 退出和回退

本次临时关闭可说「本次跳过 Meta-Prompt」。彻底移除时，从指令文件移除对应路由段落，并将两个技能目录移出发现目录。详见 [兼容性说明](compatibility.md)。
