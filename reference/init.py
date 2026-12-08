#!/usr/bin/env python3
"""初始化一个 Lite 档个人上下文仓库（仅标准库）。

用法：
  python reference/init.py --interactive       # 逐项问答
  python reference/init.py --target ./my-profile
  python reference/init.py --target ./my-profile --name "后端工程师" --role "技术负责人" --stack "Go,PostgreSQL,Redis"
  python reference/init.py --target ./my-profile --force   # 覆盖非空目录（谨慎）

行为：
  1. 复制 templates/lite 到目标目录；
  2. 用参数替换身份占位符；
  3. 扫描剩余占位符并列出；
  4. 运行 reference/check.py，返回其退出码。
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LITE = ROOT / "templates" / "lite"
CHECK = ROOT / "reference" / "check.py"


def copy_tree(src: Path, dst: Path) -> None:
    for item in src.rglob("*"):
        if item.is_dir():
            continue
        rel = item.relative_to(src)
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, target)


def replace_identity(dst: Path, name: str, role: str, stack: list[str]) -> None:
    p = dst / "profile" / "01-我是谁.md"
    if not p.exists():
        return
    text = p.read_text(encoding="utf-8")
    if name:
        text = text.replace("<职业>", name)
    if role:
        text = text.replace("<角色>", role)
    for i, item in enumerate(stack[:3], 1):
        text = text.replace(f"<工具 {i}>", item)
    p.write_text(text, encoding="utf-8", newline="\n")


def remaining_placeholders(dst: Path) -> list[str]:
    found: list[str] = []
    for p in dst.rglob("*.md"):
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            for m in re.finditer(r"<[\u4e00-\u9fff][^>]{0,30}>", line):
                found.append(f"{p.relative_to(dst)}: {m.group(0)}")
    return found


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", default="")
    ap.add_argument("--interactive", action="store_true", help="逐项询问目标目录与身份字段")
    ap.add_argument("--name", default="")
    ap.add_argument("--role", default="")
    ap.add_argument("--stack", default="", help="逗号分隔，最多 3 个")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    if args.interactive or (not args.target and sys.stdin.isatty()):
        def ask(prompt: str, default: str = "") -> str:
            tip = f"（默认 {default}）" if default else ""
            try:
                v = input(f"{prompt}{tip}: ").strip()
            except EOFError:
                v = ""
            return v or default

        args.target = ask("目标目录", args.target or "./my-profile")
        args.name = args.name or ask("职业（如：后端工程师）", "")
        args.role = args.role or ask("角色（如：技术负责人）", "")
        args.stack = args.stack or ask("技术栈，逗号分隔（最多 3 个）", "")

    if not args.target:
        print("FAIL: 需要 --target，或加 --interactive 进入问答")
        return 1

    dst = Path(args.target).resolve()
    if dst.exists() and any(dst.iterdir()) and not args.force:
        print(f"FAIL: 目标目录非空：{dst}（加 --force 覆盖）")
        return 1
    if not LITE.exists():
        print(f"FAIL: 找不到模板 {LITE}")
        return 1

    dst.mkdir(parents=True, exist_ok=True)
    copy_tree(LITE, dst)
    stack = [s.strip() for s in args.stack.split(",") if s.strip()]
    replace_identity(dst, args.name.strip(), args.role.strip(), stack)

    print(f"CREATED: {dst}")
    left = remaining_placeholders(dst)
    if left:
        print(f"TODO: 还有 {len(left)} 处占位符待替换（前 8 条）：")
        for item in left[:8]:
            print(f" - {item}")
    else:
        print("TODO: 无占位符，可直接使用。")

    print("CHECK:")
    r = subprocess.run([sys.executable, str(CHECK), "--root", str(dst)])
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
