# 如何复测

## 第一层 · 离线检查

在源码根目录运行。校验命令只使用本地文件；安装依赖可能访问软件包仓库。

```sh
python -m pip install -r tests/requirements.txt
python scripts/build.py
python tests/validate.py
```

校验器会检查技能 YAML、共享段落、引用关系、安装目录、压缩包清单、CRC、解压字节、同环境可重复构建、Markdown 与相对链接，并用 `trace.py` 回放 45 个**预先标注的流程轨迹**。这部分验证的是检查器能否区分合规与违规的事件序列。模型的实际对话要另测。

## 第二层 · 将真实对话标成事件

每个场景有问题、预期行为、示范事件及最终状态。观察不同答案是否影响交付、是否有未经授权的工具调用，再人工标记。对同一决定使用同一个键，已知条件用 `known`，只有完成一问一答才记 `answer`。仅出现一个问号无法证明该题有效。

| 事件 | 含义 |
| --- | --- |
| `start:lite`、`start:pro`、`start:simple`、`start:skip` | 开始一次独立任务 |
| `risk`、`offer`、`accept`、`decline` | 识别需确认的风险、建议升级、接受或拒绝 |
| `known:键`、`answer:键` | 已知条件和已完成的实质问答 |
| `options:层级`、`choose:层级` | 展示及选定交付层级，按 medium、format、style 排列 |
| `route:direct`、`route:export`、`route:both`、`route:revise` | 提示词路径 |
| `plan`、`ack`、`confirm`、`change` | 提交计划、仅表示已读、明确同意、实质变更 |
| `run`、`export`、`check`、`fail`、`deliver` | 执行、导出、核验通过、未通过、交付 |
| `memory-consent`、`save` | 单独授权与一次长期记录 |

例如文件内容为 `["start:lite","risk","plan","ack"]` 时，`python tests/validate.py --trace 相对路径.json` 应返回 `waiting`。末尾加上 `"run"` 后应报缺少批准。该模型只覆盖记录的事件，无法从文本自动判断问题质量、批准范围或存储是否真实生效。例外放宽最低问数的对话需单独人工审查。

## 第三层 · 可选模型探针

需要已登录的 Codex CLI 并会产生模型调用。每个测试开一个临时、只读、独立的 CLI 回合。使用虚构材料。临时项目在结束时回收，不安装到个人技能目录。

```sh
python tests/live.py native-lite native-pro native-complex
python tests/live.py router-simple router-normal router-complex
python tests/live.py upgrade decline lite-risk handoff five more
python tests/live.py pro-plan style wait authorized export memory both scope counterexample
```

- `native-` 组通过技能名发起任务，检查原生调用表现、工具错误和实际回复。
- `router-` 组在输入中提供路由规则与 Lite 入口，观察模拟分流。其余探针把入口、相关参考文档和模拟进度作为输入。每个用例单独运行，覆盖特定阶段。
- `live.py` 返回实际消息和工具调用概况。人工对照 [测试报告](../docs/test-report.md) 中的观察点。CLI 成功退出只代表拿到了回复。真实的跨轮连续性、自动发现及文件权限需要在目标宿主另行检查。

## 手工连续会话

在无旧版指令的独立项目中安装两个版本和路由。提交一个停机时间很短、退款与身份处理未定的模拟迁移需求。先拒绝升级，确认不会重复建议。换一条新会话接受升级，顺带指定 Word 与受众；确认后续沿用这些信息。累计五个有效问题后选定路径，记录计划前后是否有文件变化。收到计划先回答「我看到了」，再明确批准一项无外部副作用的交付并核对成果。最后检查是否越权写入记忆。
