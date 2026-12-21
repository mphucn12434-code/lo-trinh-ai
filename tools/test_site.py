"""Nghiệm thu website trên trình duyệt headless theo tiêu chí trong BUILD_BRIEF.md.

Cần: pip install playwright; playwright install chromium; máy chủ tĩnh chạy ở gốc dự án:
    python3 -m http.server 8765 --bind 127.0.0.1
Dùng: python3 tools/test_site.py [thư mục lưu ảnh chụp]
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = "http://127.0.0.1:8765/site/"
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def shot(page, name):
    if SHOTS:
        SHOTS.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(SHOTS / name))


def add_temp_module():
    """Thêm một module giả chỉ bằng file JSON để thử yêu cầu 'thêm module không sửa mã'."""
    k1 = json.loads((ROOT / "content/modules/K1.json").read_text(encoding="utf-8"))
    x = copy.deepcopy(k1)
    x.update(id="X9", type="branch", title="Module thử nghiệm", order=99, months="sau K1", hours=8, prerequisites=["K1"])
    x["lessons"] = x["lessons"][:2]
    for i, les in enumerate(x["lessons"], 1):
        les["id"] = f"X9-B{i:02d}"
        les["prerequisite_lessons"] = [f"X9-B{i-1:02d}"] if i > 1 else []
        for j, e in enumerate(les["exercises"], 1):
            e["id"] = f"{les['id']}-E{j}"
    path = ROOT / "content/modules/X9.json"
    path.write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools/build_index.py")], check=True, capture_output=True)
    return path


def main():
    k1 = json.loads((ROOT / "content/modules/K1.json").read_text(encoding="utf-8"))
    index = json.loads((ROOT / "content/index.json").read_text(encoding="utf-8"))
    n_core = sum(1 for m in index["modules"] if m["type"] == "core")
    n_branch = sum(1 for m in index["modules"] if m["type"] == "branch")
    errors = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1280, "height": 800}, accept_downloads=True)
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text[:200]) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)[:300]))

        # Lộ trình: 8 khối, 7 nhánh, mốc thi theo thời gian; lọc
        page.goto(BASE); page.wait_for_selector(".route li")
        check("Lộ trình có đủ khối lõi", page.locator(".route .core").count() == n_core, f"{n_core}")
        check("Lộ trình có đủ nhánh", page.locator(".route .branch").count() == n_branch, f"{n_branch}")
        order = page.evaluate("[...document.querySelectorAll('.route > li')].map(li => li.className.includes('milestone') ? 'M' : li.querySelector('.code-id').textContent)")
        check("Mốc thi nằm đúng chỗ theo thời gian",
              order.index("M") > order.index("K3") and order.index("M") < order.index("K4") and len([x for x in order if x == "M"]) == len(index["milestones"]), " ".join(order))
        shot(page, "lo-trinh.png")
        page.get_by_role("button", name="Khối lõi").click()
        check("Lọc khối lõi", page.locator(".route > li").count() == n_core)
        page.get_by_role("button", name="Nhánh", exact=True).click()
        check("Lọc nhánh", page.locator(".route > li").count() == n_branch)
        before = page.locator(".summary dd").first.inner_text()
        page.locator("#chon-R4").check()
        check("Chọn nhánh làm đổi mẫu số phần trăm", page.locator(".summary dd").first.inner_text() != before)
        page.locator("#chon-R4").uncheck()

        # Bài học
        page.goto(BASE + "#/bai/K1-B15"); page.wait_for_selector(".exercise")
        check("Bài học có 3 đến 5 bài tập", 3 <= page.locator(".exercise").count() <= 5)
        check("Gợi ý và lời giải ẩn mặc định", page.locator(".reveal").count() == 0)
        ex = page.locator(".exercise").nth(2)
        ex.get_by_role("button", name="Xem gợi ý").click()
        ex.get_by_role("button", name="Xem lời giải").click()
        page.wait_for_selector(".exercise pre code")
        check("Bấm mới hiện gợi ý, lời giải và mã", ex.locator(".reveal").count() == 2 and "def " in ex.locator("pre code").inner_text())
        ex.scroll_into_view_if_needed(); shot(page, "bai-tap-mo.png")
        ex.get_by_role("button", name="Ẩn lời giải").click()
        check("Ẩn lại được lời giải", ex.locator(".reveal:visible").count() == 1)
        ex.get_by_label("Đã làm bài này").check()
        check("Link nguồn mở tab mới", page.evaluate("[...document.querySelectorAll('main a[href^=http]')].every(a => a.target === '_blank' && a.rel.includes('noopener'))"))
        page.get_by_role("button", name="Đánh dấu đã học").click()
        check("Đánh dấu đã học", page.locator(".next button").get_attribute("aria-pressed") == "true")
        page.locator(".next a").click(); page.wait_for_function("location.hash === '#/bai/K1-B16'")
        check("Nút bài kế tiếp", True)
        page.goto(BASE + "#/bai/K1-B07"); page.wait_for_selector(".exercise")
        check("Nhãn cho link chưa xác minh", page.locator(".tag:has-text('Link chưa xác minh')").count() >= 1)

        # Lưu trên trình duyệt
        page.reload(); page.goto(BASE + "#/module/K1"); page.wait_for_selector("table.ruled")
        check("Tiến độ còn sau khi tải lại", page.locator("table.ruled tr.is-done").count() == 1)
        shot(page, "module.png")

        # Bài kiểm tra chấm ngay
        page.get_by_role("button", name="Chấm điểm").click()
        check("Chưa trả lời hết thì không chấm", "chưa trả lời" in page.locator(".quiz .verdict.bad").inner_text())
        for qi, q in enumerate(k1["quiz"]):
            right = q["choices"].index(q["answer"])
            page.locator(f"#q{qi}-c{right if qi < 8 else (right + 1) % len(q['choices'])}").check()
        page.get_by_role("button", name="Chấm điểm").click()
        check("Chấm điểm đúng (cố ý sai 2 câu)", page.locator(".score").inner_text().startswith("8/10"))
        check("Có giải thích cho từng câu", page.locator(".quiz .explain").count() == 10)
        page.locator(".score").scroll_into_view_if_needed(); shot(page, "kiem-tra.png")

        # Tiến độ, sao lưu
        page.goto(BASE + "#/tien-do"); page.wait_for_selector("table.ruled")
        row = page.locator("table.ruled tbody tr").first.inner_text()
        check("Trang Tiến độ: phần trăm và điểm kiểm tra", "1/27" in row and "8/10" in row, row.replace("\t", " | ").replace("\n", " "))
        with page.expect_download() as d:
            page.get_by_role("button", name="Tải bản sao lưu").click()
        backup = json.loads(Path(d.value.path()).read_text(encoding="utf-8"))
        check("Tải bản sao lưu", backup["app"] == "lo-trinh-ai" and backup["state"]["lessons"]["K1-B15"][0] == 1)
        shot(page, "tien-do.png")

        # Tìm kiếm
        page.fill("#search-input", "de quy"); page.keyboard.press("Enter"); page.wait_for_selector("table.ruled")
        check("Tìm không dấu", page.locator("table.ruled tbody tr").count() >= 2)
        page.select_option("#tim-trong", "K2"); page.wait_for_selector(".empty")
        check("Lọc kết quả theo module", page.locator("table.ruled tbody tr").count() == 0)

        # Module chưa soạn
        page.goto(BASE + "#/module/K5"); page.wait_for_selector(".notice")
        check("Module chưa soạn hiện dàn bài, không có link bài", page.locator("table.ruled a").count() == 0)

        # Chữ tiếng Việt, font, bố cục
        page.goto(BASE + "#/bai/K1-B24"); page.wait_for_selector(".exercise")
        sample = "ẶẪỄỖỢỮ ặẫễỗợữ Đđ Ưư Ơơ"
        loaded = page.evaluate("async (t) => { const out = []; for (const f of ['Archivo Variable', 'Literata Variable', 'JetBrains Mono']) { const faces = await document.fonts.load(`17px \"${f}\"`, t); out.push(faces.some(x => x.unicodeRange.includes('U+1EA0')) && document.fonts.check(`17px \"${f}\"`, t)); } return out; }", sample)
        check("Ba font có đủ glyph tiếng Việt", all(loaded), str(loaded))
        page.evaluate("(t) => { const d = document.createElement('div'); d.id = 'thu-dau'; d.innerHTML = `<h1>${t}</h1><p>${t}</p><pre>${t}</pre>`; document.getElementById('main').prepend(d); }", sample)
        if SHOTS:
            page.locator("#thu-dau").screenshot(path=str(SHOTS / "chu-tieng-viet.png"))
        fams = page.evaluate("[...new Set([...document.querySelectorAll('main *')].filter(e => e.offsetParent && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(e => getComputedStyle(e).fontFamily.split(',')[0].replaceAll('\"', '')))]")
        check("Chỉ dùng ba họ font đã chọn", set(fams) <= {"Archivo Variable", "Literata Variable", "JetBrains Mono"}, str(fams))
        sizes = page.evaluate("Math.min(...[...document.querySelectorAll('main *')].filter(e => e.offsetParent && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(e => parseFloat(getComputedStyle(e).fontSize)))")
        check("Không chữ nào dưới 13px", sizes >= 13, str(sizes))
        check("Chữ thân từ 16px", page.evaluate("parseFloat(getComputedStyle(document.body).fontSize)") >= 16)
        per_line = page.evaluate("(() => { const p = [...document.querySelectorAll('main p')].find(x => x.textContent.length > 200 && !x.closest('#thu-dau')); const r = document.createRange(); r.selectNodeContents(p); const lines = new Set([...r.getClientRects()].map(x => Math.round(x.top))).size; return Math.round(p.textContent.length / lines); })()")
        check("Dòng đọc 45 đến 75 ký tự", 45 <= per_line <= 75, str(per_line))
        for width in (1280, 820, 768, 390):
            page.set_viewport_size({"width": width, "height": 900})
            for path in ("", "#/module/K1", "#/bai/K1-B24", "#/tien-do"):
                page.goto(BASE + path); page.wait_for_selector("h1")
                wide = page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth")
                check(f"Không cuộn ngang ở {width}px {path or 'lộ trình'}", not wide)
        page.set_viewport_size({"width": 820, "height": 1180})
        page.goto(BASE); page.wait_for_selector(".route li"); shot(page, "tablet-lo-trinh.png")
        touch = page.evaluate("Math.min(...[...document.querySelectorAll('button, .btn, input[type=search], select, label.check')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().height))")
        check("Vùng chạm từ 44px", touch >= 44, str(touch))
        page.keyboard.press("Tab")
        check("Phím Tab tới link bỏ qua trước tiên", page.evaluate("document.activeElement.className") == "skip")

        # Thêm module chỉ bằng file JSON
        temp = add_temp_module()
        try:
            page.goto(BASE + "#/module/X9"); page.reload(); page.wait_for_selector("table.ruled")   # tải lại để đọc index.json mới
            ok = page.locator("table.ruled a").count() == 2
            page.goto(BASE + "#/bai/X9-B02"); page.wait_for_selector(".exercise")
            page.goto(BASE); page.wait_for_selector(".route li")
            check("Thêm module mới chỉ bằng file JSON", ok and page.locator(".route .code-id:has-text('X9')").count() == 1)
        finally:
            temp.unlink()
            subprocess.run([sys.executable, str(ROOT / "tools/build_index.py")], check=True, capture_output=True)

        check("Không có lỗi JavaScript", not errors, "; ".join(errors[:3]))
        browser.close()

    bad = [r for r in results if not r[1]]
    for name, ok, detail in results:
        print(("ĐẠT  " if ok else "TRƯỢT") + " " + name + (f"  [{detail}]" if detail and not ok else ""))
    print(f"{len(results) - len(bad)}/{len(results)} tiêu chí đạt")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
