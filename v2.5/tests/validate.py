"""Check v2.5 artifacts, decisions and synthetic event traces. Use Python 3.10+."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build import DIST, EDITION_NAMES, assemble, make_zip, routing_examples
from trace import check_trace, TraceViolation


def verify(ok, message):
    if not ok:
        raise ValueError(message)


def check_skill(edition):
    name = f"meta-prompt-{edition}"
    skill = DIST / name
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    verify(front, f"No front matter in {name}")
    meta = yaml.safe_load(front[1])
    verify(meta["name"] == name and len(name) <= 64, "Wrong skill name or directory")
    verify(0 < len(meta["description"]) <= 1024, "Description length outside specification")
    ui = yaml.safe_load((skill / "agents/openai.yaml").read_text(encoding="utf-8"))
    verify(ui["interface"]["display_name"] == "Meta-Prompt " + edition.title(), "Unexpected label")
    verify(25 <= len(ui["interface"]["short_description"]) <= 64,
           f"Unexpected subtitle length ({len(ui['interface']['short_description'])})")
    expected_implicit = edition == "lite"
    verify(ui["policy"]["allow_implicit_invocation"] is expected_implicit,
           f"{name}: expected allow_implicit_invocation={expected_implicit}")
    verify("{{SHARED}}" not in text and text.count("## 共同约定") == 1, "Missing or repeated core")
    verify(text.count("\n") < 500 and "\\*" not in text and "\\-" not in text, "Unexpected markup")
    if edition == "pro":
        refs = {f.relative_to(skill).as_posix() for f in (skill / "references").glob("*.md")}
        verify(len(refs) == 3 and refs == set(re.findall(r"\((references/[^)]+)\)", text)),
               f"Missing or unreferenced Pro module: {sorted(refs)}")
    print(f"{name}: description {len(meta['description'])} chars, entry {len(text)} chars, implicit={expected_implicit}")


def check_packages():
    expected, packages = assemble()
    for name, contents in expected.items():
        verify((DIST / name).read_bytes() == contents, f"Outdated file {name}")
    for edition in EDITION_NAMES:
        directory = DIST / f"meta-prompt-{edition}"
        actual = {p.relative_to(DIST).as_posix() for p in directory.rglob("*") if p.is_file()}
        verify(actual == set(packages[f"Meta-Prompt-{edition.title()}.zip"]), "Stale installed files")
    for name, contents in routing_examples().items():
        verify((ROOT / name).read_bytes() == contents, f"Stale example {name}")
    checksums = {}
    for line in (DIST / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        checksums[name] = digest
    verify(set(checksums) == set(packages), "Checksum list mismatch")
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".test-archive-") as temp:
        for name, files in packages.items():
            path = DIST / name
            verify(sha256(path.read_bytes()).hexdigest() == checksums[name], "Incorrect checksum")
            with ZipFile(path) as archive:
                verify(sorted(files) == archive.namelist(), "Archive inventory mismatch")
                verify(archive.testzip() is None, "CRC verification failed")
                extracted = Path(temp) / path.stem
                archive.extractall(extracted)
                for rel, contents in files.items():
                    verify((extracted / rel).read_bytes() == contents, f"Wrong file {rel}")
            rebuilt = Path(temp) / name
            make_zip(rebuilt, files)
            verify(rebuilt.read_bytes() == path.read_bytes(), "Rebuild mismatch")
            print(f"{name}: {len(files)} entries, CRC / SHA-256 / extracted bytes / rebuild match")


def check_docs():
    markdown = MarkdownIt("commonmark").enable("table")
    private = re.compile(r"(?i)[A-Z]:[\\/]Users[\\/]|[A-Z]:[\\/]AI[\\/]|/home/[^/]+/|"
                         r"\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b|<codex_delegation>")
    docs = [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *DIST.glob("meta-prompt-*/*.md"),
            *DIST.glob("meta-prompt-*/references/*.md"), *ROOT.glob("tests/*.md")]
    links = 0
    for path in docs:
        text = path.read_text(encoding="utf-8")
        verify(not private.search(text), f"Possible private contents in {path.name}")
        if path.name == "SKILL.md":
            text = text.split("---", 2)[2]
        verify("<h1>" in markdown.render(text), f"Missing title in {path}")
        for token in markdown.parse(text):
            for child in token.children or []:
                if child.type != "link_open":
                    continue
                ref = urlsplit(child.attrGet("href"))
                if ref.scheme or ref.netloc:
                    continue
                target = (path.parent / unquote(ref.path)).resolve() if ref.path else path
                verify(target.is_relative_to(ROOT) and target.is_file(), f"Broken link {ref.path}")
                links += 1
    print(f"{len(docs)} Markdown documents rendered, {links} local links resolved")


def check_scenarios():
    seen = set()
    totals = Counter()
    for path in sorted((ROOT / "tests/cases").glob("*.json")):
        rows = json.loads(path.read_text(encoding="utf-8"))
        for case in rows:
            cid = case["id"]
            verify(cid not in seen and case["request"] and case["expected"], "Duplicate or incomplete case")
            seen.add(cid)
            try:
                outcome = check_trace(case["events"])
            except TraceViolation as error:
                if str(error).startswith("Unknown event:"):
                    raise
                outcome = "blocked"
            verify(outcome == case["state"], f"{cid}: expected {case['state']}, got {outcome}")
            totals[outcome] += 1
        print(f"{path.name}: {len(rows)} preset event traces passed")
    verify(len(seen) >= 45, "Expected at least 45 scenarios")
    print(f"Offline traces: {len(seen)}. Expected outcomes: {dict(totals)}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trace", type=Path, help="Check an additional reviewed JSON event list")
    args = parser.parse_args()
    for edition in EDITION_NAMES:
        check_skill(edition)
    check_packages()
    check_docs()
    check_scenarios()
    if args.trace:
        print(check_trace(json.loads(args.trace.read_text(encoding="utf-8"))))


if __name__ == "__main__":
    main()
