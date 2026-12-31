"""Kiểm luật chữ trên các trang: nút tối đa 3 từ, đoạn văn đang hiện tối đa 2 câu.

Dùng: python3 tools/check_text_rules.py   (cần máy chủ tĩnh ở cổng 8765)
Câu được tách theo cùng luật với hàm sentences trong site/js/app.js.
"""
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = "http://127.0.0.1:8765/site/"

JS = r"""() => {
  const visible = (e) => e.offsetParent !== null || e.getClientRects().length > 0;
  const words = (t) => t.trim().split(/\s+/).filter(w => /[\p{L}\p{N}]/u.test(w)).length;
  // Cùng luật tách câu với site/js/app.js.
  const sentences = (t) => t.trim().split(/(?<=\.)\s+(?=[\p{L}(])|(?<=[!?])\s+(?=[\p{Lu}(])/u).length;
  const bad = [];
  for (const b of document.querySelectorAll("button, a.btn")) {
    if (visible(b) && words(b.innerText) > 3) bad.push(["nút", b.innerText.trim()]);
  }
  for (const p of document.querySelectorAll("main p")) {
    if (!visible(p) || p.closest("pre")) continue;
    if (sentences(p.innerText) > 2) bad.push(["đoạn", p.innerText.trim().slice(0, 90)]);
  }
  return bad;
}"""


def main():
    index = json.loads((ROOT / "content/index.json").read_text(encoding="utf-8"))
    paths = ["", "#/cuoc-thi", "#/huong-dan", "#/tien-do"]
    paths += [f"#/module/{m['id']}" for m in index["modules"]]
    paths += [f"#/cuoc-thi/{c['id']}" for c in json.loads((ROOT / "content/contests.json").read_text(encoding="utf-8"))["contests"]]
    for m in index["modules"]:
        if m["status"] == "soan_xong":
            paths += [f"#/bai/{l['id']}" for l in m["lessons"]]
    total = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.route("**/*youtube*/**", lambda r: r.abort())
        for h in paths:
            pg.goto(BASE + h)
            pg.wait_for_selector("main h1")
            for kind, text in pg.evaluate(JS):
                total += 1
                print(f"{h or '#/'}\t{kind}\t{text}")
        b.close()
    print(f"{len(paths)} trang, {total} chỗ vi phạm")
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
