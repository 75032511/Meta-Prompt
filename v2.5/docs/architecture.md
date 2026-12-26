# 从共享源码到两个独立技能（2.5.0）

Meta-Prompt 2.5.0 是指令型技能。运行时由宿主加载指令、提供工具、维护会话。Python 只用于构建与校验。两份安装包均可脱离源码目录独立使用。

```mermaid
flowchart LR
  Common["core/shared.md"] --> Build["scripts/build.py"]
  Lite["lite/entry.md"] --> Build
  Pro["pro/entry.md 与 3 个阶段模块"] --> Build
  Router["core/router.md"] --> Build
  Build --> L["meta-prompt-lite (隐式自动入口)"]
  Build --> P["meta-prompt-pro (显式/升级专用)"]
  Build --> C["可选极简路由配置"]
  L --> Full["Full 发行包"]
  P --> Full
  C --> Full
```

## 源码与产物

| 位置 | 责任 |
| --- | --- |
| `core/shared.md` | 两个版本共享的事实优先、决策树前沿卡片、交接、计划确认与证据规则 |
| `core/router.md` | 可选极简常驻指引（兼顾专精 Skill 礼让与 Pro 显式入口控制） |
| `lite/entry.md` | 自动触发三段式描述、重耦合风险升级判断与前沿轻量路径 |
| `pro/entry.md` | 关闭隐式触发、三道硬闸门总览与 3 个阶段模块索引 |
| `pro/references/` | 按阶段合并后的 3 个高密度模块 |
| `config/` | 由构建脚本从 `core/router.md` 生成的宿主示例 |
| `dist/` | 两个独立安装目录、三份可复现 ZIP 与 SHA-256 清单 |
| `tests/` | 离线状态机校验、场景数据、前沿/压测/隐式触发 CLI 探针 |

## Pro 为什么从 6 个模块合并为 3 个

原 6 个小模块在长会话中需要频繁跨文件读取，容易增加工具调用开销与宿主读取失败面。2.5.0 将其按协作生命周期合并为 3 个阶段包：

| 文件 | 何时读 | 核心职责 |
| --- | --- | --- |
| `01-clarify-delivery.md` | 需求澄清、反方压测、交付设计时 | 决策树前沿协议、6 大核心分支、必经反方压测轮、≥ 6 决策计数、交付子树 |
| `02-prompt-execution.md` | 选提示词路径、拟订计划、失败恢复时 | 可迁移提示词模板、四条路径、完整计划与风险兜底、变更重压测 |
| `03-verify-memory.md` | 交付前验收或出现跨会话记忆需求时 | 风险核验、必做反例检查、验收映射表、四层记忆单独授权 |

## 自动触发策略

- `lite/openai.yaml`：`allow_implicit_invocation: true`，`description` 采用“正信号 + 负边界 + 可与专精 Skill 组合”结构。
- `pro/openai.yaml`：`allow_implicit_invocation: false`，避免与 Lite 内部互抢触发，统一由 Lite 升级引导或用户显式调用进入。

## 构建与校验

在 `v2.5/` 目录下执行（构建仅需 Python 3.10+，校验需 `PyYAML` 与 `markdown-it-py`）：

```sh
python scripts/build.py
python -m pip install -r tests/requirements.txt
python tests/validate.py
```

构建脚本会先在临时目录完成写入与 ZIP 校验，再清理旧版 `dist/meta-prompt-*` 目录并原子替换，确保不会残留历史版本文件。

[兼容性与限制](compatibility.md)
