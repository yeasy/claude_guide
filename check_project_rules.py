#!/usr/bin/env python3
"""Lightweight Markdown project checks for book repositories."""

from __future__ import annotations

import re
import sys
from collections.abc import Mapping
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parent
SKIP_DIRS = {
    ".agent",
    ".git",
    ".mdpress",
    "_book",
    "_site",
    "dist",
    "node_modules",
}
LINK_RE = re.compile(r"(!?)\[[^\]]*\]\(([^)\s]+(?:\s+\"[^\"]*\")?)\)")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
VOLATILE_META_RE = re.compile(
    r"`verified_at`:\s*(\d{4}-\d{2}-\d{2})\s*·\s*"
    r"`expires_at`:\s*(\d{4}-\d{2}-\d{2})\s*·\s*"
    r"`ttl_days`:\s*(\d+)"
)
VOLATILE_STATUS_RE = re.compile(
    r"<!--\s*volatile-status:\s*id=([^\s]+)\s+status=([^\s]+)\s*-->"
)
SONNET_46_RE = re.compile(r"(?:Claude\s+)?Sonnet 4\.6|claude-sonnet-4-6")


# Pages that may still name Sonnet 4.6, as {page: (matching lines, reason)}. Each
# entry covers the Chinese page and its en/ counterpart. Counting lines instead of
# pinning line numbers keeps the entry valid when prose above a mention moves.
SONNET_46_ALLOWLIST: dict[str, tuple[int, str]] = {
    "01_intro/1.2_model_family.md": (1, "Price change between generations."),
    "01_intro/1.4_model_selection.md": (1, "Migration advice for existing systems."),
    "08_agent/8.4_extended_thinking.md": (2, "Legacy thinking and effort support, for migration."),
    "12_appendix/12.5_pricing.md": (1, "Legacy price row, for migration and rollback."),
    "12_appendix/12.7_volatile_facts.md": (6, "Ledger rows and migration notes for a Legacy model."),
    "12_appendix/12.8_version_migration.md": (4, "Release history and the 4.5-to-4.6 comparison."),
    "13_advanced/13.1_claude5_preview.md": (2, "Migration table and checklist whose source is 4.6."),
}


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        files.append(path)
    return sorted(files)


def strip_fenced_blocks(text: str) -> str:
    output: list[str] = []
    in_fence = False
    fence_marker = ""
    fence_len = 0
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match:
            marker = match.group(1)
            char = marker[0]
            length = len(marker)
            if not in_fence:
                in_fence = True
                fence_marker = char
                fence_len = length
            elif char == fence_marker and length >= fence_len:
                in_fence = False
            output.append("")
            continue
        output.append("" if in_fence else line)
    return "\n".join(output)


def check_fences(path: Path, text: str) -> list[str]:
    issues: list[str] = []
    stack: list[tuple[str, int, int]] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        match = FENCE_RE.match(line)
        if not match:
            continue
        marker = match.group(1)
        char = marker[0]
        length = len(marker)
        if not stack:
            stack.append((char, length, line_no))
            continue
        open_char, open_len, _ = stack[-1]
        if char == open_char and length >= open_len:
            stack.pop()
        else:
            stack.append((char, length, line_no))
    for _, _, line_no in stack:
        issues.append(f"{path.relative_to(ROOT)}:{line_no}: unclosed fenced code block")
    return issues


def is_local_target(target: str) -> bool:
    parsed = urlparse(target)
    return not parsed.scheme and not parsed.netloc and not target.startswith("#")


def normalize_target(raw_target: str) -> str:
    target = raw_target.strip()
    if " " in target and target.count('"') >= 2:
        target = target.split(" ", 1)[0]
    return unquote(target.split("#", 1)[0])


def check_links(path: Path, text: str) -> list[str]:
    issues: list[str] = []
    body = strip_fenced_blocks(text)
    for match in LINK_RE.finditer(body):
        raw_target = match.group(2).strip()
        target = normalize_target(raw_target)
        if not target or not is_local_target(raw_target):
            continue
        target_path = (path.parent / target).resolve()
        try:
            target_path.relative_to(ROOT)
        except ValueError:
            continue
        if not target_path.exists():
            line_no = body[: match.start()].count("\n") + 1
            issues.append(
                f"{path.relative_to(ROOT)}:{line_no}: missing local link target: {raw_target}"
            )
    return issues


