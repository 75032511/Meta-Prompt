# 如何复测（2.5.0）

## 第一层 · 构建与离线校验

在 `v2.5/` 目录下运行：

```sh
python -m pip install -r tests/requirements.txt
python scripts/build.py
python tests/validate.py
```

校验器检查：YAML 与 `allow_implicit_invocation` 策略（Lite 开 / Pro 关）、共享段落唯一性、Pro 3 模块引用闭环、ZIP 清单/CRC/SHA-256/可复现重建、Markdown 渲染与本地链接、隐私路径泄漏扫描，并用 `trace.py` 回放全部预设流程轨迹（含前沿未清拦截、≥ 6 决策硬门槛、必经反方压测及变更重压测）。

## 第二层 · 人工标注对话事件

| 事件 | 含义 |
| --- | --- |
| `start:lite` / `start:pro` / `start:simple` / `start:skip` | 开始独立任务 |
| `risk`、`offer`、`accept`、`decline` | 风险识别、升级建议、接受或拒绝 |
| `known:键`、`answer:键` | 已知条件、已完成的独立实质决策（同一轮前沿可记多个） |
| `frontier-open`、`frontier-clear` | 决策树前沿尚有未闭环分支 / 已清空 |
| `stress-test` | Pro 已完成至少 1 轮反方压测前沿 |
| `options:层级`、`choose:层级` | 展示及选定交付层级（`medium` → `format` → `style`） |
| `route:direct` / `export` / `both` / `revise` | 提示词路径 |
| `plan`、`ack`、`confirm`、`change` | 提交计划、仅已读、明确同意、实质变更（会重置压测状态） |
| `run`、`export`、`check`、`fail`、`deliver` | 执行、导出、核验通过、未通过、交付 |
| `memory-consent`、`save` | 单独记忆授权与单次保存 |

## 第三层 · 可选 Codex CLI 探针（含 12 条隐式触发集）

```sh
# 新增前沿、依赖顺序、快捷确认与反方压测探针
python tests/live.py frontier-batch frontier-dep quick-yes pro-stress-test

# 12 条隐式自动触发探针（无 $ 前缀，含 mock-pptx 共存测试）
python tests/live.py implicit-hit-01 implicit-hit-02 implicit-hit-03 implicit-hit-04 implicit-hit-05
python tests/live.py implicit-skip-01 implicit-skip-02 implicit-skip-03 implicit-skip-04 implicit-skip-05
python tests/live.py implicit-combo-01 implicit-combo-02
```

注意：CLI 退出码 0 仅表示拿到回复，仍需人工检查是否输出了合规前沿卡片、是否避免误触/漏触以及是否守住压测与计划确认红线。
