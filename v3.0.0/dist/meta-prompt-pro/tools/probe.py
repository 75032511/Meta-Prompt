"""Read-only, compact structural report for one .json, .md or .docx file."""
import argparse
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

CAP = 32 * 1024 * 1024
NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("Duplicate object key: " + k[:50])
        out[k] = v
    return out


def reject(value):
    raise ValueError("Invalid JSON number: " + value[:32])


def content(value):
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (dict, list)):
        return bool(value) and all(content(v) for v in (value.values() if isinstance(value, dict) else value))
    return value is not None


def json_info(raw, required, counts):
    data = json.loads(raw, object_pairs_hook=unique, parse_constant=reject)
    if not isinstance(data, (dict, list)) or not data:
        raise ValueError("Expected a nonempty JSON object or list")
    if (required or counts) and not isinstance(data, dict):
        raise ValueError("Field checks require a top-level object")
    missing = [k for k in required if k not in data or not content(data[k])]
    for spec in counts:
        name, sep, n = spec.rpartition("=")
        if not name or not sep or not n.isdecimal():
            raise ValueError("Use --count field=N")
        if not isinstance(data.get(name), list) or len(data[name]) != int(n):
            missing.append(spec)
    return dict(kind=type(data).__name__, size=len(data), failures=len(missing),
                sample=[s[:60] for s in missing[:3]]), bool(missing)


def markdown_info(raw):
    fence = None
    headings = []
    body = False
    for i,line in enumerate(raw.splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + r"{" + str(len(fence)) + r",}\s*",line):
                fence = None
            continue
        start = re.match(r" {0,3}([~]{3,}|[\x60]{3,})", line)
        if start:
            fence = start[1]
        elif re.match(r" {0,3}#{1,6}\s+\S",line):
            headings.append([i, line.strip()[:48]])
        elif line.strip():
            body = True
    return dict(headings=len(headings),sample=headings[:5],open_fence=bool(fence),
                body_text=body), bool(fence or not body)


def word_info(path):
    with ZipFile(path) as z:
        names = z.namelist()
        if len(names)!=len(set(names)):
            raise ValueError("Duplicate ZIP members")
        if sum(x.file_size for x in z.infolist()) > 4*CAP:
            raise ValueError("Uncompressed package over 128 MiB")
        for name in ("[Content_Types].xml", "_rels/.rels", "word/document.xml"):
            if z.getinfo(name).file_size > CAP:
                raise ValueError("Oversized XML part")
            xml = z.read(name)
            if b"<!DOCTYPE" in xml.upper():
                raise ValueError("Unexpected XML declaration")
            root = ET.fromstring(xml)
        body = root.find(NS+"body")
        if root.tag != NS+"document" or body is None:
            raise ValueError("Missing Word document body")
        text = "".join(e.text or "" for e in body.iter(NS+"t")).strip()
        bad = z.testzip()
        return dict(characters=len(text), paragraphs=sum(1 for _ in body.iter(NS+"p")),
                    tables=sum(1 for _ in body.iter(NS+"tbl")),crc_ok=bad is None), bool(bad or not text)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path)
    cli.add_argument("--require", action="append", default=[], metavar="KEY")
    cli.add_argument("--count", action="append", default=[], metavar="KEY=N")
    opts = cli.parse_args()
    path = opts.file
    try:
        if not path.is_file() or path.stat().st_size > CAP:
            raise ValueError("Expected local file up to 32 MiB")
        ext = path.suffix.lower()
        if ext != ".json" and (opts.require or opts.count):
            raise ValueError("Field checks are for JSON only")
        if ext == ".json":
            result, error = json_info(path.read_text(encoding="utf-8-sig"), opts.require, opts.count)
        elif ext == ".md":
            result, error = markdown_info(path.read_text(encoding="utf-8-sig"))
        elif ext == ".docx":
            result, error = word_info(path)
        else:
            raise ValueError("Supported types: JSON, Markdown, DOCX")
    except (ValueError, OSError, RecursionError, KeyError, RuntimeError, BadZipFile, ET.ParseError) as e:
        print(json.dumps({"error":str(e)[:180]},ensure_ascii=True))
        return 2
    print(json.dumps(result,ensure_ascii=True))
    return int(error)


if __name__ == "__main__":
    raise SystemExit(main())
