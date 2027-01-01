"""Kiểm mỗi trang bài học vẫn hiện đủ nội dung đã soạn sau khi rút chữ và gập.

Mở mọi <details> rồi so từng trường của bài (mục tiêu, ý cần học, phần cần học, ghi chú nguồn, đọc mở rộng,
bài tập của nguồn, đề bài tập, tự kiểm tra) với chữ trên trang, bỏ qua khoảng trắng và ký hiệu (a), (b).
Dùng: python3 tools/check_no_loss.py   (cần máy chủ tĩnh ở cổng 8765)
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ", "0123456789n")


def squash(t):
    return re.sub(r"\s+", "", re.sub(r"\([a-h]\)\s", "", t.translate(SUP)))


def main():
    lessons = []
    for f in sorted((ROOT / "content/modules").glob("*.json")):
        lessons += json.loads(f.read_text(encoding="utf-8"))["lessons"]
    miss = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.route("**/*youtube*/**", lambda r: r.abort())
        for les in lessons:
            pg.goto(f"http://127.0.0.1:8765/site/#/bai/{les['id']}")
            pg.reload()
            pg.wait_for_function("t => document.querySelector('main h1')?.textContent === t", arg=les["title"])
            pg.evaluate("document.querySelectorAll('main details').forEach(d => d.open = true)")
            page = squash(pg.evaluate("document.querySelector('main').innerText"))
            ps = les["primary_source"]
            need = [les["objective"], ps["part"], ps["note"], *les["key_points"], *les["self_check"],
                    *[x for f in les["further_reading"] for x in (f["title"], f["part"], f["why"])],
                    *[x for s in les["source_exercises"] for x in (s["title"], s["part"], *[pk["task"] for pk in s.get("picks", [])])],
                    *[e["prompt"] for e in les["exercises"]]]
            for t in need:
                if t and squash(t) not in page:
                    miss += 1
                    print("THIẾU", les["id"], t[:80])
        b.close()
    print(f"{len(lessons)} bài, {miss} chỗ thiếu")
    return 1 if miss else 0


if __name__ == "__main__":
    raise SystemExit(main())
