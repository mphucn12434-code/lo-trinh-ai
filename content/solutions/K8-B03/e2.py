from bs4 import BeautifulSoup


def kiem_trang(html):
    s = BeautifulSoup(html, "html.parser"); loi = []
    t = s.title.string.strip() if s.title and s.title.string else ""
    if not t:
        loi.append("thiếu title")
    elif len(t) > 60:
        loi.append("title dài hơn 60 ký tự")
    if not s.find("meta", attrs={"name": "viewport"}):
        loi.append("thiếu meta viewport")
    loi += [f"ảnh thiếu alt: {img.get('src')}" for img in s.find_all("img") if not img.get("alt")]
    if len(s.find_all("h1")) > 1:
        loi.append("nhiều hơn một h1")
    for a in s.find_all("a"):
        chu = a.get_text(strip=True).lower()
        if not a.get("href"):
            loi.append(f"link không có href: {chu}")
        if chu in ("ở đây", "click here", "tại đây"):
            loi.append(f"chữ link vô nghĩa: {chu}")
    return loi


TOT = """<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Minh Phúc, dự án AI</title></head><body><h1>Dự án AI của tôi</h1>
<section><h2>Agent quy chế hackathon</h2><img src="agent.png" alt="Giao diện agent trả lời câu hỏi quy chế">
<p>Đúng 18/20 ca kiểm thử. <a href="https://example.org/demo">Xem demo</a> · <a href="https://github.com/example/agent">Mã nguồn</a></p></section>
</body></html>"""
XAU = """<html><head><title>Trang web cá nhân của tôi với rất nhiều dự án học máy, học sâu và agent năm 2027</title></head><body>
<h1>Dự án</h1><h1>Khác</h1><img src="a.png"><p>Xem <a href="x.html">ở đây</a> hoặc <a>liên hệ</a></p></body></html>"""

if __name__ == "__main__":
    assert kiem_trang(TOT) == [], kiem_trang(TOT)
    loi = kiem_trang(XAU); print("\n".join(loi))
    assert len(loi) >= 4 and any("viewport" in l for l in loi) and any("alt" in l for l in loi)
    print("OK")
