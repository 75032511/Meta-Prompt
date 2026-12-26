"""Assemble both skills and reproducible archives. Python 3.10+."""
from hashlib import sha256
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
EDITION_NAMES = ("lite", "pro")
SHARED_MARKER = "{{SHARED}}"


def read_text(path):
    return (ROOT / path).read_text(encoding="utf-8").strip()


def skill_files(edition):
    source = ROOT / edition
    entry = read_text(source / "entry.md")
    if entry.count(SHARED_MARKER) != 1:
        raise ValueError(f"{edition}: expected one shared marker")
    rendered = entry.replace(SHARED_MARKER, read_text("core/shared.md"))
    name = f"meta-prompt-{edition}"
    files = {
        f"{name}/SKILL.md": (rendered + "\n").encode(),
        f"{name}/agents/openai.yaml": (read_text(source / "openai.yaml") + "\n").encode(),
    }
    for ref in sorted((source / "references").glob("*.md")):
        files[f"{name}/references/{ref.name}"] = (read_text(ref) + "\n").encode()
    return files


def routing_examples():
    router = read_text("core/router.md")
    return {
        "config/AGENTS.md.example": (router + "\n").encode(),
        "config/CLAUDE.md.example": (router.replace("$meta-prompt", "/meta-prompt") + "\n").encode(),
    }


def full_extras():
    paths = ["README.md", "INTRODUCTION.md", "CHANGELOG.md"]
    paths.extend(path.relative_to(ROOT).as_posix() for path in sorted((ROOT / "docs").glob("*.md")))
    return {name: (read_text(name) + "\n").encode() for name in paths}


def assemble(include_docs=True):
    versions = {name: skill_files(name) for name in EDITION_NAMES}
    all_files = {key: data for version in versions.values() for key, data in version.items()}
    packages = {f"Meta-Prompt-{name.title()}.zip": files for name, files in versions.items()}
    if include_docs:
        packages["Meta-Prompt-Full.zip"] = {**all_files, **routing_examples(), **full_extras()}
    return all_files, packages


def make_zip(path, files):
    with ZipFile(path, "w") as archive:
        for name, content in sorted(files.items()):
            entry = ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, content, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(path) as archive:
        if archive.testzip() is not None or archive.namelist() != sorted(files):
            raise ValueError(f"Archive verification failed: {path.name}")
        for name, content in files.items():
            if archive.read(name) != content:
                raise ValueError(f"Payload mismatch: {name}")


def build(include_docs=True):
    files, packages = assemble(include_docs)
    # Only replace generated paths. Clean stale files inside dist/meta-prompt-* first.
    with TemporaryDirectory(prefix=".build-", dir=ROOT) as scratch:
        stage = Path(scratch)
        outputs = {"dist/" + path: data for path, data in files.items()}
        outputs.update(routing_examples())
        for path, content in outputs.items():
            output = stage / path
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(content)
        sums = []
        for name, entries in packages.items():
            archive = stage / "dist" / name
            make_zip(archive, entries)
            sums.append(f"{sha256(archive.read_bytes()).hexdigest()}  {name}\n")
        (stage / "dist/SHA256SUMS.txt").write_bytes("".join(sums).encode("ascii"))
        for edition in EDITION_NAMES:
            target_dir = DIST / f"meta-prompt-{edition}"
            if target_dir.exists():
                shutil.rmtree(target_dir)
        for src in sorted(stage.rglob("*")):
            if src.is_file():
                target = ROOT / src.relative_to(stage)
                if not target.resolve().is_relative_to(ROOT):
                    raise ValueError(f"Unsafe output: {target}")
                target.parent.mkdir(parents=True, exist_ok=True)
                src.replace(target)
    print("Built " + ", ".join(packages))


if __name__ == "__main__":
    build()
