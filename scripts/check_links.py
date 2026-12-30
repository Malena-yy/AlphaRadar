"""Check publication boundaries, Markdown links, section anchors and image paths.

Usage: python scripts/check_links.py
"""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
HTML_IMG = re.compile(r'<img\b[^>]*\bsrc=["\']([^"\']+)["\']', re.IGNORECASE)
INTERNAL = re.compile(
    r"WORKLOG\.md|tmp_local/|/Users/|/private/tmp/|/home/[^/ ]+/|待写|待筛|待补|"
    r"(?:本次|下次|开发|后续)会话|(?:内部|开发|维护)日志|子会话|任务交接|工具运行输出"
)
SEARCH_LOG = re.compile(
    r"(?:起始日|上(?:一)?期)[^。]{0,20}重叠[^。]{0,20}去重|"
    r"(?:当日|该日|延迟索引)[^。]{0,20}记录可能(?:尚未完整|不完整|缺失)"
)


def publication_errors(rel, text):
    if rel.parts[0] in {"WORKLOG.md", "tmp_local"}:
        return [f"{rel}: local file must not be published"]
    if rel.name == "AGENTS.md" or rel.name.startswith("_template"):
        return []
    if rel.parts[0] not in {"README.md", "INDEX.md", "CHANGELOG.md", "papers.yaml", "notes", "topics", "digests"}:
        return []
    checks = [INTERNAL]
    if rel.parts[0] in {"README.md", "digests"}:
        checks.append(SEARCH_LOG)
    return [f"{rel}:{n}: check for internal material: {match[0]}"
            for n, line in enumerate(text.splitlines(), 1) for check in checks if (match := check.search(line))]


def section_ids(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    ids, counts = set(), {}
    for title in re.findall(r"^#{1,6} (.+)$", text, re.M):
        title = re.sub(r"\s+#+\s*$", "", title)
        title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", title)
        title = re.sub(r"<[^>]+>", "", title).strip()
        slug = "".join(c for c in title.lower() if c in "_- " or unicodedata.category(c)[0] not in "PS").replace(" ", "-")
        n = counts.get(slug, 0)
        anchor = slug + (f"-{n}" if n else "")
        while anchor in ids:
            n += 1
            anchor = f"{slug}-{n}"
        counts[slug] = n + 1
        ids.add(anchor)
    return ids


def main():
    errors = []
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT,
    ).decode().split("\0")
    files = {ROOT / name for name in names if name and (ROOT / name).is_file()}
    published = {path.resolve() for path in files}
    docs = {path: path.read_text() for path in files if path.suffix == ".md"}
    for path in sorted(files):
        text = path.read_text() if path.name == "papers.yaml" else docs.get(path, "")
        errors += publication_errors(path.relative_to(ROOT), text)
    anchors = {}
    for md, text in docs.items():
        content = re.sub(r"^(`{3,}|~{3,})[^\n]*\n.*?^\1[^\n]*$", "", text, flags=re.M | re.S)
        anchors[md.resolve()] = section_ids(content) | set(re.findall(r'<a\s+id=["\']([^"\']+)["\']', content))
    for md, text in sorted(docs.items()):
        rel = md.relative_to(ROOT)
        for target in LINK.findall(text) + HTML_IMG.findall(text):
            if md.name.startswith("_template") or re.match(r"^[a-z]+:", target):
                continue
            filename, _, fragment = unquote(target).partition("#")
            path = (md.parent / filename).resolve() if filename else md.resolve()
            if not path.exists():
                errors.append(f"{rel}: broken link {target}")
            elif path.is_file() and path not in published:
                errors.append(f"{rel}: link to a file outside repository content {target}")
            elif fragment and path in anchors and fragment not in anchors[path]:
                errors.append(f"{rel}: broken section link {target}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("ok: publication checks, repository links, image paths and section anchors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
