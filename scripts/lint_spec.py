#!/usr/bin/env python3
"""Static specification consistency & governance linter for Seven-Step Method (SSM).

Checks:
1. Three-axis orthogonal metadata (Version vX.Y.Z, Maturity enum, Lifecycle enum)
   on all spec files under references/ and SKILL.md / README.md / cases/.
2. Prohibition of illegal/legacy maturity labels (e.g., 主体冻结, 暂时冻结, 现行正式版).
3. Dead relative Markdown links across the entire repository.
4. Stale references to renamed v2.0/v0.2 filenames.
5. Structural synchronization anchors between SKILL.md and references/00_七步法_v2.1.md.
"""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

LEGAL_MATURITY = {"草案（Draft）", "试用（Trial）", "可用（Operational）", "冻结（Frozen）"}
LEGAL_LIFECYCLE = {"当前（Active）", "候选（Candidate）", "挂起（Parked）", "历史（Archived）"}

ILLEGAL_LABELS = [
    "主体冻结",
    "暂时冻结",
    "主体收口启用",
    "主体完成",
    "深度重构正式启用",
    "2×2 四象限正式启用",
    "前置硬闸门正式启用",
    "现行正式版",
]

STALE_FILENAMES = [
    "00_七步法_v2.0_正式版.md",
    "05_通用归因候选生成标准_v0.2.md",
]

VERSION_RE = re.compile(r"\*\*版本\*\*：`v\d+\.\d+\.\d+`")
MATURITY_RE = re.compile(r"\*\*成熟度\*\*：`([^`]+)`")
LIFECYCLE_RE = re.compile(r"\*\*运行状态\*\*：`([^`]+)`")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def check_metadata(md_path: pathlib.Path, text: str, errors: list[str]) -> None:
    rel = md_path.relative_to(ROOT).as_posix()
    head = "\n".join(text.splitlines()[:35])

    if not VERSION_RE.search(head):
        errors.append(f"[META-VER] {rel}: missing three-segment semver `**版本**：`vX.Y.Z`` in header")

    m_mat = MATURITY_RE.search(head)
    if not m_mat:
        errors.append(f"[META-MAT] {rel}: missing `**成熟度**：`...`` in header")
    elif m_mat.group(1) not in LEGAL_MATURITY:
        errors.append(f"[META-MAT] {rel}: illegal maturity `{m_mat.group(1)}` (allowed: {sorted(LEGAL_MATURITY)})")

    m_life = LIFECYCLE_RE.search(head)
    if not m_life:
        errors.append(f"[META-LIFE] {rel}: missing `**运行状态**：`...`` in header")
    elif m_life.group(1) not in LEGAL_LIFECYCLE:
        errors.append(f"[META-LIFE] {rel}: illegal lifecycle `{m_life.group(1)}` (allowed: {sorted(LEGAL_LIFECYCLE)})")


def check_illegal_labels(md_path: pathlib.Path, text: str, errors: list[str]) -> None:
    rel = md_path.relative_to(ROOT).as_posix()
    # Governance spec and case archives are allowed to quote deprecated labels as negative examples.
    if rel.startswith("cases/") or rel == "references/治理_版本成熟度与验证规约_v1.0.md":
        return
    for bad in ILLEGAL_LABELS:
        if bad in text:
            errors.append(f"[ILLEGAL-LABEL] {rel}: contains deprecated/illegal label `{bad}`")


def check_stale_refs(md_path: pathlib.Path, text: str, errors: list[str]) -> None:
    rel = md_path.relative_to(ROOT).as_posix()
    for stale in STALE_FILENAMES:
        if stale in text:
            errors.append(f"[STALE-REF] {rel}: references renamed file `{stale}`")


def check_links(md_path: pathlib.Path, text: str, errors: list[str]) -> None:
    rel = md_path.relative_to(ROOT).as_posix()
    for target in MD_LINK_RE.findall(text):
        target = target.strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = target.split("#", 1)[0]
        resolved = (md_path.parent / clean).resolve()
        if not resolved.exists():
            errors.append(f"[BROKEN-LINK] {rel}: link `{target}` does not resolve to an existing file")


def check_core_sync(errors: list[str]) -> None:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    main_spec = (ROOT / "references" / "00_七步法_v2.1.md").read_text(encoding="utf-8")
    required_anchors = [
        "授权与安全门",
        "不可信数据平面",
        "拒绝（Refuse）",
        "停止：超限违约",
        "Break-Glass",
        "3.3-lite",
        "3.6-lite",
    ]
    for anchor in required_anchors:
        if anchor not in skill:
            errors.append(f"[SYNC] SKILL.md missing required v2.1 anchor `{anchor}`")
        if anchor not in main_spec:
            errors.append(f"[SYNC] references/00_七步法_v2.1.md missing required v2.1 anchor `{anchor}`")


def main() -> int:
    errors: list[str] = []
    md_files = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)

    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        check_metadata(md_path, text, errors)
        check_illegal_labels(md_path, text, errors)
        check_stale_refs(md_path, text, errors)
        check_links(md_path, text, errors)

    check_core_sync(errors)

    print(f"Scanned {len(md_files)} Markdown specification files.")
    if errors:
        print(f"FAILED with {len(errors)} violation(s):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("PASSED: All metadata, links, naming, and v2.1 sync checks succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
