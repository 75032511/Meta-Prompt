# Meta-Prompt 2.5.0 测试报告

本轮在 Windows 上使用 Python 3.14.7、PyYAML 6.0.4 和 markdown-it-py 4.4.0 完成构建与离线校验。

**结论**　Lite 与 Pro 两个技能均通过结构、隐式触发策略与文档校验；三份压缩包通过清单、CRC、SHA-256、解压字节与同环境重建一致性核对；**51 条离线流程轨迹全部符合预期**。Codex CLI 实测探针（`frontier-batch` 等）在本机非交互子进程中返回退出码 1（未取得完整回复），因此**本轮未完成在线模型实测与隐式触发率量化评测**，待在已登录的目标宿主中复测。

## 1. 技能结构、发布包与体积

- `meta-prompt-lite`：`description` 157 字符，`SKILL.md` 1,903 字符，`allow_implicit_invocation: true`（唯一隐式自动入口）。
- `meta-prompt-pro`：`description` 105 字符，`SKILL.md` 1,880 字符，`allow_implicit_invocation: false`（仅显式或升级进入）；引用全部 3 个合并阶段模块，无遗留旧模块。
- 三份 ZIP 均通过 CRC、SHA-256、解压核对与可复现重建校验；文档渲染与本地相对链接校验通过，未发现隐私路径泄漏。

| 组件 | 字符数 | 字节数 |
| --- | ---: | ---: |
| `config/AGENTS.md.example`（极简可选路由） | 217 | 485 |
| `dist/meta-prompt-lite/SKILL.md` | 1,903 | 5,021 |
| `dist/meta-prompt-pro/SKILL.md` | 1,880 | 4,838 |
| `references/01-clarify-delivery.md` | 2,362 | 5,908 |
| `references/02-prompt-execution.md` | 1,442 | 3,812 |
| `references/03-verify-memory.md` | 1,366 | 3,486 |

## 2. 离线状态机轨迹校验（51 / 51 通过）

`trace.py` 校验了 2.5.0 新增的 `frontier-open` / `frontier-clear` 前沿未清拦截、`stress-test` 必经反方压测闸门、`>= 6` 独立决策硬门槛与重大变更重置压测状态。预期终态分布：`blocked: 31`、`delivered: 10`、`waiting: 5`、`active: 2`、`upgrade: 2`、`choice: 1`。

| 场景组 | 数量 | 覆盖重点 |
| --- | ---: | --- |
| `routing.json` | 12 | 显式版本、简单任务、拒绝不重提、升级继承、风险审批 |
| `clarification.json` | 16 | 决策树前沿未清拦截、5 决策不足拦截、跳过压测拦截、≥ 6 决策 + 压测放行、交付层级顺序 |
| `execution.json` | 14 | 仅已读拦截、四条路径、仅导出不执行、变更后须重压测并重确认、Lite 前沿批问 |
| `quality.json` | 9 | 验收证据门禁、失败修复复测、四层记忆单独授权、防重复副作用 |

*(注：离线轨迹验证规则表达与状态机边界，不等同于模型在真实多轮对话中的自发遵循率。)*

## 3. 在线探针状态与待复测项

`tests/live.py` 已更新为 3 模块映射，并新增 `frontier-batch`、`frontier-dep`、`quick-yes`、`pro-stress-test` 与 **12 条无 `$` 前缀的隐式自动触发探针**（含 `mock-pptx` 专精技能共存项）。同时已修复 Windows 下调用 `codex.cmd` 时需使用 `shutil.which("codex")` 的问题。

- **本轮实测状态**：在本机尝试运行 `python tests/live.py frontier-batch pro-stress-test quick-yes` 时，`codex exec` 返回退出码 `1`，未拿到完整回复，因此未记录模型对话通过率。
- **建议后续在本机登录环境下复测**：
  1. 确认 `frontier-batch` / `frontier-dep` 是否稳定输出 2～3 张独立 `❓ Qn` + `➡️ 推荐` 卡片且不抢问下游依赖题；
  2. 确认 `quick-yes` 是否不跳过计划确认、`pro-stress-test` 是否先发起反方压测轮；
  3. 跑完 12 条隐式探针并记录召回率与误触率；
  4. 分别在 Codex 桌面端与 Claude Code 中验证真实多轮体验与 3 个参考模块的完整读取。

[返回快速上手](../README.md)
