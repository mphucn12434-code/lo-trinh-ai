import html
import json
from bs4 import BeautifulSoup

DU_AN = json.loads("""[
 {"ten": "Ứng dụng web K4", "ket_qua": "API FastAPI với 12 test tự động, triển khai Streamlit Cloud", "anh": "k4.png", "demo": "https://example.org/k4", "ma": "https://github.com/example/k4", "cong_nghe": ["FastAPI", "Streamlit"]},
 {"ten": "Phân loại K5", "ket_qua": "Rừng ngẫu nhiên đạt F1 0,84 trên tập kiểm định", "anh": "k5.png", "demo": "https://example.org/k5", "ma": "https://github.com/example/k5", "cong_nghe": ["scikit-learn"]},
 {"ten": "Tinh chỉnh K6", "ket_qua": "LoRA trên mô hình nhỏ, giảm perplexity 30%", "anh": "k6.png", "demo": "https://example.org/k6", "ma": "https://github.com/example/k6", "cong_nghe": ["PyTorch"]},
 {"ten": "Agent K7 <thử escape>", "ket_qua": "Đúng 18/20 ca kiểm thử, 2 công cụ", "anh": "k7.png", "demo": "https://example.org/k7", "ma": "https://github.com/example/k7", "cong_nghe": ["smolagents", "FastAPI"]}
]""")

CSS = "body{font-family:system-ui,sans-serif;max-width:720px;margin:0 auto;padding:16px;line-height:1.5}article{border:1px solid #ddd;border-radius:8px;padding:12px;margin:12px 0}img{max-width:100%;height:auto}"


def sinh(du_an, ten="Minh Phúc"):
    the = []
    for d in du_an:
        e = {k: html.escape(str(v)) for k, v in d.items() if k != "cong_nghe"}
        cn = ", ".join(html.escape(c) for c in d["cong_nghe"])
        the.append(f"<article><h2>{e['ten']}</h2><img src=\"{e['anh']}\" alt=\"Ảnh minh hoạ {e['ten']}\"><p>{e['ket_qua']}</p><p>Công nghệ: {cn}</p><p><a href=\"{e['demo']}\">Xem demo</a> · <a href=\"{e['ma']}\">Mã nguồn</a></p></article>")
    return (f"<!doctype html><html lang=\"vi\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            f"<title>{html.escape(ten)}, dự án AI</title><style>{CSS}</style></head><body><h1>Dự án AI của {html.escape(ten)}</h1>{''.join(the)}</body></html>")


def kiem_trang(h):
    s = BeautifulSoup(h, "html.parser"); loi = []
    if not s.title or len(s.title.string) > 60:
        loi.append("title")
    if not s.find("meta", attrs={"name": "viewport"}):
        loi.append("viewport")
    loi += ["alt" for i in s.find_all("img") if not i.get("alt")]
    if len(s.find_all("h1")) != 1:
        loi.append("h1")
    for art in s.find_all("article"):
        if len([i for i in art.find_all("img") if i.get("alt")]) != 1:
            loi.append("ảnh dự án")
        if any(not a["href"].startswith("https://") for a in art.find_all("a")):
            loi.append("link không https")
    return loi


if __name__ == "__main__":
    h = sinh(DU_AN); open("portfolio.html", "w", encoding="utf-8").write(h)
    assert kiem_trang(h) == [], kiem_trang(h)
    assert "&lt;thử escape&gt;" in h and "<thử" not in h
    print("portfolio.html", len(h), "ký tự"); print("OK")
