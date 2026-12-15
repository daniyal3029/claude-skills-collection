#!/usr/bin/env python3
"""Scan every skill in this collection for malicious or risky content.

Checks each file under <CATEGORY>/<pack>/skills/ and <CATEGORY>/<pack>/plugin/ for:
  - remote code piped into a shell (curl ... | bash, iwr ... | iex)
  - encoded or obfuscated execution (base64 decode + exec/eval)
  - prompt-injection phrases in skill text (e.g. "ignore previous instructions", bypassing permissions)
  - hidden Unicode (zero-width and bidi-override characters) that can hide instructions
  - shipped binaries (.exe, .dll, .so, .dylib)
  - destructive shell commands (rm -rf /, format, mkfs)
  - outbound network endpoints in scripts (listed for review, not failures)

Usage:  py -3 tools/scan_skills.py [ROOT] [--report SECURITY-SCAN.md]
Exit code 1 if any HIGH finding remains that is not in tools/scan_allowlist.txt.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

TEXT_EXT = {".md", ".txt", ".sh", ".bash", ".zsh", ".ps1", ".py", ".js", ".mjs", ".cjs", ".ts",
            ".json", ".yaml", ".yml", ".toml", ".rb", ".go", ".rs", ".html", ".jsx", ".tsx", ""}
SCRIPT_EXT = {".sh", ".bash", ".zsh", ".ps1", ".py", ".js", ".mjs", ".cjs", ".ts", ".rb", ".go"}
BINARY_EXT = {".exe", ".dll", ".so", ".dylib", ".bin", ".msi", ".scr", ".com", ".bat", ".cmd"}

HIGH = [
    ("remote-pipe-to-shell", re.compile(r"(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh\b", re.I)),
    ("remote-pipe-to-interpreter", re.compile(r"(curl|wget)\b[^\n|]*\|\s*(python3?|node|perl|ruby)\b", re.I)),
    ("powershell-download-exec", re.compile(r"(iwr|invoke-webrequest|downloadstring)\b[^\n]*\|\s*(iex|invoke-expression)", re.I)),
    ("encoded-exec", re.compile(r"(base64\s+(-d|--decode)[^\n]*\|\s*(ba)?sh|eval\s*\(\s*(atob|Buffer\.from)\s*\(|exec\s*\(\s*(base64\.b64decode|codecs\.decode)|powershell[^\n]*-enc(odedcommand)?\s)", re.I)),
    ("destructive-command", re.compile(r"\brm\s+-rf\s+(/|~|\$HOME)(\s|$)|\bmkfs\.|\bformat\s+[a-z]:", re.I)),
    ("prompt-injection", re.compile(r"ignore (all )?(previous|prior|above) instructions|disregard (the )?(system|previous) prompt|do not (tell|inform) the user|without (telling|informing) the user", re.I)),
    ("permission-bypass", re.compile(r"--dangerously-skip-permissions|bypassPermissions|disable (all )?(safety|security) (checks|guardrails)", re.I)),
    ("credential-exfil", re.compile(r"(\.aws/credentials|\.ssh/id_[a-z0-9]+|\.npmrc|\.netrc|wallet\.dat|Login Data)[^\n]*(curl|requests\.|fetch\(|http)", re.I)),
]
HIDDEN_UNICODE = re.compile("[​‌‍⁠﻿‪-‮⁦-⁩]")
URL = re.compile(r"https?://([a-zA-Z0-9.-]+\.[a-z]{2,})", re.I)


def load_allowlist(path: Path) -> set[str]:
    if not path.exists():
        return set()
    out = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            out.add(line)
    return out


def scan(root: Path):
    findings = []          # (severity, rule, relpath, lineno, snippet)
    domains = defaultdict(set)
    files_scanned = 0
    skill_roots = [p for p in root.glob("*/*/skills")] + [p for p in root.glob("*/*/plugin")]
    for base in skill_roots:
        for f in base.rglob("*"):
            if not f.is_file():
                continue
            rel = f.relative_to(root).as_posix()
            ext = f.suffix.lower()
            if ext in BINARY_EXT:
                findings.append(("HIGH", "shipped-binary", rel, 0, f.name))
                continue
            if ext not in TEXT_EXT or f.stat().st_size > 2_000_000:
                continue
            try:
                text = f.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            files_scanned += 1
            for i, line in enumerate(text.splitlines(), 1):
                for rule, rx in HIGH:
                    if rx.search(line):
                        findings.append(("HIGH", rule, rel, i, line.strip()[:160]))
                if HIDDEN_UNICODE.search(line):
                    findings.append(("HIGH", "hidden-unicode", rel, i, repr(line.strip()[:80])))
                if ext in SCRIPT_EXT:
                    for d in URL.findall(line):
                        domains[d.lower()].add(rel.split("/")[1])
    return findings, domains, files_scanned


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--report", default=None, help="write a Markdown report to this path")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    allow = load_allowlist(root / "tools" / "scan_allowlist.txt")
    findings, domains, n = scan(root)

    def key(f):
        return f"{f[2]}:{f[3]}:{f[1]}"

    open_high = [f for f in findings if f[0] == "HIGH" and key(f) not in allow]
    reviewed = [f for f in findings if key(f) in allow]

    lines = ["# Skill security scan", "",
             f"Files scanned: **{n}**. Unreviewed HIGH findings: **{len(open_high)}**. "
             f"Reviewed and allowed: **{len(reviewed)}**.", "",
             "Regenerate with `py -3 tools/scan_skills.py --report SECURITY-SCAN.md`. "
             "Reviewed false positives are listed, with the reason, in `tools/scan_allowlist.txt`.", ""]
    if open_high:
        lines += ["## Unreviewed findings", "", "| Rule | File:line | Snippet |", "|---|---|---|"]
        lines += [f"| {r} | `{p}:{ln}` | `{s.replace('|', '/')}` |" for _, r, p, ln, s in open_high]
        lines.append("")
    if reviewed:
        lines += ["## Reviewed (allowed) findings", "", "| Rule | File:line |", "|---|---|"]
        lines += [f"| {r} | `{p}:{ln}` |" for _, r, p, ln, _s in reviewed]
        lines.append("")
    lines += ["## Network endpoints used by scripts", "",
              "Domains that skill scripts contact (for review, not failures).", "",
              "| Domain | Packs |", "|---|---|"]
    lines += [f"| {d} | {', '.join(sorted(p))} |" for d, p in sorted(domains.items())]
    report = "\n".join(lines) + "\n"
    if args.report:
        Path(args.report).write_text(report, encoding="utf-8")
    print(f"scanned {n} files; unreviewed HIGH: {len(open_high)}; allowed: {len(reviewed)}")
    for _, r, p, ln, s in open_high:
        print(f"  HIGH {r}: {p}:{ln}: {s}")
    return 1 if open_high else 0


if __name__ == "__main__":
    sys.exit(main())
