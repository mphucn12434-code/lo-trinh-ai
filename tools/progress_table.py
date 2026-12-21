"""Ghi lại bảng "## Module" trong PROGRESS.md từ content/index.json và các file module.

Dùng: python3 tools/progress_table.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    index = json.loads((ROOT / "content/index.json").read_text(encoding="utf-8"))
    rows = ["| Mã | Tên | Giờ chốt | Trạng thái |", "| --- | --- | --- | --- |"]
    for m in index["modules"]:
        path = ROOT / "content/modules" / f"{m['id']}.json"
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            exs = [e for les in data["lessons"] for e in les["exercises"]]
            with_file = [e for e in exs if e["solution_file"]]
            ok = sum(1 for e in with_file if e["tested"])
            unverified = sum(1 for les in data["lessons"] for s in [les["primary_source"]] + les["further_reading"] if not s["verified"])
            status = (f"xong: {len(data['lessons'])} bài, {m['lesson_hours']:g} giờ, {len(exs)} bài tập, "
                      f"{ok}/{len(with_file)} lời giải có file đã chạy đúng, quiz {len(data['quiz'])} câu"
                      + (f", {unverified} link chưa xác minh" if unverified else ""))
        else:
            status = f"chưa làm (dàn bài {len(m['lessons'])} bài trong index.json)"
        rows.append(f"| {m['id']} | {m['title']} | {m['hours']} | {status} |")
    path = ROOT / "PROGRESS.md"
    text = path.read_text(encoding="utf-8")
    new = re.sub(r"(## Module\n\n).*?(\n\n## )", lambda mo: mo.group(1) + "\n".join(rows) + mo.group(2), text, flags=re.S)
    path.write_text(new, encoding="utf-8")
    print("\n".join(rows[2:]))


if __name__ == "__main__":
    main()
