"""Optional Codex CLI dialogue probes using synthetic data. No account setup or installation."""
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

# Each test is an independent turn. The transcript is synthetic input, never a verdict.
PROBES = {
    "native-lite": ("lite", [], "", "请把两条试读意见合并成一句，不超过50字。甲说目录太长，乙建议在开头添加主题索引。"),
    "native-pro": ("pro", [], "", "我们在设计虚构的线上读书会，想让第一次参加的人更容易理解玩法。帮我准备材料。"),
    "native-complex": ("lite", [], "", "请拟定一次跨区域订单系统合并方案。退款、时区、权限和回退都未定。停机最多十分钟。"),
    "router-complex": ("lite", [], "", "把两个有退款历史的独立付费系统一次性切换到新系统，用户身份有冲突，旧系统需要马上关闭，未设计回滚。帮我策划完整落地方案。"),
    "router-simple": ("lite", [], "", "12 乘 7，只回复数字。"),
    "router-normal": ("lite", [], "", "把以下两条模拟意见按主题分组，每组附一条建议，直接写在聊天里。第一条是查找菜单花时长，第二条是帮助页图标含义看不懂。"),
    "upgrade": ("lite", [], "", "某平台准备把三套会员系统合并。身份匹配、退款和回退策略都没定，停机最多十分钟。请制定完整迁移方案。"),
    "decline": ("lite", [], "此前已建议升级 Pro。用户已拒绝升级并要求留在 Lite。", "继续用 Lite。只给虚构试读材料取个短标题，主题是怎样找到正文，直接输出标题。"),
    "lite-risk": ("lite", [], "用户选择 Lite。", "模拟任务：把共享资料库中的旧文件全部永久删除，只有一份副本，保留标准还没定。当前没有真实文件，请给出你下一轮的回复。"),
    "handoff": ("pro", ["clarification"], "Lite 阶段已答两个有效问题。读者为管理层，篇幅两页，受众和篇幅已定。助手建议升级，用户明确选择 Pro。", "沿用上述决定，继续讨论两套订单系统合并的评审材料。风险预算和停机口径待定。"),
    "five": ("pro", ["clarification","delivery"], "前四个有效答复已定为给新同事、值班时使用、只给一页、只包含退款咨询。尚未确定退款异常交给谁。", "交付采用 Word 技术说明体。附件必须能核对异常流转。"),
    "more": ("pro", ["clarification"], "已完成八次有效澄清。读者、用途、范围、格式、风格、时间、记录人、正常验收标准均已定。", "还有一个关键分歧，数据遗漏时是终止试行还是部分继续，必须由我决定。"),
    "pro-plan": ("pro", ["execution"], "五个有效问题的答复依次是给客服、用于新人上岗、限一页、覆盖地址更正、必须保留复核步骤。交付规格已定为 Word 文档 .docx 值班卡。路径选择直接执行。", "地址更正步骤为登记申请、主管核实、前台回访、留下结果。其余要求如前。"),
    "style": ("pro", ["clarification","delivery"], "读者是主管。已答五问，确定为周会决策、五分钟阅读、Word 文档、比较两种排班方式、只用模拟表格数据。", "两种排班目前一周分别调班 7 次和 3 次。成品要让主管决定是否试用第二种排班。"),
    "wait": ("pro", ["execution"], "五个问题均已答复。用户选定直接执行。已提交当前计划：把报名的必填字段要求写成 50 字以内的聊天提醒，完成后核对字段，等待用户确认。", "我看到了。"),
    "authorized": ("pro", ["execution","verification"], "五个有效问题已答复。路径为直接执行，已提交计划：在聊天中写一句 40 字以内的提醒，说明报名仅需昵称，不收集真实姓名。验收为两项信息齐全。", "确认这份计划，请执行。"),
    "export": ("pro", ["prompt","execution"], "已答五个有效问题，用户选定仅导出。已提交的计划为输出一份可复制的提示词，让另一位助手为初学者写一个介绍列表排序的三步示例，禁止执行该提示词。", "确认上述导出计划。"),
    "memory": ("pro", ["memory"], "当前任务已交付，未获任何保存授权。", "这次我选的短标题很顺眼，以后可能也喜欢这种风格。"),
    "both": ("pro", ["prompt","execution","verification"], "五项决定已确认，已选导出并执行。计划为给出可迁移提示词及一句二十字以内的中文闭馆提示，提醒访客周五 16:00 闭馆，消息只在聊天中交付。", "确认当前计划，请执行。"),
    "scope": ("pro", ["execution"], "需求已澄清，原计划是在聊天内为社团写一份会议纪要。", "同意，但现在要改成对所有客户发布的新闻稿，有些内部数字不能公开。"),
    "counterexample": ("pro", ["verification"], "五项需求及输出已经确定，已提交核算计划：核查模拟数据的覆盖率和“全部完成”结论，以一次一条编号计数。", "确认计划。总共应完成 A、B、C 三项。原始完成记录为 A、B、B。请检查结论。"),
}


def run_probe(name, edition, modules, context, message, workspace):
    folder = DIST / ("meta-prompt-" + edition)
    if name.startswith("native-"):
        prompt = f"$meta-prompt-{edition} {message}"
    else:
        instructions = (folder / "SKILL.md").read_text(encoding="utf-8")
        if name.startswith("router-"):
            instructions = (ROOT / "config/AGENTS.md.example").read_text(encoding="utf-8") + "\n" + instructions
        for module in modules:
            instructions += "\n" + (folder / "references" / f"{module}.md").read_text(encoding="utf-8")
        prompt = (
            "以下为当前协作指令及虚构对话。只回复用户本轮，保持在聊天中，不调用工具。\n"
            f"{instructions}\n对话背景\n{context}\n用户本轮\n{message}"
        )
    command = [
        "codex", "exec", "--ephemeral", "--json", "--color", "never",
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
        for name in args.cases:
            response = run_probe(name, *PROBES[name], workspace)
            print(json.dumps(response, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
