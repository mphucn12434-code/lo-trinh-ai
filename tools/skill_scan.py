"""Quét tĩnh một thư mục skill: liệt kê script và tìm dấu hiệu chạy shell,
gọi mạng, đọc biến môi trường/bí mật, ghi ngoài thư mục, hook.

Chỉ đọc file dưới dạng văn bản. Không import, không chạy gì trong thư mục được quét.
Dùng: python3 -I tools/skill_scan.py <thư mục> [--max N]
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

CODE_EXT = {".sh", ".bash", ".zsh", ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".ps1", ".bat", ".cmd", ".rb", ".pl"}
SKIP_DIRS = {".git", "node_modules"}
PATTERNS = {
    "shell_exec": r"child_process|execSync|execFile|spawnSync|\bspawn\(|subprocess\.|os\.system|Popen|shell\s*=\s*True|\beval\(|new Function\(",
    "network": r"\bfetch\(|https?\.request|https?\.get\(|\baxios\b|urllib\.request|urlopen|requests\.(get|post)|\bcurl\s|\bwget\s|XMLHttpRequest|WebSocket\(|net\.connect|dns\.",
    "installer": r"\bnpx\s|\bnpm\s+(i|install|ci)\b|\bpnpm\s+(add|install|dlx)|\bbunx?\s+(add|install|x)\b|pip3?\s+install|\buv\s+(pip|add|tool)|brew\s+install|apt(-get)?\s+install|playwright\s+install|git\s+clone",
    "env_secret": r"process\.env|os\.environ|getenv|API_KEY|SECRET|\bTOKEN\b|\.ssh\b|credentials|\.netrc|keychain",
    "fs_outside": r"homedir\(|expanduser|\$HOME|~/|rm\s+-rf|rmSync|shutil\.rmtree|/etc/|AppData",
    "hooks": r"PreToolUse|PostToolUse|UserPromptSubmit|SessionStart|\"Stop\"|\bhooks\.json\b",
}


def main():
    root = Path(sys.argv[1])
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 6
    exts = Counter()
    code_files = []
    hits = defaultdict(lambda: defaultdict(list))
    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if not p.is_file() or p.is_symlink():
            continue
        exts[p.suffix.lower() or "(none)"] += 1
        is_code = p.suffix.lower() in CODE_EXT
        is_cfg = p.name in ("hooks.json", "settings.json", "plugin.json", "marketplace.json", "package.json", ".mcp.json")
        is_md = p.suffix.lower() == ".md"
        if is_code:
            code_files.append(p)
        if not (is_code or is_cfg or is_md):
            continue
        try:
            text = p.read_text(errors="replace")
        except OSError:
            continue
        if len(text) > 3_000_000:
            continue
        for cat, pat in PATTERNS.items():
            if is_md and cat in ("env_secret", "fs_outside"):
                continue
            for i, line in enumerate(text.splitlines(), 1):
                if re.search(pat, line):
                    hits[cat][str(p.relative_to(root))].append((i, line.strip()[:150]))
    print("ext:", dict(exts.most_common(12)))
    print("code files:", len(code_files))
    for p in sorted(code_files)[:40]:
        print("   ", p.relative_to(root))
    if len(code_files) > 40:
        print("    ... +", len(code_files) - 40)
    for cat in PATTERNS:
        files = hits.get(cat, {})
        total = sum(len(v) for v in files.values())
        print(f"\n[{cat}] {total} dòng trong {len(files)} file")
        for f, lines in sorted(files.items(), key=lambda kv: -len(kv[1]))[:mx]:
            print(f"  {f} ({len(lines)})")
            for i, line in lines[:3]:
                print(f"      {i}: {line}")


if __name__ == "__main__":
    main()