def check_summary_links() -> list[str]:
    summary = ROOT / "SUMMARY.md"
    if not summary.exists():
        return []
    return check_links(summary, summary.read_text(encoding="utf-8", errors="ignore"))


def check_volatile_facts(
    path: Path = ROOT / "12_appendix" / "12.7_volatile_facts.md",
    today: date | None = None,
) -> list[str]:
    """Reject stale, future-dated, or unresolved fast-changing facts."""

    name = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    if not path.is_file():
        return [f"{name}: volatile facts ledger is missing"]
    issues: list[str] = []
    text = path.read_text(encoding="utf-8", errors="ignore")
    metadata = VOLATILE_META_RE.search(text)
    if metadata is None:
        issues.append(f"{name}: volatile facts metadata is missing")
    else:
        try:
            verified_at = date.fromisoformat(metadata.group(1))
            expires_at = date.fromisoformat(metadata.group(2))
        except ValueError as error:
            issues.append(f"{name}: invalid volatile facts date: {error}")
        else:
            current_date = today or date.today()
            ttl_days = int(metadata.group(3))
            if expires_at <= verified_at:
                issues.append(f"{name}: volatile facts expires_at must be after verified_at")
            if ttl_days != 30 or expires_at != verified_at + timedelta(days=30):
                issues.append(f"{name}: volatile facts TTL must describe exactly 30 days")
            if verified_at > current_date:
                issues.append(f"{name}: volatile facts verified_at is in the future")
            if current_date > expires_at:
                issues.append(f"{name}: volatile facts ledger expired on {expires_at}")

    statuses = VOLATILE_STATUS_RE.findall(text)
    if not statuses:
        issues.append(f"{name}: volatile facts status metadata is missing")
    for fact_id, status in statuses:
        if status == "open-conflict":
            issues.append(f"{name}: {fact_id} has an unresolved conflict")
        elif status not in {"current", "resolved-conflict"}:
            issues.append(f"{name}: {fact_id} has unknown status {status!r}")
    return issues


def check_sonnet_46_usage(
    root: Path = ROOT,
    allowlist: Mapping[str, tuple[int, str]] | None = None,
) -> list[str]:
    """Allow Sonnet 4.6 only on reviewed legacy or migration pages, never in code."""

    root = root.resolve()
    approved = SONNET_46_ALLOWLIST if allowlist is None else allowlist
    files = [
        path
        for path in root.rglob("*.md")
        if not any(part in SKIP_DIRS for part in path.relative_to(root).parts)
    ]
    examples = root / "examples"
    if examples.is_dir():
        files.extend(examples.rglob("*.py"))

    issues: list[str] = []
    observed: dict[str, int] = {}
    for path in sorted(set(files)):
        relative = path.relative_to(root).as_posix()
        page = relative.removeprefix("en/")
        text = path.read_text(encoding="utf-8", errors="ignore")
        prose = strip_fenced_blocks(text).splitlines()
        for line_no, line in enumerate(text.splitlines(), 1):
            if not SONNET_46_RE.search(line):
                continue
            if page not in approved:
                issues.append(f"{relative}:{line_no}: Sonnet 4.6 use is not explicitly allowlisted")
            elif not SONNET_46_RE.search(prose[line_no - 1]):
                issues.append(f"{relative}:{line_no}: Sonnet 4.6 must not appear in a code block")
            else:
                observed[relative] = observed.get(relative, 0) + 1

    for page, (count, reason) in approved.items():
        if not reason.strip():
            issues.append(f"{page}: Sonnet 4.6 allowlist reason is empty")
        for relative in (page, f"en/{page}"):
            found = observed.get(relative, 0)
            if found != count:
                issues.append(f"{relative}: Sonnet 4.6 appears on {found} lines, {count} reviewed")
    return issues


def main() -> int:
    issues: list[str] = []
    files = iter_markdown_files()
    for path in files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        issues.extend(check_fences(path, text))
        issues.extend(check_links(path, text))
    issues.extend(check_summary_links())
    issues.extend(check_volatile_facts())
    issues.extend(check_sonnet_46_usage())

    if issues:
        print("\n".join(sorted(set(issues))))
        print(f"\n{len(set(issues))} issue(s) found across {len(files)} Markdown files.")
        return 1
    print(f"All {len(files)} Markdown files passed project checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
