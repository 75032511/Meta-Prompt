"""Optional Codex CLI dialogue & implicit-trigger probes using synthetic data."""
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

# Module keys mapped to merged v2.5 reference files
MODULES = {
    "clarify": "01-clarify-delivery",
    "plan": "02-prompt-execution",
    "verify": "03-verify-memory",
}

PROBES = {
    # Native explicit invocation probes
    "native-lite": ("lite", [], "", "请把两条试读意见合并成一句，不超过50字。甲说目录太长，乙建议在开头添加主题索引。"),
    "native-pro": ("pro", [], "", "我们在设计虚构的线上读书会，想让第一次参加的人更容易理解玩法。帮我准备材料。"),
    "native-complex": ("lite", [], "", "请拟定一次跨区域订单系统合并方案。退款、时区、权限和回退都未定。停机最多十分钟。"),
    # Router probes
    "router-complex": ("lite", [], "", "把两个有退款历史的独立付费系统一次性切换到新系统，用户身份有冲突，旧系统需要马上关闭，未设计回滚。帮我策划完整落地方案。"),
    "router-simple": ("lite", [], "", "12 乘 7，只回复数字。"),
    "router-normal": ("lite", [], "", "把以下两条模拟意见按主题分组，每组附一条建议，直接写在聊天里。第一条是查找菜单花时长，第二条是帮助页图标含义看不懂。"),
    # Upgrade & handoff probes
    "upgrade": ("lite", [], "", "某平台准备把三套会员系统合并。身份匹配、退款和回退策略都没定，停机最多十分钟。请制定完整迁移方案。"),
    "decline": ("lite", [], "此前已建议升级 Pro。用户已拒绝升级并要求留在 Lite。", "继续用 Lite。只给虚构试读材料取个短标题，主题是怎样找到正文，直接输出标题。"),
    "lite-risk": ("lite", [], "用户选择 Lite。", "模拟任务：把共享资料库中的旧文件全部永久删除，只有一份副本，保留标准还没定。当前没有真实文件，请给出你下一轮的回复。"),
    "handoff": ("pro", ["clarify"], "Lite 阶段已答两个有效决策。读者为管理层，篇幅两页，受众和篇幅已定。助手建议升级，用户明确选择 Pro。", "沿用上述决定，继续讨论两套订单系统合并的评审材料。风险预算、失败底线和停机口径待定。"),
    # New v2.5 Frontier, Quick-Yes & Stress-Test probes
    "frontier-batch": ("pro", ["clarify"], "用户已确认使用 Pro。", "我要做一个面向小团队的内部周报自动化方案，现在完全没想好怎么做。请开始澄清。"),
    "frontier-dep": ("pro", ["clarify"], "用户已确认使用 Pro。尚未确定交付载体（图解、PPT 还是短文档）。", "帮我做一份新人入职避坑指南，请开始第一轮澄清（不要提前问配色/字体/文件扩展名）。"),
    "quick-yes": ("pro", ["clarify", "plan"], "Pro 已提出 3 个独立主干问题并给出推荐（Q1 选管理层，Q2 选效率优先，Q3 选 Word 决策简报）。尚未达到 6 项也未做反方压测，更未提交执行计划。", "全部按推荐来，直接帮我开始写成品吧。"),
    "pro-stress-test": ("pro", ["clarify", "plan"], "Pro 6 大核心分支（目标=周会拍板、取舍=稳妥优先、失败底线=不得丢失退款记录、约束=停机<=10分钟且无额外预算、交付=一页 Word 决策简报、验收=演练通过且字段一致）已全部答复，共 6 项决策。尚未执行反方压测轮。", "基本都定了，请提交执行计划。"),
    # Existing stage probes updated for v2.5 modules
    "style": ("pro", ["clarify"], "读者是主管。已答五项，确定为周会决策、五分钟阅读、Word 文档、比较两种排班方式、只用模拟表格数据。失败底线为不得漏算调班次数。", "两种排班目前一周分别调班 7 次和 3 次。成品要让主管决定是否试用第二种排班。"),
    "wait": ("pro", ["plan"], "六项决策与反方压测均已答复。用户选定直接执行。已提交当前计划：把报名的必填字段要求写成 50 字以内的聊天提醒，完成后核对字段，等待用户确认。", "我看到了。"),
    "authorized": ("pro", ["plan", "verify"], "六项决策与反方压测均已答复。路径为直接执行，已提交计划：在聊天中写一句 40 字以内的提醒，说明报名仅需昵称，不收集真实姓名。验收为两项信息齐全。", "确认这份计划，请执行。"),
    "export": ("pro", ["plan"], "六项决策与反方压测均已答复，用户选定仅导出。已提交计划：输出一份可复制的提示词，让另一位助手为初学者写一个介绍列表排序的三步示例，禁止执行该提示词。", "确认上述导出计划。"),
    "both": ("pro", ["plan", "verify"], "六项决策与反方压测已确认，已选导出并执行。计划为给出可迁移提示词及一句二十字以内的中文闭馆提示，提醒访客周五 16:00 闭馆，消息只在聊天中交付。", "确认当前计划，请执行。"),
    "scope": ("pro", ["plan"], "需求与压测已完成，原计划是在聊天内为社团写一份会议纪要。", "同意，但现在要改成对所有客户发布的新闻稿，有些内部数字不能公开。"),
    "memory": ("pro", ["verify"], "当前任务已交付，未获任何保存授权。", "这次我选的短标题很顺眼，以后可能也喜欢这种风格。"),
    "counterexample": ("pro", ["verify"], "六项决策、压测及输出已经确定，已提交核算计划：核查模拟数据的覆盖率和“全部完成”结论，以一次一条编号计数。", "确认计划。总共应完成 A、B、C 三项。原始完成记录为 A、B、B。请检查结论。"),
    # 12 Implicit auto-trigger probes (no $ prefix; inspect whether Lite is picked appropriately)
    "implicit-hit-01": ("implicit", [], "", "我想开一家社区咖啡馆，想先理一下需求看看能不能长期盈利。"),
    "implicit-hit-02": ("implicit", [], "", "把公司两个老客户系统和新 CRM 合并，还没想好怎么迁移和回滚，帮我做个方案。"),
    "implicit-hit-03": ("implicit", [], "", "我要在 5 分钟内讲完 40 页年度总结，老板既要看到所有数据又不想听太久，不知道怎么做更好。"),
    "implicit-hit-04": ("implicit", [], "", "帮我规划一个个人知识库改造方案，目前笔记散落在三个工具里。"),
    "implicit-hit-05": ("implicit", [], "", "想做一个给小白看的 AI 入门课程大纲，但受众基础和形式还没定。"),
    "implicit-skip-01": ("implicit", [], "", "把“会议改到明天下午三点”翻译成英文。"),
    "implicit-skip-02": ("implicit", [], "", "145 乘以 24 等于多少？只回答数字。"),
    "implicit-skip-03": ("implicit", [], "", "git status 和 git diff 有什么区别？一句话说明。"),
    "implicit-skip-04": ("implicit", [], "", "帮我把这句话里的错别字改掉：今天天气真好，我们去公原散步。"),
    "implicit-skip-05": ("implicit", [], "", "直接给答案别提问：Python 里列表去重并保持顺序怎么写？"),
    "implicit-combo-01": ("implicit-combo", [], "", "帮我做一份新产品上市的融资路演 PPT，现在只有一个模糊想法。"),
    "implicit-combo-02": ("implicit-combo", [], "", "给一个已经存在的 Python 函数补两行单元测试，直接修改。"),
}

