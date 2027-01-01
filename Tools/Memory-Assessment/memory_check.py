"""Optional, read-only checks for explicitly selected memory records (Python 3.11+)."""
import argparse
from collections import Counter
from datetime import date
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


HERE = Path(__file__).resolve().parent
LINK = re.compile(r"!?\[[^\]\n]*\]\((<[^>\n]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\)")
REVIEW = re.compile(r"\b(?:pending review|awaiting review|needs review|unresolved|disputed)\b", re.I)
DUE = re.compile(r"\bnext review\s*:\s*(\d{4}-\d\d-\d\d)\b", re.I)


def lines(text):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if line.strip().startswith(fence):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1]
            continue
        yield number, line


def headings(text):
    counts = Counter()
    for _, line in lines(text):
        match = re.match(r"^ {0,3}#{1,6}\s+(.+)", line)
        if match:
            key = re.sub(r"[^\w -]", "", match[1].strip().lower()).replace(" ", "-")
            yield key if not counts[key] else f"{key}-{counts[key]}"
            counts[key] += 1


def local(root, base, name):
    """Reject absolute paths, symlinks (including ancestors) and escapes before reading."""
    relative = Path(name)
    if relative.is_absolute() or "\0" in name:
        raise ValueError
    path = base
    for part in relative.parts:
        if part == "..":
            if path == root:
                raise ValueError
            path = path.parent
        else:
            path = path / part
            if path.is_symlink():
                raise ValueError
    return path


def check_link(root, source, url, selected):
    ref = urlsplit(url.strip("<>"))
    if ref.scheme or ref.netloc:
        return
    target = local(root, source.parent, unquote(ref.path)) if ref.path else source
    if not target.exists():
        return "missing local target"
    if ref.fragment:
        if target not in selected:
            return "anchor not checked: select target explicitly"
        if unquote(ref.fragment) not in selected[target]:
            return "missing heading"


def assess(root, names, today):
    records = {}
    for index, name in enumerate(names, 1):
        try:
            path = local(root, root, name)
            if path.suffix.lower() != ".md" or not path.is_file():
                yield f"input {index}: missing or invalid Markdown record"
                continue
            records[path] = path.read_text(encoding="utf-8")
        except (ValueError, OSError):
            yield f"input {index}: unsafe or unreadable record"

    selected = {path: set(headings(text)) for path, text in records.items()}
    for path, text in records.items():
        label = path.relative_to(root).as_posix()
        if not text.strip():
            yield f"{label}: empty record"
        for number, line in lines(text):
            location = f"{label}:{number}"
            if REVIEW.search(line):
                yield f"{location}: review marker"
            dates = DUE.findall(line)
            if path.name == "Index.md" and line.startswith("|"):
                last = line.strip().strip("|").split("|")[-1].strip()
                if re.fullmatch(r"\d{4}-\d\d-\d\d", last):
                    dates.append(last)
            for value in dates:
                try:
                    if date.fromisoformat(value) <= today:
                        yield f"{location}: review due"
                except ValueError:
                    yield f"{location}: invalid review date"
            for url in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                try:
                    result = check_link(root, path, url, selected)
                except (ValueError, OSError):
                    result = "unsafe or unreadable reference"
                if result:
                    yield f"{location}: {result}"


def packet(stage):
    # Only fictional inputs. Never concatenate a company's private records or the answer key.
    sample = HERE / "Fixtures" / stage
    files = [sample / name for name in ("Employee.md", "Project.md", "Company.md")]
    files.append(HERE / "Scenarios/Questions.md")
    return "\n".join(path.read_text(encoding="utf-8") for path in files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--root", type=Path, help="Permitted root for local reference checks")
    mode.add_argument("--packet", choices=("baseline", "captured", "revised"))
    parser.add_argument("records", nargs="*", help="Explicit Markdown paths relative to root")
    args = parser.parse_args()
    if args.packet:
        if args.records:
            parser.error("Packets use fictional records only")
        print(packet(args.packet))
        return 0
    if not args.records or not args.root.is_dir() or args.root.is_symlink():
        parser.error("Specify an existing non-symlink root and at least one record")
    findings = list(assess(args.root.resolve(), args.records, date.today()))
    for item in findings:
        print(item)
    print(f"{len(findings)} finding(s). Structural checks only; completeness unknown.")
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
