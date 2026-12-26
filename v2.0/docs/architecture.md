# 从共享源码到两个独立技能

Meta-Prompt 2.0 是指令型技能。运行时由宿主加载指令、提供工具、维护会话。Python 只用于构建和测试。两份安装包都能脱离源码目录加载。

```mermaid
flowchart LR
  Common["core/shared.md"] --> Build["scripts/build.py"]
  Lite["lite/entry.md"] --> Build
  Pro["pro/entry.md 与六份参考文件"] --> Build
  Router["core/router.md"] --> Build
  Build --> L["meta-prompt-lite"]
  Build --> P["meta-prompt-pro"]
  Build --> C["可选宿主配置"]
  L --> Full["Full 发行包"]
  P --> Full
  C --> Full
```

## 源码与产物

| 位置 | 责任 |
| --- | --- |
| `core/shared.md` | 两个版本都需要的需求继承、事实边界、执行许可和验收 |
| `core/router.md` | 可选常驻指引。控制默认入口与升级选择 |
| `lite/entry.md` | 风险判断、升级与拒绝后的行为、直接处理路径 |
| `pro/entry.md` | 深度协作顺序、关键确认条件和参考文件索引 |
| `pro/references/` | 按阶段组织的具体做法与模板 |
| `config/` | 由构建脚本从通用指引生成的宿主示例 |
| `dist/` | 两份独立安装目录、三份 ZIP 和 SHA-256 清单 |
| `tests/` | 离线校验器、场景数据、可选 CLI 对话探针 |

## Pro 为什么拆成六个模块

常用的停止条件保留在入口。具体方法按当前阶段读取，避免一次性附上全部材料。模板与使用方法放在同一文件，减少跨文件查找。

| 文件 | 何时读 | 产出 |
| --- | --- | --- |
| `clarification.md` | 识别意图、发现遗漏、收到约束变化时 | 已定需求、决策记录和下一问 |
| `delivery.md` | 需要决定实际交付物时 | 媒介、格式、风格的逐轮选择 |
| `prompt.md` | 选择提示词路径时 | 结构化要求或可迁移提示词 |
| `execution.md` | 拟订计划、安排工具、失败恢复时 | 可审阅计划、执行范围与恢复条件 |
| `verification.md` | 提交成果前 | 与成功标准逐项对应的证据 |
| `memory.md` | 出现跨会话偏好或记忆管理需求时 | 具体范围、授权和保存结果 |

## 构建与检查

在源码根目录执行以下命令。构建只依赖 Python 3.10 或更新版本。校验额外使用 PyYAML 和 markdown-it-py。

```sh
python scripts/build.py
python -m pip install -r tests/requirements.txt
python tests/validate.py
```

构建时将共享段落嵌入两个入口，只把明确列出的文件打包。生成物先在项目内的临时目录完成写入和 ZIP 检查，再逐文件替换，校验器会发现中断产生的新旧文件混用。重新构建可恢复完整输出。发布前在同一环境重建并对照清单，压缩库版本差异可能改变二进制结果。

## 设计边界

每次升级需要用户选择。模型根据会话继承已明确的事实与决定。若宿主无法直接切换，就生成简短上下文摘要，让用户通过目标入口接续。单独安装 Lite 时，Pro 的能力需要另行安装。若只安装 Pro，用户可直接手动启动它。

技能只规定何时需要能力、允许使用的范围以及如何核验结果。工具的供应、权限强制、持久化与委派支持由运行环境决定。[兼容性与限制](compatibility.md)
