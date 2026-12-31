import datetime as dt
import json
import os
import re

MAU = {"v1": "Giải thích khái niệm {khai_niem} cho sinh viên năm nhất.",
       "v2": "Bạn là trợ giảng Giải tích 1. Giải thích khái niệm {khai_niem} cho sinh viên năm nhất trong tối đa 3 câu, có một ví dụ số, không dùng ký hiệu chưa học. Kết thúc bằng một câu hỏi tự kiểm."}
BIEN = [{"khai_niem": "giới hạn"}, {"khai_niem": "đạo hàm"}, {"khai_niem": "tích phân xác định"}]


def dien(mau, bien):
    thieu = set(re.findall(r"{(\w+)}", mau)) - bien.keys()
    if thieu:
        raise KeyError(f"thiếu biến {thieu}")
    return mau.format(**bien)


def tao_client():
    if os.environ.get("GEMINI_API_KEY"):
        from google import genai   # cần pip install google-genai và khoá hợp lệ
        c = genai.Client()
        return lambda prompt, nhiet_do: c.models.generate_content(model="gemini-2.5-flash", contents=prompt, config={"temperature": nhiet_do}).text, "gemini"
    def gia(prompt, nhiet_do):
        kn = re.search(r"khái niệm (.+?) cho", prompt).group(1); ngan = "tối đa 3 câu" in prompt
        return f"{kn.capitalize()} là ... (bản giả lập, {'ngắn' if ngan else 'dài'}, T={nhiet_do})" + (" Bạn tự kiểm: ...?" if "câu hỏi tự kiểm" in prompt else "")
    return gia, "gia_lap"


def chay_prompt(ten_mau, bien, nhiet_do, client, nhat_ky="prompt_log.jsonl"):
    goi, nguon = client; prompt = dien(MAU[ten_mau], bien); ra = goi(prompt, nhiet_do)
    ban_ghi = {"luc": dt.datetime.now().isoformat(), "mau": ten_mau, "bien": bien, "nhiet_do": nhiet_do, "nguon": nguon, "dau_ra": ra}
    with open(nhat_ky, "a", encoding="utf-8") as f:
        f.write(json.dumps(ban_ghi, ensure_ascii=False) + "\n")
    return ra


def so_sanh_phien_ban(nhat_ky="prompt_log.jsonl"):
    ban_ghi = [json.loads(d) for d in open(nhat_ky, encoding="utf-8")]; bang = {}
    for b in ban_ghi:
        bang.setdefault(json.dumps(b["bien"], ensure_ascii=False), {})[b["mau"]] = b["dau_ra"]
    return bang


if __name__ == "__main__":
    if os.path.exists("prompt_log.jsonl"):
        os.remove("prompt_log.jsonl")
    client = tao_client()
    for v in MAU:
        for b in BIEN:
            chay_prompt(v, b, 0.2, client)
    bang = so_sanh_phien_ban(); print("| biến | v1 | v2 |\n|---|---|---|")
    for k, cot in bang.items():
        print(f"| {k} | {cot['v1'][:30]} | {cot['v2'][:30]} |")
    assert len(bang) == 3 and all(set(c) == {"v1", "v2"} for c in bang.values())
    assert "GEMINI_API_KEY" not in open("prompt_log.jsonl", encoding="utf-8").read()
    print("OK")
