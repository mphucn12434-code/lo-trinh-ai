import json
import re

CONG_CU = {
    "tra_thoi_khoa_bieu": lambda ma_lop, ngay: {"mon": "Giải tích 1", "gio": "07:00", "phong": "H1-301"} if ma_lop == "71CSQT" else {},
    "khoang_cach_phong": lambda phong: {"H1-301": 250, "H2-105": 400}.get(phong, "không có dữ liệu"),
}
MAU_ACTION = re.compile(r"Action:\s*(\{.*?\})\s*$", re.S | re.M)


def chay_agent(cau_hoi, llm, cong_cu, max_buoc=5):
    prompt = f"Câu hỏi: {cau_hoi}\n"; vet = []
    for _ in range(max_buoc):
        ra = llm(prompt); prompt += ra + "\n"; vet.append(ra)
        if "Final Answer:" in ra:
            return ra.split("Final Answer:", 1)[1].strip(), vet
        m = MAU_ACTION.search(ra)
        if not m:
            obs = "Lỗi: không tìm thấy Action hợp lệ"
        else:
            try:
                a = json.loads(m.group(1)); obs = str(cong_cu[a["tool"]](**a["args"])) if a["tool"] in cong_cu else f"Lỗi: công cụ {a['tool']} không tồn tại"
            except Exception as e:
                obs = f"Lỗi khi chạy công cụ: {e}"
        prompt += f"Observation: {obs}\n"
    return "Dừng: quá số bước cho phép", vet


def llm_gia(prompt):
    obs = re.findall(r"Observation: (.*)", prompt)
    if "lỗi" in prompt.split("\n")[0].lower() and not obs:
        return 'Thought: thử công cụ lạ.\nAction: {"tool": "khong_co", "args": {}}'
    if not obs:
        return 'Thought: cần thời khoá biểu.\nAction: {"tool": "tra_thoi_khoa_bieu", "args": {"ma_lop": "71CSQT", "ngay": "2027-01-05"}}'
    if len(obs) == 1 and obs[0].startswith("Lỗi"):
        return 'Thought: công cụ lạ không có, dùng công cụ đúng.\nAction: {"tool": "tra_thoi_khoa_bieu", "args": {"ma_lop": "71CSQT", "ngay": "2027-01-05"}}'
    if not any("250" in o or "400" in o for o in obs):
        phong = re.search(r"'phong': '([^']+)'", obs[-1]).group(1)
        return f'Thought: cần khoảng cách.\nAction: {{"tool": "khoang_cach_phong", "args": {{"phong": "{phong}"}}}}'
    return f"Thought: đủ dữ liệu.\nFinal Answer: Giải tích 1 ở H1-301, cách cổng {obs[-1]} m."


if __name__ == "__main__":
    tra_loi, vet = chay_agent("Lớp 71CSQT ngày mai học gì lúc 7 giờ và phòng cách cổng bao xa?", llm_gia, CONG_CU)
    assert tra_loi == "Giải tích 1 ở H1-301, cách cổng 250 m." and len(vet) == 3, (tra_loi, vet)
    tra_loi2, vet2 = chay_agent("(lỗi) câu hỏi có công cụ lạ", llm_gia, CONG_CU)
    assert tra_loi2.startswith("Giải tích 1") and len(vet2) == 4
    lap = lambda p: 'Thought: lặp.\nAction: {"tool": "khoang_cach_phong", "args": {"phong": "H1-301"}}'
    assert chay_agent("x", lap, CONG_CU, max_buoc=3)[0].startswith("Dừng")
    print("OK")
