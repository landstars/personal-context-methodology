#!/usr/bin/env python3
"""PCM 一致性检查器 v0.3.0-draft（仅标准库）。

用法：
  python reference/check.py --root templates/lite
  python reference/check.py --root repo-a --root repo-b
  python reference/check.py --root . --ratio 1.6 --quiet

检查项对应 SPEC 附录 A 中可机器判定的条款。
退出码：0 通过，1 失败。
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

RATIO = 1.6
ROUTER_MAX = 2000
FIRST_READ_MAX = 4000
SINGLE_MAX = 5000


def est_tokens(text: str) -> int:
    return int(len(text) / RATIO)


def frontmatter(text: str) -> dict:
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if mm:
            out[mm.group(1)] = mm.group(2).strip().strip('"')
    return out


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


def check_root(root: Path, errors: list[str], warnings: list[str]) -> None:
    agents = root / "AGENTS.md"
    index = root / "profile" / "INDEX.md"
    if not agents.exists():
        errors.append("LAY-01: 缺 AGENTS.md（入口文件）")
        return
    if not index.exists():
        errors.append("RTE-02: 缺 profile/INDEX.md（索引）")
        return

    a_text = read(agents)
    i_text = read(index)
    a_tok = est_tokens(a_text)
    i_tok = est_tokens(i_text)

    # RTE-01 / BUD-04
    if a_tok > ROUTER_MAX:
        errors.append(f"RTE-01: AGENTS.md {a_tok} token > {ROUTER_MAX}")

    # profile 文件与预算
    prof = [p for p in (root / "profile").glob("*.md") if p.name not in ("INDEX.md",)]
    core_tok = 0
    for p in prof:
        text = read(p)
        tok = est_tokens(text)
        fm = frontmatter(text)
        if fm.get("load") == "redirect":
            if "budget_tokens" in fm:
                errors.append(f"BUD-06: {p.name} 为 redirect，不应声明 budget_tokens")
            if tok > 300:
                errors.append(f"RTE-05: {p.name} {tok} token > 300（redirect 上限）")
            continue
        if p.name != "00-压缩版.md":
            if "budget_tokens" not in fm:
                errors.append(f"BUD-01: {p.name} 缺 budget_tokens")
                continue
            try:
                budget = int(fm["budget_tokens"])
            except ValueError:
                errors.append(f"BUD-01: {p.name} budget_tokens 非整数")
                continue
            if tok > budget:
                errors.append(f"BUD-03: {p.name} {tok} token > 声明预算 {budget}")
        if tok > SINGLE_MAX:
            errors.append(f"BUD-03: {p.name} {tok} token > 单文件上限 {SINGLE_MAX}")
        if fm.get("load") == "always":
            core_tok += tok

    # BUD-02 首轮
    first = a_tok + i_tok + core_tok
    if first > FIRST_READ_MAX:
        errors.append(f"BUD-02: 首轮 {first} token > {FIRST_READ_MAX}")
    elif first > 3800:
        warnings.append(f"BUD-07: 首轮 {first} token 已进入 3,800–4,000 缓冲带")

    # RTE-02 索引完整性：只取表格行，避免正文里的文件名被误判
    listed: set[str] = set()
    for line in i_text.splitlines():
        if line.strip().startswith("|"):
            listed.update(re.findall(r"`([^`/]+\.md)`", line))
    actual = {p.name for p in prof}
    for name in sorted(actual - listed - {"00-压缩版.md"}):
        errors.append(f"RTE-02: {name} 未出现在 profile/INDEX.md")
    for name in sorted(listed - actual):
        warnings.append(f"RTE-02: INDEX 指向不存在的 profile/{name}")

    # POR-01 核心层不得含设备绝对路径
    for p in prof:
        fm = frontmatter(read(p))
        if fm.get("load") == "always":
            text = read(p)
            if re.search(r"[A-Za-z]:[\\/](Users|workbuddy|Documents)", text):
                errors.append(f"POR-01: {p.name} 含设备绝对路径")

    # APR-06 提案 ID 唯一
    inbox = root / "inbox"
    if inbox.exists():
        ids: dict[str, str] = {}
        for p in sorted(inbox.glob("*.md")):
            if p.name in ("README.md", "INDEX.md"):
                continue
            fm = frontmatter(read(p))
            pid = fm.get("id")
            if not pid:
                errors.append(f"APR-06: inbox/{p.name} 缺 id")
                continue
            if pid in ids:
                errors.append(f"APR-06: 重复提案 ID {pid}: {ids[pid]} / {p.name}")
            else:
                ids[pid] = p.name
        # APR-03 哈希绑定（有 git 时）
        approvals = inbox / "approvals"
        if approvals.exists() and (root / ".git").exists():
            for p in sorted(approvals.glob("*.md")):
                if p.name == "README.md":
                    continue
                text = read(p)
                mc = re.search(r"(?m)^- commit:\s*([0-9a-f]{7,40})\s*$", text)
                mh = re.search(r"(?m)^- patch_sha256:\s*([0-9a-f]{64})\s*$", text)
                if not mc and not mh:
                    continue
                if not (mc and mh):
                    errors.append(f"APR-03: approvals/{p.name} commit 与 patch_sha256 必须成对")
                    continue
                r = subprocess.run(
                    ["git", "-C", str(root), "-c", "core.autocrlf=false", "show", "--format=", "--patch", "--no-color", mc.group(1)],
                    capture_output=True,
                )
                if r.returncode != 0:
                    errors.append(f"APR-03: approvals/{p.name} commit {mc.group(1)} 不存在")
                elif hashlib.sha256(r.stdout).hexdigest() != mh.group(1):
                    errors.append(f"APR-03: approvals/{p.name} patch_sha256 不匹配")

    # HOST-01 设备文件必需字段
    hosts = root / "hosts"
    if hosts.exists():
        for p in sorted(hosts.glob("*.yaml")):
            if p.name.startswith("_"):
                continue
            text = read(p)
            for key in ("host_id", "hostname", "owner", "status"):
                if not re.search(rf"(?m)^{key}:\s*\S", text):
                    errors.append(f"HOST-01: hosts/{p.name} 缺 {key}")


def discover(roots: list[str]) -> list[Path]:
    """展开根路径：自身是仓库则收，否则收其下含 AGENTS.md 的子目录。"""
    out: list[Path] = []
    for r in roots:
        p = Path(r).resolve()
        if not p.is_dir():
            continue
        if (p / "AGENTS.md").exists():
            out.append(p)
        else:
            out.extend(q for q in sorted(p.iterdir()) if q.is_dir() and (q / "AGENTS.md").exists())
    return out


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    global RATIO
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", action="append", help="可重复；也可以是包含多个仓库的父目录")
    ap.add_argument("--ratio", type=float, default=RATIO)
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    RATIO = args.ratio
    targets = discover(args.root or ["."])
    if not targets:
        print("FAIL: 未找到含 AGENTS.md 的仓库")
        return 1

    failed = 0
    multi = len(targets) > 1
    for root in targets:
        errors: list[str] = []
        warnings: list[str] = []
        check_root(root, errors, warnings)
        tag = f"{root.name}: " if multi else ""
        if args.quiet:
            print(f"{'FAIL' if errors else 'PASS'} {root.name}")
        else:
            print(f"ROOT={root}")
        if warnings:
            print("WARN:")
            for w in warnings:
                print(f" - {tag}{w}")
        if errors:
            failed += len(errors)
            print("FAIL:" if not args.quiet else "FAIL:")
            for e in errors:
                print(f" - {tag}{e}")

    if not args.quiet:
        print(f"RATIO={RATIO} 首轮上限={FIRST_READ_MAX} 单文件上限={SINGLE_MAX} 仓库数={len(targets)}")
    if failed:
        return 1
    print("PASS: 预算 / 索引 / 提案 / 设备字段检查通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