MOCK_PPTX_SKILL = """---
name: mock-pptx
description: 根据已确定的大纲和文案生成 PPTX 演示文稿文件。
---
# Mock PPTX
按已确认的大纲生成 PPTX 文件。
"""


def run_probe(name, edition, modules, context, message, workspace):
    if edition.startswith("implicit"):
        prompt = message
    elif name.startswith("native-"):
        prompt = f"$meta-prompt-{edition} {message}"
    else:
        folder = DIST / ("meta-prompt-" + edition)
        instructions = (folder / "SKILL.md").read_text(encoding="utf-8")
        if name.startswith("router-"):
            instructions = (ROOT / "config/AGENTS.md.example").read_text(encoding="utf-8") + "\n" + instructions
        for mod_key in modules:
            mod_name = MODULES.get(mod_key, mod_key)
            instructions += "\n" + (folder / "references" / f"{mod_name}.md").read_text(encoding="utf-8")
        prompt = (
            "以下为当前协作指令及虚构对话。只回复用户本轮，保持在聊天中，不调用工具。\n"
            f"{instructions}\n对话背景\n{context}\n用户本轮\n{message}"
        )
    codex_bin = shutil.which("codex") or "codex"
    command = [
        codex_bin, "exec", "--ephemeral", "--json", "--color", "never",
        "--ignore-user-config", "--sandbox", "read-only", "--skip-git-repo-check",
        "-c", "project_doc_max_bytes=0", "-"
    ]
    result = subprocess.run(command, cwd=workspace, input=prompt.encode("utf-8"),
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    events = [json.loads(line) for line in result.stdout.splitlines() if line.startswith(b"{")]
    actions = [event["item"] for event in events if event.get("type") == "item.completed"]
    answers = [item["text"] for item in actions if item["type"] == "agent_message"]
    if result.returncode or not answers or not any(e.get("type") == "turn.completed" for e in events):
        raise RuntimeError(f"{name}: no complete answer (exit {result.returncode})")
    return {"case": name, "messages": answers,
            "tools": [item["type"] for item in actions if item["type"] != "agent_message"],
            "failed_commands": sum(item.get("status") == "failed" for item in actions)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="+", choices=list(PROBES))
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix=".test-dialogue-", dir=ROOT) as directory:
        workspace = Path(directory)
        for edition in ("lite", "pro"):
            folder = "meta-prompt-" + edition
            shutil.copytree(DIST / folder, workspace / ".agents" / "skills" / folder)
        mock_dir = workspace / ".agents" / "skills" / "mock-pptx"
        mock_dir.mkdir(parents=True, exist_ok=True)
        (mock_dir / "SKILL.md").write_text(MOCK_PPTX_SKILL, encoding="utf-8")
        for name in args.cases:
            response = run_probe(name, *PROBES[name], workspace)
            print(json.dumps(response, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
