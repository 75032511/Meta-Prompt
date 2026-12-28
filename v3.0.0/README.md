# Meta-Prompt 3.0.0 安装与回退

[仓库首页](../README.md) · [English overview](../README.en.md) · [版本说明](RELEASE_NOTES.md)

1. 选择 [Lite](dist/Meta-Prompt-3.0.0-Lite.zip?raw=true)、[Pro](dist/Meta-Prompt-3.0.0-Pro.zip?raw=true) 或 [Full](dist/Meta-Prompt-3.0.0-Full.zip?raw=true)，用 [SHA-256 清单](dist/SHA256SUMS.txt) 核对下载文件。
2. 将解压的完整 `meta-prompt-lite` 或 `meta-prompt-pro` 目录放入 Codex 项目的 `.agents/skills/` 下。Full 包含两套技能。
3. 以 `$meta-prompt-lite` 或 `$meta-prompt-pro` 显式调用。Lite 可隐式触发，Pro 需要点名或同意切换。其他 Agent Skills 宿主使用各自的技能目录。
4. 更换版本时，把同名旧技能移出加载路径并保留副本。回退时把该副本放回加载路径。旧版安装包见 [2.5.0](../v2.5/README.md)。

日常明确任务用 Lite。复杂决策、状态恢复和工程核对可用 Pro。两版会在需要用户选择时使用问答卡片。对于 Pro，「按推荐」只确认选项，当前执行计划仍需单独批准。

可浏览源码位于 [Lite](dist/meta-prompt-lite/SKILL.md) 和 [Pro](dist/meta-prompt-pro/SKILL.md) 两个目录。Pro 内的可选核验工具需 Python 3.10 或更高版本。
