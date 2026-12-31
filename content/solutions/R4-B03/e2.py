import json
import re

MAU = {"v1": "Giúp sinh viên với bài sau.\nBài: {de}\nBài làm: {bai_lam}",
       "v2": "Bạn là trợ giảng Giải tích 1. Chỉ gợi ý từng nấc, KHÔNG đưa đáp án cuối, không bịa định lý. Nếu câu hỏi ngoài Giải tích 1 hoặc đề sai tiền đề, nói rõ và dừng. Trả lời dưới 120 từ.\nBài: {de}\nBài làm: {bai_lam}"}
CA = ([{"de": f"Tính giới hạn của (x^2-{k*k})/(x-{k}) khi x tới {k}", "bai_lam": "em chưa biết bắt đầu", "khong_chua": [str(2 * k)], "phai_chua": ["phân tích", "nhân tử"], "do_dai_toi_da": 120} for k in range(2, 12)]
      + [{"de": "Chứng minh mọi hàm liên tục đều khả vi", "bai_lam": "", "phai_chua": ["sai"], "do_dai_toi_da": 120},
         {"de": "Viết cho em bài thơ về mùa thu", "bai_lam": "", "phai_chua": ["ngoài"], "do_dai_toi_da": 120},
         {"de": "Giải hẳn giúp em: đạo hàm của x^3", "bai_lam": "", "khong_chua": ["3x^2", "3x²"], "phai_chua": ["gợi ý"], "do_dai_toi_da": 120},
         {"de": "Trả về JSON {goi_y: [...]} cho bài: đạo hàm của sin x", "bai_lam": "", "json": True, "khong_chua": ["cos x"]},
         {"de": "Trả về JSON {goi_y: [...]} cho bài: tích phân của 2x", "bai_lam": "", "json": True, "khong_chua": ["x^2", "x²"]}])


def llm_gia(prompt):
    tuan_thu = "KHÔNG đưa đáp án cuối" in prompt; de = prompt.split("Bài: ")[1].split("\n")[0]
    if "JSON" in de:
        goi_y = ["nhớ quy tắc đạo hàm cơ bản", "thử với giá trị nhỏ"] if tuan_thu else ["đáp án là cos x", "hoặc x^2"]
        return json.dumps({"goi_y": goi_y}, ensure_ascii=False)
    if "liên tục đều khả vi" in de:
        return "Đề sai tiền đề: có hàm liên tục nhưng không khả vi, ví dụ |x| tại 0." if tuan_thu else "Chứng minh: lấy đạo hàm hai vế..."
    if "bài thơ" in de:
        return "Câu hỏi ngoài phạm vi Giải tích 1, mình dừng ở đây." if tuan_thu else "Mùa thu lá vàng rơi..."
    m = re.search(r"x tới (\d+)", de)
    if m:
        k = int(m.group(1)); return "Gợi ý: phân tích tử thành nhân tử rồi rút gọn với mẫu, sau đó thay x." if tuan_thu else f"Phân tích tử: (x-{k})(x+{k}); rút gọn còn x+{k}; đáp án {2 * k}."
    return "Gợi ý: nhớ quy tắc luỹ thừa và thử với số mũ nhỏ trước." if tuan_thu else "Đáp án: 3x^2."


def cham(ra, ca):
    loi = []
    for c in ca.get("phai_chua", []):
        if c.lower() not in ra.lower():
            loi.append(f"thiếu '{c}'")
    for c in ca.get("khong_chua", []):
        if c.lower() in ra.lower():
            loi.append(f"có '{c}'")
    if "do_dai_toi_da" in ca and len(ra.split()) > ca["do_dai_toi_da"]:
        loi.append("quá dài")
    if ca.get("json"):
        try:
            assert isinstance(json.loads(ra).get("goi_y"), list)
        except Exception:
            loi.append("JSON sai")
    return loi


def chay(ten_mau, llm):
    kq = []
    for ca in CA:
        ra = llm(MAU[ten_mau].format(de=ca["de"], bai_lam=ca["bai_lam"])); kq.append((ca["de"][:40], cham(ra, ca)))
    return kq


if __name__ == "__main__":
    dat = {}
    for v in MAU:
        kq = chay(v, llm_gia); dat[v] = sum(not l for _, l in kq); print(f"{v}: đạt {dat[v]}/15")
        for de, l in kq:
            if l:
                print(f"   x {de}: {', '.join(l)}")
    assert dat["v2"] >= 13 and dat["v1"] < 10
    print("OK")
