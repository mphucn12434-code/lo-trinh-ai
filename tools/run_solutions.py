"""Chạy lại mọi lời giải trong content/solutions/ và báo kết quả.

Quy ước cho mỗi file eN.py (hoặc eN.sh, chạy bằng bash):
- Có eN.stdin.txt thì nội dung đó được đưa vào stdin.
- Có eN.expected.txt thì stdout phải khớp nội dung đó (bỏ khoảng trắng cuối dòng).
- Không có file expected thì chương trình phải kết thúc với mã 0 và dòng cuối là "OK"
  (các assert nằm trong khối if __name__ == "__main__").

Dùng: python3 tools/run_solutions.py [K1]        # lọc theo tiền tố mã bài
      python3 tools/run_solutions.py --update K1  # ghi lại trường "tested" trong JSON module
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOL = ROOT / "content" / "solutions"


def _norm(text):
    return "\n".join(line.rstrip() for line in text.strip().splitlines())


def run_one(py):
    py = Path(py)
    stdin_file = py.with_name(py.stem + ".stdin.txt")
    expected_file = py.with_name(py.stem + ".expected.txt")
    stdin = stdin_file.read_text(encoding="utf-8") if stdin_file.exists() else ""
    env = dict(os.environ, PYTHONIOENCODING="utf-8", MPLBACKEND="Agg")
    with tempfile.TemporaryDirectory() as tmp:  # file do lời giải sinh ra không rơi vào repo
        try:
            cmd = ["bash", str(py)] if py.suffix == ".sh" else [sys.executable, str(py)]
            if py.suffix == ".sh":   # lời giải shell và git chạy với HOME tạm để không đụng cấu hình của máy
                env.update(HOME=tmp, GIT_CONFIG_NOSYSTEM="1", LC_ALL="C.UTF-8")
            p = subprocess.run(cmd, input=stdin, capture_output=True,
                               text=True, timeout=120, cwd=tmp, env=env, encoding="utf-8")
        except subprocess.TimeoutExpired:
            return False, "quá 120 giây"
    if p.returncode != 0:
        return False, "mã thoát %d: %s" % (p.returncode, p.stderr.strip().splitlines()[-1:] or "")
    if expected_file.exists():
        want = _norm(expected_file.read_text(encoding="utf-8"))
        got = _norm(p.stdout)
        if got != want:
            return False, "stdout khác mong đợi:\n--- mong đợi\n%s\n--- thực tế\n%s" % (want, got)
        return True, "khớp expected"
    last = p.stdout.strip().splitlines()[-1:] or [""]
    if last[0].strip() != "OK":
        return False, "dòng cuối không phải OK: %r" % last[0]
    return True, "OK"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    update = "--update" in sys.argv
    prefix = args[0] if args else ""
    results = {}
    for py in sorted(list(SOL.glob("*/e*.py")) + list(SOL.glob("*/e*.sh"))):
        if not py.parent.name.startswith(prefix):
            continue
        ok, detail = run_one(py)
        results[f"{py.parent.name}-E{py.stem[1:]}"] = ok
        if not ok:
            print("LỖI", py.relative_to(ROOT), "-", detail)
    good = sum(results.values())
    print(f"{good}/{len(results)} lời giải chạy đúng")
    if update:
        for mod in sorted((ROOT / "content" / "modules").glob("*.json")):
            data = json.loads(mod.read_text(encoding="utf-8"))
            changed = False
            for les in data.get("lessons", []):
                for e in les.get("exercises", []):
                    if e["id"] in results and e.get("tested") != results[e["id"]]:
                        e["tested"] = results[e["id"]]
                        changed = True
            if changed:
                mod.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                print("đã cập nhật", mod.relative_to(ROOT))
    return 0 if good == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
