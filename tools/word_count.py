"""Đếm số từ đang hiện trên từng trang (innerText của body: không tính phần bị ẩn hay <details> đang gập).

Dùng: python3 tools/word_count.py [--json out.json]   (cần máy chủ tĩnh ở cổng 8765, chạy từ gốc dự án)
"""
import json
import sys

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765/site/"
PAGES = [("Lộ trình", ""), ("Module", "#/module/K1"), ("Bài học", "#/bai/K1-B01"),
         ("Cuộc thi", "#/cuoc-thi"), ("Hướng dẫn", "#/huong-dan"), ("Tiến độ", "#/tien-do")]


def count(page):
    return page.evaluate("document.body.innerText.split(/\\s+/).filter(w => /[\\p{L}\\p{N}]/u.test(w)).length")


def main():
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.route("**/*youtube*/**", lambda r: r.abort())
        for name, h in PAGES:
            pg.goto(BASE + h)
            pg.wait_for_selector("main h1")
            pg.wait_for_timeout(300)
            out[name] = count(pg)
            print(f"{name:10} {out[name]:6}")
        b.close()
    if "--json" in sys.argv:
        json.dump(out, open(sys.argv[sys.argv.index("--json") + 1], "w"), ensure_ascii=False)


if __name__ == "__main__":
    main()
